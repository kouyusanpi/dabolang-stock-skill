"""Offline checks for the release notes, request fields and safety guidance."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from typing import Any

ROOT: Path = Path(__file__).resolve().parents[1]
APP: Path = ROOT / "yyqdata"
REF: Path = APP / "references"
SPEC: dict[str, Any] = json.loads((REF / "openapi.json").read_text(encoding="utf-8"))
PATHS: dict[str, Any] = SPEC["paths"]
DOCS: dict[str, str] = {str(p.relative_to(ROOT)): p.read_text(encoding="utf-8")
                        for p in [ROOT / "README.md", *APP.rglob("*.md")]}


class ReleaseContract(unittest.TestCase):
    def test_catalog(self) -> None:
        self.assertEqual(SPEC["info"]["version"], "3.10.3")
        self.assertIn("version: 3.10.3\n", DOCS["yyqdata/SKILL.md"])
        endpoints: dict[str, Any] = {k: v for k, v in PATHS.items()
                                    if k not in ("/openapi/v1/token/info", "/openapi/v1/whoami")}
        self.assertEqual(len(endpoints), 209)
        self.assertEqual(len({v["post"]["x-scope"] for v in endpoints.values()}), 23)
        self.assertEqual(sum(k.endswith("/execute") for k in endpoints), 3)
        for k, v in endpoints.items():
            self.assertEqual(v["get"]["x-scope"], v["post"]["x-scope"])
            self.assertIn(f"`{k}`", DOCS["yyqdata/references/api-catalog.md"])
            self.assertIn(f"### `{k}`", DOCS["yyqdata/references/api-full-spec.md"])
            if k.endswith("/execute"):
                self.assertTrue(v["post"]["x-mutating"])
                self.assertIn("重算", v["get"]["description"])

    def test_cross_asset_units(self) -> None:
        schemas = SPEC["components"]["schemas"]
        for model, field, unit in (
            ("CbDailyModel", "amount", "万元"), ("CbFactorProModel", "amount", "万元"),
            ("BondBlkModel", "amount", "万元"), ("BondBlkDetailModel", "amount", "万元"),
            ("BondBlkModel", "vol", "万手"), ("BondBlkDetailModel", "vol", "万手"),
            ("OptionDailyModel", "amount", "万元"), ("OptionDailyModel", "vol", "手"),
            ("EtfKlineModel", "amount", "千元"), ("EtfShareModel", "totalShare", "万份"),
            ("EtfShareModel", "totalSize", "万元"), ("FundShareModel", "fdShare", "万份"),
            ("SgeDailyModel", "pctChange", "前收"), ("SgeDailyModel", "chg", "均价"),
            ("MacroCpiModel", "townAccu", "基期"), ("MacroCpiModel", "cntAccu", "基期"),
        ):
            with self.subTest(model=model, field=field):
                description = schemas[model]["properties"][field]["description"]
                self.assertIn(unit, description)
                self.assertIn(description, DOCS["yyqdata/references/api-full-spec.md"])
        for op in ("get", "post"):
            for endpoint in ("/fund/etf/kline/daily", "/derivative/sge/kline/daily", "/market/macro/cpi",
                             "/bond/cb/daily", "/bond/blk-detail", "/derivative/option/kline/daily"):
                info = PATHS["/openapi/v1" + endpoint][op]
                self.assertTrue(info.get("x-usage-note"))
                self.assertEqual(info["responses"]["401"]["description"].count("231="), 1)

    def test_live_response_fields(self) -> None:
        models = SPEC["components"]["schemas"]
        self.assertEqual(models["StockSwClassifyHeatMapModel"]["properties"]["details"]["type"], "array")
        for m, f in [("StockKLineTypeInfoModel", "klineType"), ("FundBasicModel", "mfee"),
                     ("FuturesBasicModel", "dmodeDesc"), ("SgeBasicModel", "punit")]:
            self.assertIn(f, models[m]["properties"])
        for model, field, unit in [("MainboardMarketDataModel", "netAmount", "（元）"),
                                   ("TdxDailyModel", "bmNet", "主力"), ("BakBasicModel", "totalAssets", "亿元"),
                                   ("StockDividendModel", "cashDiv", "税后"), ("StockDividendModel", "cashDivTax", "税前")]:
            self.assertIn(unit, models[model]["properties"][field]["description"])

    def test_subscription(self) -> None:
        text: str = json.dumps(SPEC, ensure_ascii=False)
        for name, content in {**DOCS, "spec": text}.items():
            with self.subTest(file=name):
                match: re.Match[str] | None = re.search(
                    r"套餐|最低档|免费档|付费档|x-plans|x-min-plan|(?i:\bultra\b|\bplus\b)", content)
                self.assertFalse(match, str(match))
                self.assertIn("订阅", content)
        for p in ("README.md", "yyqdata/SKILL.md", "yyqdata/INSTALL-AGENT.md"):
            for word in ("股票", "衍生品", "实时分钟", "试用", "额度", "Key", "whoami"):
                self.assertIn(word, DOCS[p])
        fields: dict[str, Any] = SPEC["components"]["schemas"]["WhoamiModel"]["properties"]
        self.assertEqual(set(fields), {"products", "scopes", "allowedPaths", "rateLimitPerMin", "expireAt",
                                       "trialActive", "trialDaysLeft", "llmHint"})
        self.assertEqual(fields["products"]["items"]["type"], "string")
        for code in (230, 231, 235):
            self.assertIn(str(code), PATHS["/openapi/v1/stock/kline/daily"]["post"]["responses"]["401"]["description"])

    def test_hsgt(self) -> None:
        fields: dict[str, Any] = SPEC["components"]["schemas"]["HsgtMoneyflowModel"]["properties"]
        for key in ("hgt", "sgt", "northMoney", "ggtSs", "ggtSz", "southMoney"):
            description: str = fields[key]["description"]
            self.assertIn("百万元", description)
            if key in ("hgt", "sgt", "northMoney"):
                self.assertIn("成交额", description)
            self.assertIn(description, DOCS["yyqdata/references/api-full-spec.md"])
        for name in ("yyqdata/SKILL.md", "yyqdata/references/api-quick-reference.md"):
            rows: list[str] = [line for line in DOCS[name].splitlines() if "hsgt-moneyflow" in line]
            self.assertTrue(any("百万元" in line and "成交额" in line for line in rows))
            self.assertFalse(any(re.search(r"(?<!百)万元|北向资金净流入", line) for line in rows))

    def test_verified_parameters(self) -> None:
        cases: tuple[tuple[str, str, str], ...] = (
            ("derivative/futures/kline/weekly-monthly", "freq", "week"),
            ("stock/hk/minute", "freq", "1min"),
            ("stock/kline/minute", "endDate", "YYYYMMDDHHmm"),
            ("stock/us/basic", "tsCode", "AAPL"),
        )
        for suffix, field, expected in cases:
            key: str = "/openapi/v1/" + suffix
            op: dict[str, Any] = PATHS[key]
            schema: str = op["post"]["requestBody"]["content"]["application/json"]["schema"]["$ref"].split("/")[-1]
            desc: str = SPEC["components"]["schemas"][schema]["properties"][field]["description"]
            self.assertIn(expected, desc)
            param: dict[str, Any] = next(v for v in op["get"]["parameters"] if v["name"] == field)
            self.assertEqual(param["description"], desc)
            self.assertIn(expected, DOCS["yyqdata/references/api-full-spec.md"].split(f"### `{key}`")[1].split("\n### ")[0])
        for source in [*DOCS.values(), json.dumps(SPEC, ensure_ascii=False)]:
            found: re.Match[str] | None = re.search(r"AAPL\.O|MSFT\.O|JPM\.N|取完整交易日时传次日|恒返空|PG 迁移缺口", source)
            self.assertFalse(found, str(found))

    def test_minute_unit_contract_and_constituents(self) -> None:
        schemas = SPEC["components"]["schemas"]
        for model in ("StockCandlesMinutesModel", "StockIndexCandlesMinuteModel", "IdxMinsModel"):
            props = schemas[model]["properties"]
            self.assertIn("（股）", props["vol"]["description"])
            self.assertIn("（元）", props["amount"]["description"])
        self.assertIn("当前成分", schemas["ThsMemberModel"]["properties"]["isNew"]["description"])
        self.assertNotIn("885589.TI", PATHS["/openapi/v1/stock/market/ths-concept"]["post"]["description"])
        self.assertNotIn("该 K 内成交额（千元）", DOCS["yyqdata/references/api-full-spec.md"])

    def test_market_units_and_classification(self) -> None:
        for suffix in ("kline/daily", "main/snapshot", "main/history"):
            path: str = "/openapi/v1/stock/index/" + suffix
            self.assertIn("千元", PATHS[path]["post"]["description"])
        for filename, content in DOCS.items():
            with self.subTest(filename=filename):
                outdated: re.Match[str] | None = re.search(
                    r"默认 `.*?60min.*?`$|28 个一级行业|暂未运行|约滞后 1~2 个月", content, flags=re.MULTILINE)
                self.assertFalse(outdated, str(outdated))

    def test_coverage_notes(self) -> None:
        annotated: list[str] = [k for k, v in PATHS.items() if v["post"].get("x-usage-note")]
        self.assertGreaterEqual(len(annotated), 60)
        for k in annotated:
            note: str = PATHS[k]["post"]["x-usage-note"]
            self.assertEqual(note, PATHS[k]["get"]["x-usage-note"])
            self.assertIn(note, DOCS["yyqdata/references/api-full-spec.md"])

    def test_short_term_and_coverage_semantics(self) -> None:
        schemas: dict[str, Any] = SPEC["components"]["schemas"]
        for name in ("allowedPaths", "expireAt"):
            self.assertTrue(schemas["WhoamiModel"]["properties"][name].get("nullable"))
        factors: dict[str, Any] = schemas["StockShortTermTechModel"]["properties"]
        for name in ("morningStrength", "afternoonTrend"):
            self.assertTrue(factors[name]["nullable"])
            self.assertIn("分钟", factors[name]["description"])
        for name in ("resistanceLevel", "supportLevel", "volumeBias"):
            self.assertIn("%", factors[name]["description"])
        self.assertIn("市盈率", factors["attentionScore"]["description"])
        for path, expected in {
            "market/macro/monthly": "分项",
            "stock/kline/index-minute": "1min",
            "stock/indicator/short-term": "前复权",
            "stock/shareholder/holder/find-stocks": "十大流通股东",
            "stock/shareholder/holder/holdings": "十大流通股东",
            "stock/shareholder/classify/list": "季末",
            "stock/shareholder/ggt-monthly": "南向交易日",
        }.items():
            self.assertIn(expected, PATHS["/openapi/v1/" + path]["post"]["x-usage-note"])
        for period in ("Daily", "Monthly"):
            operations: dict[str, Any] = PATHS["/openapi/v1/stock/shareholder/ggt-" + period.lower()]
            self.assertFalse(any(p["required"] for p in operations["get"]["parameters"] if p["name"] == "tsCode"))
            schema: str = operations["post"]["requestBody"]["content"]["application/json"]["schema"]["$ref"]
            self.assertNotIn("tsCode", schemas[schema.split("/")[-1]].get("required", []))
            for key, field in schemas[f"Ggt{period}Model"]["properties"].items():
                if key.endswith(("Vol", "Volume")):
                    self.assertIn("万笔", field["description"])
                if key.endswith(("Amt", "Amount")):
                    self.assertIn("亿元", field["description"])
