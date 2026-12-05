"""Contract checks for the seven-cycle aggregate audit."""
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "07_ANALIZ" / "betik"))
import va34_seven_cycle_audit as audit  # noqa: E402


class SevenCycleAuditTest(unittest.TestCase):
    def test_egfr_excludes_nonpositive_and_missing_creatinine(self):
        sample = pd.DataFrame({"KREATININ": [0.7, 0.0, -1.0, None], "YAS": [30] * 4,
                               "KADIN": [1.0] * 4})
        result = audit.egfr_sample(sample)
        self.assertEqual(len(result), 1)
        self.assertAlmostEqual(result.iloc[0].EGFR, 142 * 0.9938 ** 30 * 1.012)

    def test_missing_input_fails_before_any_analysis(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "missing.*DEMO_D"):
                audit.input_paths(Path(directory))

    def test_cycle_counts_do_not_double_count_or_expose_ids(self):
        sample = pd.DataFrame({"DONGU": ["2005-2006", "2005-2006", "2007-2008"],
                               "SEQN": [17, 18, 19], "KOD924_DUSUK_SEKER": [1, 0, 1]})
        counts = audit.cycle_counts(sample)
        self.assertEqual(counts["2005-2006"], {"eligible": 2, "positive": 1})
        self.assertEqual(counts["2007-2008"], {"eligible": 1, "positive": 1})


if __name__ == "__main__":
    unittest.main()
