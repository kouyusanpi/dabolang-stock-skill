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
SECTORS: str = DASHBOARD + "sector-flow/animation"
PLATE_TYPES: dict[str, str] = {"dc_l1": "东财一级", "sw_l1": "申万一级"}
DEFAULT_PLATE_TYPE: str = "dc_l1"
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


def _rank(rows: list[Row], field: str) -> Row:
    ordered: list[Row] = sorted(rows, key=lambda r: r[field], reverse=True)
    positive: list[Row] = [{"name": r["name"], "net_yi": r[field]} for r in ordered if r[field] > 0]
    negative: list[Row] = [{"name": r["name"], "net_yi": r[field]} for r in reversed(ordered) if r[field] < 0]
    return {"inflow_count": len(positive), "outflow_count": len(negative),
            "flat_count": len(rows) - len(positive) - len(negative),
            "inflow": positive[:5], "outflow": negative[:5]}


def _sectors(data: Row, now: int, plate_type: str) -> Row:
    times: Any = data.get("times")
    plates: Any = data.get("plates")
    if (data.get("plate_type") != plate_type or data.get("unit") != "亿元"
            or data.get("days") != 1 or not isinstance(plates, list) or not plates
            or not isinstance(times, list) or not times or times[-1] != data.get("as_of")):
        raise MarketError(f"缺少当日{PLATE_TYPES[plate_type]}行业数据，或分类、时点与单位不符。")
    status: Row = _snapshot(times[-1], now)
    seen: set[str] = set()
    codes: set[str] = set()
    for item in plates:
        if not isinstance(item, dict):
            raise MarketError("行业记录格式错误。")
        series: Any = item.get("cum")
        code: Any = item.get("code")
        if not isinstance(code, str) or not code.strip() or code in codes:
            raise MarketError("行业代码缺失或重复。")
        codes.add(code)
        name: Any = item.get("name")
        if (not isinstance(name, str) or not name.strip() or name in seen
                or not isinstance(series, list) or len(series) != len(times)
                or not _number(series[-1])):
            raise MarketError("行业名称重复、累计数据不完整或金额无效。")
        seen.add(name)
    # A partly published comparison column is useful, but cannot form a closing leaderboard.
    disclosed: bool = _minutes(times[-1]) >= 900 and any(
        _number(p.get("close_real_yi")) and p["close_real_yi"] != 0 for p in plates
    )
    # The website always ranks the minute series. The closing comparison has its own order.
    rows: list[Row] = [{"name": p["name"], "code": p["code"], "net_yi": p["cum"][-1],
                       "members": p.get("members"), "total_members": p.get("total_members"),
                       "close_real_yi": p["close_real_yi"] if disclosed and _number(p.get("close_real_yi"))
                       else None} for p in plates]
    rows.sort(key=lambda r: r["net_yi"], reverse=True)
    close_main: Row | None = None
    if disclosed and all(r["close_real_yi"] is not None for r in rows):
        status["state"] = "已收盘"
        close_main = {"basis": "收盘主力净额", **_rank(rows, "close_real_yi")}
    return {**status, "basis": "分钟方向估算", "unit": "亿元",
            "plate_type": plate_type, "classification": PLATE_TYPES[plate_type],
            "members_as_of": data.get("members_as_of"), "covered": len(rows),
            "skipped_low_coverage": data.get("skipped_low_coverage"),
            **_rank(rows, "net_yi"), "close_main": close_main, "rows": rows}


def market_snapshot(now: datetime, connect: Callable[..., HTTPSConnection], host: str,
                    plate_type: str = DEFAULT_PLATE_TYPE) -> Row:
    if plate_type not in PLATE_TYPES:
        raise MarketError("请选择东财一级或申万一级。")
    day: str = now.date().isoformat()
    minute: int = now.hour * 60 + now.minute
    result: Row = {"trade_date": day, "checked_at": now.isoformat(timespec="seconds"),
                   "session": _session(minute)}
    # Same query as the live /sector-flow page. _fetch rejects earlier trading days.
    sector_path: str = f"{SECTORS}?plate_type={plate_type}&top=50&days=1"
    for key, path in (("limits", LIMITS), ("sectors", sector_path)):
        try:
            data: Row = _fetch(connect, host, path, day)
            result[key] = _limits(data, minute) if key == "limits" else _sectors(data, minute, plate_type)
        except MarketError as exc:
            result[key] = {"error": str(exc)}
        except (ValueError, OSError, HTTPException, OverflowError):
            result[key] = {"error": "公开行情网络异常或响应格式错误。"}
        result[key]["source"] = "https://" + host + path
    if "error" in result["limits"] and "error" in result["sectors"]:
        raise MarketError(f"{day} 涨停：{result['limits']['error']} 行业：{result['sectors']['error']}")
    result["partial"] = "error" in result["limits"] or "error" in result["sectors"]
    return result
