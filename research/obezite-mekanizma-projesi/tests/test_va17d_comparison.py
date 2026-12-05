"""Check that VA17D compares observed consumer groups, never invented zeros."""
import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "07_ANALIZ" / "betik"))
import va17d_niasin_kaynak_ayristirma as va17d  # noqa: E402


class ComparisonTest(unittest.TestCase):
    def test_only_codes_reported_in_both_periods_are_compared(self):
        data = pd.DataFrame({"YIL": [2005, 2017, 2017], "SEQN": [1, 2, 3],
                             "DR1IFDCD": [100, 100, 200], "DR1INIAC": [4.0, 7.0, 100.0]})
        result = va17d.ortak_kod_karsilastir(data)
        self.assertEqual(result.index.tolist(), [100])
        self.assertEqual(result.loc[100, "fark_mg"], 3.0)
        self.assertEqual(result.loc[100, "n_2005"], 1)
        self.assertEqual(result.loc[100, "n_2017"], 1)

    def test_missing_period_is_an_error(self):
        data = pd.DataFrame({"YIL": [2017], "SEQN": [1], "DR1IFDCD": [100], "DR1INIAC": [4.0]})
        with self.assertRaisesRegex(ValueError, "missing comparison period"):
            va17d.ortak_kod_karsilastir(data)


if __name__ == "__main__":
    unittest.main()
