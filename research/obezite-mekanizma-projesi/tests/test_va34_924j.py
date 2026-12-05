"""Checks for the public one-day VA34 proxy audit."""

import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "07_ANALIZ" / "betik"))
import va34_924j_audit as audit  # noqa: E402


class ProxyAuditTest(unittest.TestCase):
    def test_counts_people_once_and_keeps_overlapping_codes_visible(self):
        frame = pd.DataFrame({
            "SEQN": [1, 1, 1, 2, 3, 4, 5],
            "DR1DRSTZ": [1, 1, 1, 1, 2, 1, 1],
            "DR1IFDCD": [92410210, 92410320, 92410320, 92410310,
                          92410210, 92410320, 11110000],
            "DR1ISUGR": [0.0, 0.0, 0.0, 0.5, 0.0, None, 2.0],
        })
        result = audit.summarize(frame)
        self.assertEqual(result["reliable_people_with_food_records"], 4)
        self.assertEqual(result["proxy_people"], 2)
        self.assertEqual(result["water_people"], 1)
        self.assertEqual(result["diet_cola_people"], 1)
        self.assertEqual(result["regular_cola_people"], 1)
        self.assertEqual(result["water_and_diet_cola_people"], 1)


if __name__ == "__main__":
    unittest.main()
