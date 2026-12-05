"""Regression checks for the VA17D historical denominator audit."""
import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "07_ANALIZ" / "betik"))
import va17d_kod_audit as audit  # noqa: E402


class FoodCodeAuditTest(unittest.TestCase):
    def test_grams_summary_excludes_people_with_any_incomplete_record(self):
        data = pd.DataFrame({"SEQN": [1, 1, 2, 2], "DR1IFDCD": [10] * 4,
                             "DR1INIAC": [2.0, 4.0, 3.0, None],
                             "DR1IGRMS": [100.0, 200.0, 100.0, 100.0], "DR1DRSTZ": [1] * 4})
        result = audit.grams_summary(data, 10)
        self.assertEqual(result["complete_people"], 1)
        self.assertEqual(result["incomplete_people"], 1)
        self.assertEqual(result["mean_grams"], 300.0)
        self.assertEqual(result["mg_per_100g"], 2.0)

    def test_selected_code_counts_people_and_does_not_treat_missing_niacin_as_zero(self):
        data = pd.DataFrame({"SEQN": [1, 1, 2, 3, 4], "DR1IFDCD": [10, 10, 10, 20, 10],
                             "DR1INIAC": [2.0, 3.0, None, 1.0, 100.0],
                             "DR1DRSTZ": [1, 1, 1, 1, 2]})
        result = audit.selected_code(data, 10)
        self.assertEqual(result["reliable_people"], 3)
        self.assertEqual(result["reporting_people"], 2)
        self.assertEqual(result["incomplete_people"], 1)
        self.assertEqual(result["complete_people_mean_mg"], 5.0)

    def test_absent_code_is_not_mistaken_for_observed_zero(self):
        data = pd.DataFrame({"YIL": [2005, 2017, 2017], "SEQN": [1, 2, 3],
                             "DR1IFDCD": [100, 200, 200], "DR1INIAC": [1.0, 10.0, 20.0],
                             "DR1DRSTZ": [1, 1, 1]})
        row = next(item for item in audit.summarize(data, reliable=False) if item["code"] == 200)
        self.assertEqual(row["delta_mg"], 15.0)
        self.assertEqual(row["n_2005"], 0)
        self.assertEqual(row["n_2017"], 2)


if __name__ == "__main__":
    unittest.main()
