"""Offline contracts for the two public feeds used by --market."""
from __future__ import annotations

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from unittest.mock import MagicMock, patch

from yyqdata import query


class MarketTest(unittest.TestCase):
    def setUp(self) -> None:
        self.day = "2026-12-25"
        self.limits = dict(trade_date=self.day, as_of="11:31", realtime=False,
                           up_count=34, down_count=79, broken_count=28)
        self.sectors = dict(trade_date=self.day, plate_type="dc_l1", days=1,
                            as_of="11:30", unit="亿元", times=["09:30", "11:30"],
                            skipped_low_coverage=1, plates=[
                                dict(code="1", name="电子", cum=[1, -12], close_real_yi=None),
                                dict(code="2", name="银行", cum=[-2, 7], close_real_yi=None),
                                dict(code="3", name="汽车", cum=[-2, -8], close_real_yi=None),
                                dict(code="4", name="钢铁", cum=[3, 0], close_real_yi=None),
                            ])

    def get(self, hhmm: str = "12:05", *, ok: bool = True,
            status: int = 200, success: bool = True, plate_type: str = "") -> dict:
        now = datetime.fromisoformat(self.day + "T" + hhmm + "+08:00")
        out, err = io.StringIO(), io.StringIO()
        replies = []
        for data in (self.limits, self.sectors):
            reply = MagicMock(status=status)
            reply.read.return_value = json.dumps(dict(success=success, data=data)).encode()
            replies.append(reply)
        with patch.object(query, "HTTPSConnection") as conn, patch.object(query, "datetime") as dt, \
             patch.object(query, "get_token", side_effect=AssertionError("private key read")), \
             redirect_stdout(out), redirect_stderr(err):
            dt.now.return_value = now
            http = conn.return_value
            http.getresponse.side_effect = replies
            rc = query.main(["--market"] + (["--plate-type", plate_type] if plate_type else []))
            self.assertEqual(rc, 0 if ok else 1, err.getvalue())
            dt.now.assert_called_with(timezone(timedelta(hours=8)))
            self.assertEqual(http.request.call_count, 2)
            for call in http.request.call_args_list:
                self.assertEqual(call.args[0], "GET")
                self.assertNotIn("Authorization", str(call))
                self.assertNotIn("Cookie", str(call))
            self.assertEqual(http.request.call_args_list[0].args[1],
                             "/quant/api/dashboard/market/limit-sentiment")
            self.assertEqual(http.request.call_args_list[1].args[1],
                             "/quant/api/dashboard/sector-flow/animation?plate_type="
                             + (plate_type or "dc_l1") + "&top=50&days=1")
        if not ok:
            self.assertFalse(out.getvalue())
            self.assertTrue(err.getvalue())
            return {}
        return json.loads(out.getvalue())["data"]

    def test_midday_estimate_and_separate_clocks(self) -> None:
        d = self.get()
        self.assertEqual(d["session"], "午休")
        self.assertEqual(d["limits"]["up_count"], 34)
        self.assertEqual(d["limits"]["as_of"], "11:31")
        self.assertEqual(d["limits"]["state"], "盘中快照")
        s = d["sectors"]
        self.assertEqual((s["basis"], s["as_of"]), ("分钟方向估算", "11:30"))
        self.assertEqual((s["inflow_count"], s["outflow_count"], s["flat_count"]), (1, 2, 1))
        self.assertEqual(s["skipped_low_coverage"], 1)
        self.assertEqual(s["inflow"][0], {"name": "银行", "net_yi": 7})
        self.assertEqual(s["outflow"][0]["name"], "电子")

    def test_partial_close_never_mixes_estimates_with_actuals(self) -> None:
        self.sectors["plates"][0]["close_real_yi"] = 99
        d = self.get("15:10")
        self.assertEqual(d["limits"]["state"], "收盘待确认")
        self.assertEqual(d["sectors"]["basis"], "分钟方向估算")
        self.assertEqual(d["sectors"]["state"], "收盘待确认")
        self.assertTrue(d["sectors"]["delayed"])
        self.assertEqual(d["sectors"]["outflow"][0]["net_yi"], -12)

    def test_close_keeps_website_order_and_reports_main_flow_separately(self) -> None:
        self.limits.update(as_of=None, source_note="收盘确认：涨停分析表（limit_stat）。")
        for plate, net in zip(self.sectors["plates"], (1.5, -2.5, 0, 2)):
            plate["close_real_yi"] = net
        self.sectors["times"][-1] = self.sectors["as_of"] = "15:00"
        d = self.get("16:30")
        self.assertEqual(d["limits"]["state"], "收盘确认")
        s = d["sectors"]
        self.assertEqual((s["basis"], s["as_of"]), ("分钟方向估算", "15:00"))
        self.assertEqual((s["inflow"][0]["name"], s["outflow"][0]["net_yi"]), ("银行", -12))
        self.assertEqual((s["inflow_count"], s["outflow_count"]), (1, 2))
        self.assertEqual(s["rows"][0]["close_real_yi"], -2.5)
        self.assertEqual(s["close_main"]["basis"], "收盘主力净额")
        self.assertEqual(s["close_main"]["inflow"][0]["name"], "钢铁")
        self.assertEqual(s["close_main"]["outflow"][0]["net_yi"], -2.5)

    def test_close_confirmation_does_not_apply_to_both_feeds(self) -> None:
        self.limits.update(as_of="", source_note="收盘确认：涨停分析表（limit_stat）。")
        d = self.get("15:25")
        self.assertEqual(d["limits"]["state"], "收盘确认")
        self.assertEqual(d["sectors"]["state"], "收盘待确认")

    def test_do_not_report_previous_day_or_bad_series(self) -> None:
        self.limits["trade_date"] = "2026-12-24"
        self.assertIn("error", self.get()["limits"])
        self.sectors["trade_date"] = "2026-12-24"
        self.get("08:10", ok=False)
        self.sectors["trade_date"] = self.day
        self.sectors["plates"][0]["cum"] = [1]
        self.get(ok=False)

    def test_reject_bad_numbers_wrong_type_and_inconsistent_clock(self) -> None:
        self.limits["up_count"] = None
        for key, value in (("days", 5), ("plate_type", "sw_l1"), ("unit", "元"),
                           ("as_of", "11:29"), ("plates", [])):
            with self.subTest(key=key), patch.dict(self.sectors, {key: value}):
                self.get(ok=False)
        self.sectors["plates"][0]["cum"][-1] = float("nan")
        self.get(ok=False)

    def test_delay_during_trading_and_no_future_data(self) -> None:
        d = self.get("13:35")
        self.assertTrue(d["limits"]["delayed"])
        self.assertTrue(d["sectors"]["delayed"])
        self.get("10:00", ok=False)

    def test_reject_redirects_and_business_failure(self) -> None:
        self.get(status=302, ok=False)
        self.get(success=False, ok=False)

    def test_early_snapshot_and_incomplete_day_do_not_become_final(self) -> None:
        for plate in self.sectors["plates"]:
            plate["close_real_yi"] = 2.5
        self.assertEqual(self.get("15:31")["sectors"]["state"], "收盘待确认")
        self.sectors["times"][-1] = self.sectors["as_of"] = "15:30"
        self.assertEqual(self.get("15:31")["sectors"]["close_main"]["basis"], "收盘主力净额")
        for plate in self.sectors["plates"]:
            plate["close_real_yi"] = 0
        self.assertEqual(self.get("15:31")["sectors"]["state"], "收盘待确认")

    def test_pre_open_zeros_are_not_todays_trading(self) -> None:
        self.limits.update(as_of="09:15", up_count=0, down_count=0, broken_count=0)
        self.sectors["times"] = ["09:14", "09:15"]
        self.sectors["as_of"] = "09:15"
        self.get("09:17", ok=False)

    def test_lunch_does_not_accumulate_elapsed_trading_minutes(self) -> None:
        self.assertFalse(self.get("13:03")["sectors"]["delayed"])
        self.assertTrue(self.get("13:06")["sectors"]["delayed"])

    def test_site_default_includes_all_qualifying_industries_and_member_date(self) -> None:
        self.sectors.update(members_as_of="2026-12-24", skipped_low_coverage=0, plates=[
            dict(code=f"BK{i:04d}.DC", name=f"行业{i}", cum=[0, i - 23.5]) for i in range(30)
        ] + [dict(code="BK1217.DC", name="综合", members=19, total_members=21, cum=[0, -0.55])])
        s = self.get()["sectors"]
        self.assertEqual((s["classification"], s["plate_type"]), ("东财一级", "dc_l1"))
        self.assertEqual((len(s["rows"]), s["covered"], s["outflow_count"]), (31, 31, 25))
        self.assertEqual(s["members_as_of"], "2026-12-24")
        self.assertEqual(next(r for r in s["rows"] if r["name"] == "综合"),
                         dict(code="BK1217.DC", name="综合", members=19, total_members=21,
                              net_yi=-0.55, close_real_yi=None))
        self.assertIsNone(s["close_main"])

    def test_shenwan_only_when_explicit_and_never_silently_substituted(self) -> None:
        self.sectors.update(plate_type="sw_l1")
        self.assertIn("error", self.get()["sectors"])
        sw = self.get(plate_type="sw_l1")["sectors"]
        self.assertEqual((sw["classification"], sw["plate_type"]), ("申万一级", "sw_l1"))
        self.assertEqual((sw["covered"], sw["skipped_low_coverage"]), (4, 1))
        self.assertIsNone(sw["members_as_of"])

    def test_duplicate_sector_code_must_not_double_count(self) -> None:
        self.sectors["plates"][0]["code"] = self.sectors["plates"][1]["code"]
        self.assertIn("error", self.get()["sectors"])

    def test_partial_disclosure_preserves_individual_values_without_ranking_them(self) -> None:
        self.sectors["plates"][0]["close_real_yi"] = 99
        self.assertIsNone(self.get()["sectors"]["rows"][-1]["close_real_yi"])
        self.sectors["times"][-1] = self.sectors["as_of"] = "15:00"
        s = self.get("15:10")["sectors"]
        self.assertEqual(s["state"], "收盘待确认")
        self.assertIsNone(s["close_main"])
        self.assertEqual(s["rows"][-1]["close_real_yi"], 99)
        self.assertIsNone(s["rows"][0]["close_real_yi"])
        self.assertEqual(s["outflow"][0]["net_yi"], -12)
