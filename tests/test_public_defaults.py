"""Test the published API contract without network access or credentials."""

import json
import unittest
from pathlib import Path
from typing import Any

from yyqdata import query

ROOT: Path = Path(__file__).resolve().parents[1]
SKILL: Path = ROOT / "yyqdata"
BASE: str = "https://www.yyqyx.com"


class PublicDefaults(unittest.TestCase):
    def test_metadata_is_a_mapping_for_codex_and_openclaw(self) -> None:
        frontmatter: str = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        value: str = next(line for line in frontmatter.splitlines() if line.startswith("metadata:"))
        # A one-line JSON object is also a YAML mapping. Quoting it breaks Codex discovery.
        raw: str = value.partition(":")[2].strip()
        self.assertTrue(raw.startswith("{") and raw.endswith("}"))
        self.assertEqual(json.loads(raw)["openclaw"]["homepage"], BASE + "/")

    def test_version_and_address(self) -> None:
        config = json.loads((SKILL / "config.json.example").read_text(encoding="utf-8"))
        self.assertEqual(config["token"], "")
        self.assertEqual(config["base_url"], BASE)
        self.assertEqual(query.BASE, BASE)
        spec = json.loads(query.SPEC.read_text(encoding="utf-8"))
        self.assertEqual(spec["servers"][0]["variables"]["baseUrl"]["default"], BASE)
        skill: str = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn(f'version: {spec["info"]["version"]}\n', skill)
        self.assertIn(f'default: "{BASE}"', skill)
        self.assertIn(query.DAILY, spec["paths"])
        self.assertIn(query.WHOAMI, spec["paths"])

    def test_download_instructions(self) -> None:
        for path in (ROOT / "README.md", SKILL / "INSTALL-AGENT.md", SKILL / "SKILL.md"):
            with self.subTest(path=path):
                text: str = path.read_text(encoding="utf-8")
                self.assertIn("query.py --apply-free", text)
                self.assertIn(BASE, text)
                self.assertNotIn("未配置地址", text)
                self.assertNotIn("先设置 HTTPS 服务地址", text)

    def test_success_contract(self) -> None:
        self.assertFalse(any("0/200 成功" in line or "0 / 200 成功" in line for line in
                             query.SPEC.read_text(encoding="utf-8").splitlines()))

    def test_dc_plate_amounts_are_signed_yuan_in_all_references(self) -> None:
        spec: dict[str, Any] = json.loads(query.SPEC.read_text(encoding="utf-8"))
        full: str = (query.SPEC.parent / "api-full-spec.md").read_text(encoding="utf-8")
        quick: str = (query.SPEC.parent / "api-quick-reference.md").read_text(encoding="utf-8")
        amounts: tuple[str, ...] = ("netAmount", "buyElgAmount", "buyLgAmount", "buyMdAmount", "buySmAmount")
        for suffix in ("", "/list", "/cash-flow"):
            path: str = "/openapi/v1/stock/market/plate" + suffix
            ok: dict[str, Any] = spec["paths"][path]["post"]["responses"]["200"]
            schema: dict[str, Any] = ok["content"]["application/json"]["schema"]
            ref: str = schema["allOf"][1]["properties"]["data"]["items"]["$ref"]
            model: str = ref.rsplit("/", 1)[1]
            fields: dict[str, dict[str, str]] = spec["components"]["schemas"][model]["properties"]
            table: str = full.split(f"### `{path}`", 1)[1].split("\n### ", 1)[0]
            summary: str = quick.split(f"### `POST {path}`", 1)[1].split("\n### ", 1)[0]
            with self.subTest(endpoint=path):
                for name in (amounts[:1] if suffix == "/list" else amounts):
                    description: str = fields[name]["description"]
                    self.assertIn("（元）", description)
                    self.assertIn("净流入", description)
                    self.assertIn("净流出", description)
                    self.assertIn(f"| `{name}` | 数值(decimal) | {description} |", table)
                    self.assertIn(f"{name}(元)", summary)
                    self.assertIn("%", fields[name + "Rate"]["description"])
                    self.assertIn(f"{name}Rate(%)", summary)

    def test_today_market_route_precedes_openapi_authorization(self) -> None:
        instructions: str = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(instructions.index("query.py --market"), instructions.index("query.py --whoami"))
        for path in (ROOT / "README.md", SKILL / "SKILL.md", SKILL / "INSTALL-AGENT.md", SKILL / "README.md"):
            text: str = path.read_text(encoding="utf-8")
            self.assertIn("query.py --market", text)
            self.assertIn("免 Key", text)
        self.assertIn("market/limit-sentiment", instructions)
        self.assertIn("sector-flow/animation", instructions)
        self.assertNotIn("netAmount=净流入万元", instructions)

    def test_sector_instructions_match_dashboard_and_keep_close_separate(self) -> None:
        for path in (ROOT / "README.md", SKILL / "SKILL.md", SKILL / "INSTALL-AGENT.md"):
            with self.subTest(path=path):
                text: str = path.read_text(encoding="utf-8")
                self.assertIn("东财一级", text)
                self.assertIn("--plate-type sw_l1", text)
                self.assertIn("close_main", text)
                self.assertNotIn("改按收盘主力", text)
        instructions: str = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("plate_type=dc_l1&top=50&days=1", instructions)
        self.assertNotIn("plate_type=sw_l1&top=50&days=1&date=", instructions)
