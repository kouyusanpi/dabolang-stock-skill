"""Test the published API contract without network access or credentials."""

import json
import unittest
from pathlib import Path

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
