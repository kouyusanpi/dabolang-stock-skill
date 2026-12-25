"""Offline checks for the installed Skill, without contacting the data service."""
from __future__ import annotations

import io
from datetime import datetime, timedelta, timezone
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import MagicMock, patch

from yyqdata import query

TOKEN = "stk_live_" + "x" * 32
BASE = "https://www.yyqyx.com"
DAILY = "/openapi/v1/stock/kline/daily"


class QueryTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.saved = root / "user" / "yyqdata" / "config.json"
        self.local = root / "skill" / "config.json"
        self.local.parent.mkdir()
        env = patch.dict(os.environ, {"XDG_CONFIG_HOME": str(root / "user")}, clear=True)
        env.start()
        self.addCleanup(env.stop)
        config = patch.object(query, "LOCAL_CONFIG", self.local)
        config.start()
        self.addCleanup(config.stop)
        client = patch.object(query, "HTTPSConnection")
        self.connect = client.start()
        self.addCleanup(client.stop)
        self.http = self.connect.return_value

    def reply(self, data: object, code: int = 0, status: int = 200) -> MagicMock:
        response = MagicMock(status=status)
        response.read.return_value = json.dumps({"code": code, "msg": TOKEN, "data": data}).encode()
        return response

    def cli(self, *args: str, ok: bool = True) -> str:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            result = query.main(list(args))
        self.assertNotIn(TOKEN, out.getvalue() + err.getvalue())
        self.assertEqual(result == 0, ok, err.getvalue())
        self.assertFalse(err.getvalue() if ok else out.getvalue())
        return out.getvalue() if ok else err.getvalue()

    def test_apply_once_default_query_then_reuse(self) -> None:
        rows = [{"tsCode": "600519.SH", "close": 1500}]
        self.http.getresponse.side_effect = [
            self.reply({"rawToken": TOKEN}), self.reply(rows), self.reply(rows)
        ]
        self.assertEqual(json.loads(self.cli("--apply-free"))["data"], rows)
        self.assertFalse(self.local.exists())
        self.assertEqual(self.saved.stat().st_mode & 0o777, 0o600)
        self.assertEqual(json.loads(self.saved.read_text()), {"token": TOKEN, "base_url": BASE})
        self.cli("--apply-free")
        self.assertEqual(self.http.request.call_count, 3)
        start, data, again = self.http.request.call_args_list
        self.assertEqual(start.args[:2], ("POST", "/public/apply-token"))
        self.assertEqual(json.loads(start.args[2]), {})
        self.assertNotIn("Authorization", start.args[3])
        self.assertEqual(self.connect.call_args.args[0], "www.yyqyx.com")
        self.assertEqual(data.args[:2], ("POST", DAILY))
        today = datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d")
        self.assertEqual(json.loads(data.args[2]), {
            "tsCode": "600519.SH", "type": 11, "page": 1, "size": 5, "endDate": today
        })
        self.assertEqual(data.args[3]["Authorization"], "Bearer " + TOKEN)
        self.assertEqual(again, data)
        self.assertEqual(self.http.close.call_count, 3)

    def test_daily_cutoff_uses_shanghai_date_and_preserves_explicit_range(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        self.http.getresponse.return_value = self.reply([])
        today = datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d")
        for end in (None, "20241231"):
            body = {"tsCode": "000001.SZ", "startDate": "20241201"}
            if end:
                body["endDate"] = end
            self.cli("--path", DAILY, "--body", json.dumps(body))
            sent = json.loads(self.http.request.call_args.args[2])
            self.assertEqual(sent, dict(body, endDate=end or today))

    def test_whoami_and_alias_only_return_safe_fields(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        safe = {"products": ["STOCK"], "expireAt": None, "trialActive": False, "trialDaysLeft": 0, "scopes": ["stock.kline"], "rateLimitPerMin": 10, "allowedPaths": DAILY}
        self.http.getresponse.return_value = self.reply(
            dict(safe, tierLabel="old", ownerName="private", clientIp="private", tokenPrefix=TOKEN[:13])
        )
        for args in (["--whoami"], ["--path", "/openapi/v1/token/info"]):
            self.assertEqual(json.loads(self.cli(*args)), {"code": 0, "data": safe})
        self.assertFalse(self.saved.exists())

    def test_execute_is_never_sent_by_query_client(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        for kind in ("ml", "momentum", "value"):
            path = f"/openapi/v1/stock/selection/{kind}/execute"
            self.assertIn("只读", self.cli("--path", path, ok=False))
        self.connect.assert_not_called()

    def test_empty_result_and_historical_data_are_labeled(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        self.http.getresponse.side_effect = [self.reply([]), self.reply([{"year": 2019}])]
        for path, expected in [("tmt/bo-daily", "无记录"), ("fund/sales/ratio", "历史")]:
            data = json.loads(self.cli("--path", "/openapi/v1/" + path))
            self.assertIn(expected, data["notice"])
            self.assertIn("数据源", data["notice"])
            self.assertEqual(data["code"], 0)

    def test_authorization_errors(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        for code, expected in [(230, "暂停"), (231, "订阅"), (235, "登记")]:
            self.http.getresponse.return_value = self.reply(None, code)
            self.assertIn(expected, self.cli(ok=False))

    def test_token_priority_and_custom_query(self) -> None:
        self.saved.parent.mkdir(parents=True)
        self.saved.write_text(json.dumps({"token": TOKEN + "1"}))
        self.local.write_text(json.dumps({"token": TOKEN + "2"}))
        self.http.getresponse.return_value = self.reply([])
        path = "/openapi/v1/stock/basic/search"
        for suffix in ("2", "3"):
            if suffix == "3":
                os.environ["YYQDATA_TOKEN"] = TOKEN + suffix
            self.cli("--path", path, "--body", '{"nameOrCode":"茅台"}')
            method, route, body, headers = self.http.request.call_args.args
            self.assertEqual((method, route), ("POST", path))
            self.assertEqual(json.loads(body), {"nameOrCode": "茅台"})
            self.assertEqual(headers["Authorization"], "Bearer " + TOKEN + suffix)

    def test_missing_invalid_or_mismatched_config_never_sends(self) -> None:
        self.assertIn("--apply-free", self.cli(ok=False))
        for address in ("https://example.org", "http://www.yyqyx.com"):
            os.environ["YYQDATA_API_BASE_URL"] = address
            self.cli("--apply-free", ok=False)
        del os.environ["YYQDATA_API_BASE_URL"]
        self.local.write_text(json.dumps({"token": TOKEN, "base_url": "https://example.org"}))
        self.cli("--apply-free", ok=False)
        self.local.write_text("{")
        self.cli("--apply-free", ok=False)
        self.connect.assert_not_called()

    def test_bad_path_or_body_checked_before_signup(self) -> None:
        for args in (["--path", "/public/apply-token"], ["--path", DAILY + "?a=1"],
                     ["--path", "//example.org"], ["--path", "/openapi/v1/no-such"],
                     ["--body", "[]"], ["--body", "{"], ["--body", '{"size":NaN}']):
            self.cli("--apply-free", *args, ok=False)
        self.connect.assert_not_called()

    def test_no_redirect_or_business_error_as_success(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        for status, code in ((307, 0), (401, 205), (200, 200), (200, 206)):
            self.http.getresponse.return_value = self.reply(None, code, status)
            error = self.cli(ok=False)
            self.assertIn(str(code or status), error)
        self.assertEqual(self.http.request.call_count, 4)

    def test_failed_or_in_progress_signup(self) -> None:
        self.http.getresponse.return_value = self.reply({})
        self.cli("--apply-free", ok=False)
        self.assertFalse(self.saved.exists())
        self.assertFalse(any(self.saved.parent.iterdir()))
        self.saved.with_suffix(".pending").touch()
        self.cli("--apply-free", ok=False)
        self.assertEqual(self.http.request.call_count, 1)

    def test_credential_is_not_lost_if_config_appears_during_signup(self) -> None:
        def concurrent_write() -> MagicMock:
            self.saved.write_text('{"token":"preexisting"}')
            return self.reply({"rawToken": TOKEN})

        self.http.getresponse.side_effect = concurrent_write
        self.assertIn("config.pending", self.cli("--apply-free", ok=False))
        self.assertEqual(json.loads(self.saved.read_text())["token"], "preexisting")
        self.assertEqual(json.loads(self.saved.with_suffix(".pending").read_text())["token"], TOKEN)

    def test_bad_response_does_not_leak_or_issue_again(self) -> None:
        os.environ["YYQDATA_TOKEN"] = TOKEN
        response = MagicMock(status=502)
        response.read.return_value = TOKEN.encode()
        self.http.getresponse.return_value = response
        self.assertIn("502", self.cli("--apply-free", ok=False))
        self.assertEqual(self.http.request.call_count, 1)

    def test_network_failure_does_not_echo_details(self) -> None:
        self.http.request.side_effect = OSError(TOKEN)
        self.cli("--apply-free", ok=False)
        self.assertFalse(self.saved.exists())
        self.http.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
