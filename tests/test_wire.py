"""Observed response names differ from some Java fields. Check the public contract."""
from __future__ import annotations

import json
import unittest
from pathlib import Path
from typing import Any

APP: Path = Path(__file__).resolve().parents[1] / "yyqdata"
REF: Path = APP / "references"
SPEC: dict[str, Any] = json.loads((REF / "openapi.json").read_text(encoding="utf-8"))
MODELS: dict[str, Any] = SPEC["components"]["schemas"]
FULL: str = (REF / "api-full-spec.md").read_text(encoding="utf-8")
QUICK: str = (REF / "api-quick-reference.md").read_text(encoding="utf-8")
SKILL: str = (APP / "SKILL.md").read_text(encoding="utf-8")


class WireTests(unittest.TestCase):
    def test_financial_names(self) -> None:
        for model, names in {
            "BseMappingModel": "ocode ncode",
            "IncomeStatementModel": "nincome nincomeAttrP",
            "ExpressModel": "nincome",
            "CashFlowStatementModel": (
                "cfrSaleSg cpaidGoodsS cpaidToForEmpl cpaidForTaxes ncashflowAct cpayAcqConstFiolta "
                "crecpReturnInvest cpaidInvest ncashflowInvAct crecpBorrow crecpCapContrib "
                "cpayDistDpcpIntExp ncashFlowsFncAct ccashEquBegPeriod ccashEquEndPeriod"
            ),
            "FinancialIndicatorDetailModel": "qeps qroe qnetprofitMargin qnetprofitYoy qocfToOr",
            "ForecastModel": "pchangeMin pchangeMax",
            "EtfBasicModel": "cname",
            "BoDailyModel": "ppc", "BoWeeklyModel": "ppc",
            "BoMonthlyModel": "ppc mratio", "BoCinemaModel": "cname ppc",
        }.items():
            with self.subTest(model=model):
                self.assertFalse(set(names.split()) - set(MODELS[model]["properties"]))
                for name in names.split():
                    self.assertIn(f"| `{name}` |", FULL, name)
        for bad in (".nIncome", ".cName,", "大写 C：`oCode`", "字段大写 C"):
            self.assertNotIn(bad, SKILL, bad)

    def test_formatted_dates(self) -> None:
        for model, keys in {
                "StockShareholderHoldingModel": ["annDate", "endDate"],
                "OptionContractModel": ["sMonthDate", "smonthDate", "maturityDate", "listDate",
                                        "delistDate", "lastEdate", "lastDdate"]}.items():
            for key in keys:
                prop = MODELS[model]["properties"][key]
                self.assertEqual(prop["type"], "string")
                if key.lower() == "smonthdate":
                    self.assertRegex("2027-01", prop["pattern"])
                    self.assertNotRegex("2027-01-27", prop["pattern"])
                else:
                    self.assertEqual(prop["format"], "date")

    def test_units_and_coverage(self) -> None:
        for field in ("holdAmount", "holdChange"):
            desc: str = MODELS["StockShareholderHoldingModel"]["properties"][field]["description"]
            self.assertIn("股", desc)
            self.assertNotIn("万股", desc)
        self.assertIn("100", MODELS["StockKLineTypeInfoModel"]["properties"]["data"]["description"])
        self.assertIn("形态", MODELS["StockKLineTypeInfoModel"]["properties"]["klineType"]["description"])
        self.assertIn("混合", MODELS["FundSalesVolModel"]["properties"]["fundScale"]["description"])
        self.assertIn("非货币", MODELS["FundSalesVolModel"]["properties"]["scale"]["description"])
        self.assertIn("环比", MODELS["BoDailyModel"]["properties"]["upRatio"]["description"])
        self.assertIn("占比", MODELS["BoMonthlyModel"]["properties"]["mratio"]["description"])
        for text in (json.dumps(SPEC, ensure_ascii=False), FULL, QUICK, SKILL):
            for bad in ("GBP/CHF，可选，默认全部", "非货基亿元", "变动万股", "季度（fund-sales-vol，如"):
                self.assertNotIn(bad, text, bad)

    def test_public_holder_and_screening_instructions(self) -> None:
        self.assertNotIn("全称从 `find-stocks` 响应", SKILL)
        self.assertNotIn("全称可从 find-stocks 结果", FULL)
        self.assertNotIn("基于报告期内 K 线", FULL)
        self.assertIn("find-stocks` 只返回股票信息", SKILL)
        for text in (FULL, QUICK):
            self.assertIn("核对返回的 `cname`", text)
