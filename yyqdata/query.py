#!/usr/bin/env python3
"""Query the public yyqdata service with Python 3.9+ and no extra packages."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from http.client import HTTPException, HTTPResponse, HTTPSConnection
from pathlib import Path

if __package__:
    from .market import DEFAULT_PLATE_TYPE, PLATE_TYPES, MarketError, market_snapshot
else:
    from market import DEFAULT_PLATE_TYPE, PLATE_TYPES, MarketError, market_snapshot

HOST: str = "www.yyqyx.com"
BASE: str = "https://" + HOST
LOCAL_CONFIG: Path = Path(__file__).with_name("config.json")
SPEC: Path = Path(__file__).with_name("references") / "openapi.json"
DAILY: str = "/openapi/v1/stock/kline/daily"
WHOAMI: str = "/openapi/v1/whoami"
SAMPLE: dict[str, object] = {"tsCode": "600519.SH", "type": 11, "page": 1, "size": 5}


class QueryError(Exception):
    """Only these messages are safe to display."""


def post(path: str, body: bytes, token: str = "") -> object:
    headers: dict[str, str] = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    # HTTPSConnection verifies the certificate and never follows redirects.
    connection: HTTPSConnection = HTTPSConnection(HOST, timeout=30)
    try:
        connection.request("POST", path, body, headers)
        response: HTTPResponse = connection.getresponse()
        status: int = response.status
        if 300 <= status < 400:
            raise QueryError(f"拒绝重定向（HTTP {status}）。")
        try:
            result: object = json.loads(response.read())
        except ValueError:
            raise QueryError(f"服务未返回有效 JSON（HTTP {status}）。") from None
    finally:
        connection.close()
    if not isinstance(result, dict) or type(result.get("code")) is not int:
        raise QueryError(f"无效的服务响应（HTTP {status}）。")
    code: int = result["code"]
    if status != 200 or code != 0:
        hint: str = {
            2: "参数校验失败，请核对字段类型和日期。", 200: "缺少令牌。", 203: "令牌已过期。", 204: "请核对出口 IP。",
            205: "请稍后重试。", 206: "缺少数据权限。", 208: "此路径未授权。",
            230: "该数据产品已暂停。", 231: "请检查对应品类的订阅或试用期限。",
            235: "请先在金融数据工作台完成账户登记。",
        }.get(code, "请核对参数和服务状态。")
        if not token:
            hint = "请检查是否已领过免费令牌，或在金融数据工作台查看授权。"
        raise QueryError(f"请求失败（HTTP {status}，code={code}）。{hint}")
    return result.get("data")


def validated_token(value: object) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"stk_live_[A-Za-z0-9_-]+", value):
        raise QueryError("令牌格式不正确，请检查配置。")
    return value


def read_token(path: Path) -> str:
    try:
        config: object = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return ""
    if not isinstance(config, dict):
        raise QueryError("请检查 config.json 格式。")
    if config.get("base_url") not in (None, "", BASE, BASE + "/"):
        raise QueryError("已有配置指定了其他服务，已停止发送令牌。")
    return validated_token(config["token"]) if config.get("token") else ""


def get_token(apply_free: bool) -> str:
    if os.getenv("YYQDATA_API_BASE_URL") not in (None, "", BASE, BASE + "/"):
        raise QueryError(f"此脚本只连接 {BASE}，请核对 YYQDATA_API_BASE_URL。")
    env: str = os.getenv("YYQDATA_TOKEN", "")
    if env:
        return validated_token(env)
    root: Path = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config")
    if not root.is_absolute():
        raise QueryError("XDG_CONFIG_HOME 必须是绝对路径。")
    saved: Path = root / "yyqdata" / "config.json"
    token: str = read_token(LOCAL_CONFIG) or read_token(saved)
    if token:
        return token
    if not apply_free:
        raise QueryError("未配置令牌。可加 --apply-free 申请并保存免费令牌。")

    # Reserve before issuance. The server only reveals a new token once.
    saved.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    pending: Path = saved.with_suffix(".pending")
    try:
        fd: int = os.open(pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        raise QueryError("已有申请或待恢复文件，请检查个人配置目录中的 config.pending。") from None
    preserve: bool = False
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            if saved.exists():
                token = read_token(saved)
                if not token:
                    raise QueryError("个人配置文件已存在但未填写令牌，未覆盖文件。")
                return token
            data: object = post("/public/apply-token", b"{}")
            token = validated_token(data.get("rawToken") if isinstance(data, dict) else None)
            json.dump({"token": token, "base_url": BASE}, stream)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(pending, saved)  # Never replace another credential.
        except OSError:
            preserve = True
            raise QueryError("未覆盖个人配置。新令牌保留在个人配置目录的 config.pending。") from None
        return token
    finally:
        if not preserve:
            pending.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        allow_abbrev=False, description="默认查询贵州茅台最近五根日 K。"
    )
    parser.add_argument("--apply-free", action="store_true", help="无令牌时申请并保存在个人配置目录")
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--market", action="store_true", help="今日涨跌停与行业资金，默认与官网同用东财一级，免 Key")
    target.add_argument("--whoami", action="store_true", help="仅检查权限和频率限制")
    target.add_argument("--path", default=DAILY, help="OpenAPI 文档中的接口路径")
    parser.add_argument("--plate-type", choices=tuple(PLATE_TYPES),
                        help="仅用于 --market。默认 dc_l1 东财一级，sw_l1 申万一级")
    parser.add_argument("--body", help="JSON 请求对象")
    args: argparse.Namespace = parser.parse_args(argv)
    try:
        if args.plate_type and not args.market:
            raise QueryError("--plate-type 需与 --market 一起使用。")
        if args.market:
            if args.apply_free or args.body is not None:
                raise QueryError("--market 无需令牌或请求体，请单独使用。")
            snapshot = market_snapshot(datetime.now(timezone(timedelta(hours=8))), HTTPSConnection,
                                       HOST, args.plate_type or DEFAULT_PLATE_TYPE)
            print(json.dumps({"code": 0, "data": snapshot}, ensure_ascii=False, allow_nan=False))
            return 0
        path: str = WHOAMI if args.whoami else args.path
        paths: dict[str, object] = json.loads(SPEC.read_text(encoding="utf-8"))["paths"]
        if not path.startswith("/openapi/v1/") or path not in paths:
            raise QueryError("请提供 OpenAPI 文档内的完整路径，不含域名或查询参数。")
        if path.endswith("/execute"):
            raise QueryError("本工具只读，不能执行或重算选股。")
        body: object = json.loads(args.body) if args.body is not None else (SAMPLE if path == DAILY else {})
        if not isinstance(body, dict):
            raise QueryError("--body 必须是 JSON 对象。")
        # An unbounded daily request can hit an old market snapshot.
        if path == DAILY and not body.get("endDate"):
            today: str = datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d")
            body = {**body, "endDate": today}
        payload: bytes = json.dumps(body, allow_nan=False).encode()
        token: str = get_token(args.apply_free)
        data: object = post(path, payload, token)
        if path in (WHOAMI, "/openapi/v1/token/info"):
            if not isinstance(data, dict) or not isinstance(data.get("scopes"), list):
                raise QueryError("权限自查响应缺少数据维度。")
            fields: tuple[str, ...] = ("products", "trialActive", "trialDaysLeft", "expireAt",
                                       "scopes", "rateLimitPerMin", "allowedPaths")
            data = {key: data.get(key) for key in fields}
        response: dict[str, object] = {"code": 0, "data": data}
        notices: list[str] = []
        if data is None or data == [] or data == {}:
            notices.append("本次无记录，不能推断数值为零。")
        if path.startswith(("/openapi/v1/fund/sales/", "/openapi/v1/tmt/")):
            notices.append("数据源最近一次同步未成功，仅供核对已有历史记录。")
        elif path.endswith("/guba-rank") and not data:
            notices.append("股吧排名暂无可核实的采集结果。")
        operation: dict = paths[path]["post"]
        note: str = operation.get("x-usage-note", "")
        if note:
            notices.append(note)
        if notices:
            response["notice"] = " ".join(notices)
        result: str = json.dumps(response, ensure_ascii=False)
        print(result.replace(token, "[已隐藏]"))
        return 0
    except (QueryError, MarketError) as error:
        print(error, file=sys.stderr)
    except ValueError:
        print("请检查 JSON 请求或本地配置格式。", file=sys.stderr)
    except (OSError, HTTPException):
        print("请检查网络、HTTPS 证书和配置目录权限。", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
