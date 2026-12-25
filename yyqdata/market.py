"""Normalize the two public A-share feeds. Never include user credentials."""
from __future__ import annotations

import json
import math
import re
from datetime import datetime
from http.client import HTTPException, HTTPResponse, HTTPSConnection
from typing import Any, Callable

DASHBOARD: str = "/quant/api/dashboard/"
LIMITS: str = DASHBOARD + "market/limit-sentiment"
SECTORS: str = DASHBOARD + "sector-flow/animation?plate_type=sw_l1&top=50&days=1&date="
Row = dict[str, Any]


class MarketError(Exception):
    """A message safe to show even when the remote response is malformed."""


def _fetch(connect: Callable[..., HTTPSConnection], host: str, path: str, day: str) -> Row:
    connection: HTTPSConnection = connect(host, timeout=30)
    try:
        connection.request("GET", path)
        response: HTTPResponse = connection.getresponse()
        if response.status != 200:
            raise MarketError(f"公开行情 HTTP {response.status}，未跟随跳转。")
        result: Any = json.loads(response.read())
    finally:
        connection.close()
    if not isinstance(result, dict) or result.get("success") is not True:
        raise MarketError("公开行情请求未成功。")
    data: Any = result.get("data")
    if not isinstance(data, dict) or data.get("trade_date") != day:
        raise MarketError("尚无当日数据，请检查开市时间和交易日。")
    return data


def _minutes(stamp: Any) -> int:
    if not isinstance(stamp, str) or not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", stamp):
        raise MarketError("行情时间无效。")
    return int(stamp[:2]) * 60 + int(stamp[3:])


def _session(now: int) -> str:
    if now < 570:
        return "盘前"
    if 690 <= now < 780:
        return "午休"
    return "盘后" if now >= 900 else "盘中"


def _snapshot(stamp: Any, now: int) -> Row:
    minute: int = _minutes(stamp)
    if minute < 570:
        raise MarketError("尚无开盘后的行情。")
    if minute > now:
        raise MarketError("行情时间晚于北京时间，请检查系统时钟。")
    # Compare elapsed trading minutes, excluding lunch and time after 15:00.
    def elapsed(t: int) -> int:
        return min(t, 690) + max(0, min(t, 900) - 780)

    return {"as_of": stamp, "state": "收盘待确认" if now >= 900 else "盘中快照",
            "delayed": elapsed(now) - elapsed(minute) > 5}


def _limits(data: Row, now: int) -> Row:
    counts: Row = {k: data.get(k) for k in ("up_count", "down_count", "broken_count")}
    if any(type(v) is not int or v < 0 for v in counts.values()):
        raise MarketError("涨跌停家数缺失或无效。")
    # realtime can be false during lunch. Only the confirmed list is final.
    confirmed: bool = (now >= 900 and data.get("realtime") is False and not data.get("as_of")
                       and str(data.get("source_note")).startswith("收盘确认：涨停分析表"))
    status: Row = ({"as_of": None, "state": "收盘确认", "delayed": False}
                   if confirmed else _snapshot(data.get("as_of"), now))
    return {**counts, **status}


def _number(value: Any) -> bool:
    return type(value) in (int, float) and math.isfinite(value)


def _sectors(data: Row, now: int) -> Row:
    times: Any = data.get("times")
    plates: Any = data.get("plates")
    if (data.get("plate_type") != "sw_l1" or data.get("unit") != "亿元"
            or data.get("days") != 1 or not isinstance(plates, list) or not plates
            or not isinstance(times, list) or not times or times[-1] != data.get("as_of")):
        raise MarketError("缺少当日申万一级行业数据，或时点与单位不符。")
    status: Row = _snapshot(times[-1], now)
    seen: set[str] = set()
    for item in plates:
        if not isinstance(item, dict):
            raise MarketError("行业记录格式错误。")
        series: Any = item.get("cum")
        name: Any = item.get("name")
        if (not isinstance(name, str) or not name.strip() or name in seen
                or not isinstance(series, list) or len(series) != len(times)
                or not _number(series[-1])):
            raise MarketError("行业名称重复、累计数据不完整或金额无效。")
        seen.add(name)
    # All displayed industries must use the same basis, including zero values.
    closed: bool = (_minutes(times[-1]) >= 900
                    and all(_number(p.get("close_real_yi")) for p in plates)
                    and any(p["close_real_yi"] != 0 for p in plates))
    if closed:
        status = {"state": "收盘主力快照", "as_of": None, "delayed": False}
    rankings: list[Row] = [{"name": p["name"], "net_yi": p["close_real_yi"] if closed else p["cum"][-1]}
                           for p in plates]
    rankings.sort(key=lambda p: p["net_yi"], reverse=True)
    positive: list[Row] = [r for r in rankings if r["net_yi"] > 0]
    negative: list[Row] = [r for r in reversed(rankings) if r["net_yi"] < 0]
    return {**status, "basis": "收盘主力净额" if closed else "分钟方向估算",
            "classification": "申万一级", "unit": "亿元", "covered": len(plates),
            "skipped_low_coverage": data.get("skipped_low_coverage"),
            "inflow_count": len(positive), "outflow_count": len(negative),
            "flat_count": len(rankings) - len(positive) - len(negative),
            "inflow": positive[:5], "outflow": negative[:5]}


def market_snapshot(now: datetime, connect: Callable[..., HTTPSConnection], host: str) -> Row:
    day: str = now.date().isoformat()
    minute: int = now.hour * 60 + now.minute
    result: Row = {"trade_date": day, "checked_at": now.isoformat(timespec="seconds"),
                   "session": _session(minute)}
    for key, path, normalize in (("limits", LIMITS, _limits), ("sectors", SECTORS + day, _sectors)):
        try:
            result[key] = normalize(_fetch(connect, host, path, day), minute)
        except MarketError as exc:
            result[key] = {"error": str(exc)}
        except (ValueError, OSError, HTTPException, OverflowError):
            result[key] = {"error": "公开行情网络异常或响应格式错误。"}
        result[key]["source"] = "https://" + host + path
    if "error" in result["limits"] and "error" in result["sectors"]:
        raise MarketError(f"{day} 涨停：{result['limits']['error']} 行业：{result['sectors']['error']}")
    result["partial"] = "error" in result["limits"] or "error" in result["sectors"]
    return result
