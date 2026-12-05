"""Regression tests for the single-cycle matched-sample audit."""

import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "07_ANALIZ" / "betik"))
import va34_924j_biochem as audit  # noqa: E402


class MatchedSampleTest(unittest.TestCase):
    def test_selection_and_overlaps_preserve_unknown_pregnancy_status(self):
        food = pd.DataFrame({
            "SEQN": [1, 1, 2, 3, 4, 5, 6, 7],
            "DR1DRSTZ": [1, 1, 1, 1, 1, 1, 1, 2],
            "DR1IFDCD": [92410210, 92410320, 92410310, 92410210,
                          92410210, 11110000, 11110000, 92410210],
            "DR1ISUGR": [0, 0, 0.5, 0, 0, 3, 3, 0],
            "WTDRD1": [70, 70, 70, 70, 70, 70, 0, 70],
        })
        demo = pd.DataFrame({
            "SEQN": range(1, 8), "RIDAGEYR": [30] * 7,
            "RIDEXPRG": [2, 2, 1, 2, None, 2, 2],
            "RIAGENDR": [1] * 7, "SDMVSTRA": [1] * 7, "SDMVPSU": [1] * 7,
        })
        bmx = pd.DataFrame({"SEQN": range(1, 8), "BMXBMI": [25] * 7})
        bio = pd.DataFrame({"SEQN": range(1, 8), "LBXSUA": [5, 5, 5, None, 5, 5, 5],
                            "LBXSGTSI": [20] * 7})
        result = audit.summarize(food, demo, bmx, bio)
        self.assertEqual(result["eligible_people"], 3)
        self.assertEqual(result["proxy_people"], 2)
        self.assertEqual(result["pregnancy_status_not_1_or_2"], 1)
        self.assertEqual(result["water_people"], 1)
        self.assertEqual(result["diet_cola_people"], 1)
        self.assertEqual(result["regular_cola_people"], 1)
        self.assertEqual(result["water_and_diet_cola_people"], 1)
        self.assertEqual(result["multiple_code_people"], 1)
        self.assertEqual(result["code_people"], [
            {"code": 92410210, "people": 1},
            {"code": 92410310, "people": 1},
            {"code": 92410320, "people": 1},
        ])

    def test_duplicate_demographic_ids_are_rejected(self):
        food = pd.DataFrame({"SEQN": [1], "DR1DRSTZ": [1], "DR1IFDCD": [1],
                             "DR1ISUGR": [0], "WTDRD1": [7]})
        demo = pd.DataFrame({"SEQN": [1, 1]})
        bmx = pd.DataFrame({"SEQN": [1]})
        bio = pd.DataFrame({"SEQN": [1]})
        with self.assertRaises(pd.errors.MergeError):
            audit.summarize(food, demo, bmx, bio)


if __name__ == "__main__":
    unittest.main()
