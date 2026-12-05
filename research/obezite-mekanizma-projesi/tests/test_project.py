"""Regression shield for the obezite-mekanizma-projesi research workspace."""

from __future__ import annotations

import ast
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "08_ARACLAR"
sys.path.insert(0, str(TOOLS))

import uret  # noqa: E402


class SourceHealthTest(unittest.TestCase):
    def test_all_python_sources_parse(self):
        folders = ("06_MAKALELER", "07_ANALIZ/betik", "08_ARACLAR")
        for folder in folders:
            for path in sorted((ROOT / folder).rglob("*.py")):
                with self.subTest(path=path.relative_to(ROOT).as_posix()):
                    ast.parse(path.read_text(encoding="utf-8-sig"))

    def test_split_defter_is_utf8(self):
        path = TOOLS / "split_defter.py"
        text = path.read_bytes().decode("utf-8")
        self.assertIn("iddia-defteri", text)

    def test_readme_is_cold_start_ready(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text), 22500)
        self.assertIn("Cold-Start Quick Reference", text)
        self.assertIn("What's Inside", text)
        self.assertIn("```text", text)

    def test_moved_status_archive_is_preserved(self):
        archive = ROOT / "00_ARSIV" / "DURUM-KAYDI-2026-10-22.md"
        self.assertGreater(len(archive.read_text(encoding="utf-8")), 40000)


class LedgerToolTest(unittest.TestCase):
    def test_chunk_names_follow_the_500_claim_window(self):
        self.assertEqual(
            uret.chunk_adi(1), ("iddia-defteri-0001-0500.md", 1, 500)
        )
        self.assertEqual(
            uret.chunk_adi(501), ("iddia-defteri-0501-1000.md", 501, 1000)
        )

    def test_bol_keeps_every_line_and_routes_by_claim_number(self):
        lines = ["onsoz", "| **1** | a |", "| **2** | b |", "| **501** | c |"]
        onsoz, kutular, sira = uret.bol(lines)
        self.assertEqual(onsoz, ["onsoz"])
        self.assertEqual(
            sira, ["iddia-defteri-0001-0500.md", "iddia-defteri-0501-1000.md"]
        )
        self.assertEqual(kutular[sira[0]]["ids"], [1, 2])
        self.assertEqual(kutular[sira[1]]["ids"], [501])
        self.assertEqual(
            [line for chunk in sira for line in kutular[chunk]["satir"]], lines[1:]
        )


if __name__ == "__main__":
    unittest.main()
