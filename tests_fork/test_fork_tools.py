from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_divergence  # noqa: E402
import check_links  # noqa: E402


class GeminiLocalMcpForkTests(unittest.TestCase):
    def test_upstream_baseline_and_watermarks(self) -> None:
        data = json.loads((ROOT / "tools/upstream_baseline.json").read_text(encoding="utf-8"))
        self.assertEqual(data["repo"], "https://github.com/shino369/gemini-local-mcp.git")
        self.assertEqual(len(data["reviewed_through"]), 40)
        self.assertIsInstance(data["reviewed_pr_through"], int)
        self.assertIsInstance(data["reviewed_issue_through"], int)

    def test_package_json_and_deferrals_parse(self) -> None:
        pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(pkg["name"], "gemini-local-mcp")
        deferrals = json.loads((ROOT / ".github/dependency-deferrals.json").read_text(encoding="utf-8"))
        self.assertIn("deferrals", deferrals)

    def test_check_links_and_divergence_pass(self) -> None:
        self.assertEqual(check_links.main(ROOT), 0)
        with mock.patch.object(sys, "argv", ["check_divergence.py"]):
            self.assertEqual(check_divergence.main(), 0)


if __name__ == "__main__":
    unittest.main()
