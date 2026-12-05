"""Checks for the VA34 one-day dietary classification."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "07_ANALIZ" / "betik"))
import va34_diet_soda_reductive_stress as va34  # noqa: E402


class DietRecallClassificationTest(unittest.TestCase):
    def test_seven_cycle_selection_rejects_gaps_and_excludes_pandemic_period(self):
        cycles = [f"{year}-{year + 1}" for year in range(2005, 2019, 2)]
        rows = pd.DataFrame({"DONGU": cycles + ["2017-Mar2020"], "SEQN": range(8)})
        selected = va34.yedi_donem_sec(rows)
        self.assertEqual(selected.DONGU.tolist(), cycles)
        with self.assertRaisesRegex(ValueError, "missing analysis cycles.*2017-2018"):
            va34.yedi_donem_sec(rows.loc[rows.DONGU.ne("2017-2018")])

    def test_sample_excludes_unknown_sex_and_missing_design_without_assuming_pregnancy(self):
        rows = pd.DataFrame({
            "SEQN": [1, 2, 3, 4, 5, 6], "YAS": [30] * 6,
            "GEBE": [None, 2, 2, 2, 2, 1], "CINSIYET": [2, 1, None, 2, 2, 2],
            "TABAKA": [1, 1, 1, None, 1, 1], "PSU": [1, 2, 1, 1, None, 1],
            "LBXSUA": [5.0] * 6, "LBXSGTSI": [20.0] * 6, "BMI": [25.0] * 6,
            "KOD924_DUSUK_SEKER": [1, 0, 1, 1, 1, 1],
        })
        sample = va34.orneklem_hazirla(rows)
        self.assertEqual(sample.SEQN.tolist(), [1, 2])
        self.assertEqual(sample.KADIN.tolist(), [1.0, 0.0])
        self.assertTrue(sample.KUME.notna().all())

    def test_biochemistry_retries_non_utf8_labels_with_latin1(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for cycle in "DEFGHIJ":
                (root / f"BIOPRO_{cycle}.xpt").touch()

            def read_cycle(path, **kwargs):
                cycle = Path(path).stem[-1]
                if cycle == "E" and not kwargs:
                    raise UnicodeDecodeError("utf-8", b"\xb5", 0, 1, "invalid label")
                if kwargs:
                    self.assertEqual(kwargs, {"encoding": "latin1"})
                return pd.DataFrame({"SEQN": [ord(cycle)], "LBXSUA": [5.0],
                                     "LBXSGTSI": [20.0]}), None

            with patch.object(va34, "HAM", root), \
                    patch.object(va34.pyreadstat, "read_xport", side_effect=read_cycle) as reader:
                result = va34.biyokimya_yukle()
            self.assertEqual(len(result), 7)
            self.assertEqual(reader.call_count, 8)

    def test_biochemistry_requires_all_cycles_and_unique_people(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for cycle in "DEFGHI":
                (root / f"BIOPRO_{cycle}.xpt").touch()
            with patch.object(va34, "HAM", root):
                with self.assertRaisesRegex(ValueError, "missing biochemistry"):
                    va34.biyokimya_yukle()
                (root / "BIOPRO_J.xpt").touch()

                def duplicate_cycle(path):
                    return pd.DataFrame({"SEQN": [1], "LBXSUA": [5.0], "LBXSGT": [20.0]}), None

                with patch.object(va34.pyreadstat, "read_xport", side_effect=duplicate_cycle):
                    with self.assertRaisesRegex(ValueError, "duplicate participant"):
                        va34.biyokimya_yukle()

    def test_biochemistry_supports_ggt_alias_and_rejects_missing_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for cycle in "DEFGHIJ":
                (root / f"BIOPRO_{cycle}.xpt").touch()

            def read_cycle(path):
                return pd.DataFrame({"SEQN": [ord(Path(path).stem[-1])],
                                     "LBXSUA": [5.0], "LBXSGT": [20.0]}), None

            with patch.object(va34, "HAM", root), \
                    patch.object(va34.pyreadstat, "read_xport", side_effect=read_cycle):
                result = va34.biyokimya_yukle()
            self.assertEqual(len(result), 7)
            self.assertTrue(result["LBXSGTSI"].eq(20.0).all())
            with patch.object(va34, "HAM", root), \
                    patch.object(va34.pyreadstat, "read_xport", return_value=(pd.DataFrame({"SEQN": [1]}), None)):
                with self.assertRaisesRegex(ValueError, "biochemistry fields"):
                    va34.biyokimya_yukle()
            with patch.object(va34, "HAM", root), \
                    patch.object(va34.pyreadstat, "read_xport", side_effect=ValueError("bad file")):
                with self.assertRaisesRegex(ValueError, "cannot read biochemistry"):
                    va34.biyokimya_yukle()

    def test_loader_preserves_person_classification_and_day_one_weight(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for cycle in "DEFGHIJ":
                (root / f"DR1IFF_{cycle}.xpt").touch()

            def read_cycle(path):
                person = ord(Path(path).stem[-1])
                return pd.DataFrame({
                    "SEQN": [person], "DR1DRSTZ": [1], "WTDRD1": [70.0],
                    "DR1IFDCD": [92410320], "DR1ISUGR": [0.0],
                }), None

            with patch.object(va34, "HAM", root), \
                    patch.object(va34.pyreadstat, "read_xport", side_effect=read_cycle):
                result = va34.gunluk_kod924()
            self.assertEqual(len(result), 7)
            self.assertTrue(result["KOD924_DUSUK_SEKER"].eq(1.0).all())
            self.assertTrue(result["W_DIET"].eq(10.0).all())

    def test_person_weight_requires_consistent_positive_day_one_values(self):
        data = pd.DataFrame({
            "SEQN": [1, 1, 2, 3, 4, 4, 5],
            "DR1DRSTZ": [1, 1, 1, 1, 1, 1, 2],
            "WTDRD1": [70.0, 70.0, 0.0, None, 30.0, 31.0, 70.0],
        })
        weights = va34.gunluk_diyet_agirliklari(data)
        self.assertEqual(weights.loc[1], 10.0)
        self.assertTrue(pd.isna(weights.loc[2]))
        self.assertTrue(pd.isna(weights.loc[3]))
        self.assertTrue(pd.isna(weights.loc[4]))
        self.assertNotIn(5, weights.index)

    def test_unobserved_or_uncertain_recall_is_not_a_negative(self):
        data = pd.DataFrame({
            "SEQN": [1, 2, 3, 4, 5, 6, 6],
            "DR1DRSTZ": [1, 1, 1, 2, 1, 1, 1],
            "DR1IFDCD": [92410000, 11110000, 92410000, 11110000, None, 92410000, 92410000],
            "DR1ISUGR": [0.2, 2.0, None, 2.0, 0.0, 0.2, None],
        })
        result = va34.siniflandir_kod924(data)
        self.assertEqual(result.loc[1], 1.0)
        self.assertEqual(result.loc[2], 0.0)
        self.assertTrue(pd.isna(result.loc[3]))
        self.assertNotIn(4, result.index)
        self.assertTrue(pd.isna(result.loc[5]))
        self.assertEqual(result.loc[6], 1.0)
        self.assertNotIn(7, result.index)

    def test_missing_dietary_files_do_not_create_a_control_group(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for cycle in "DEFGHI":
                (root / f"DR1IFF_{cycle}.xpt").touch()
            with patch.object(va34, "HAM", root):
                with self.assertRaisesRegex(ValueError, "missing day-one"):
                    va34.gunluk_kod924()

    def test_unreadable_cycle_does_not_silently_reduce_coverage(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for cycle in "DEFGHIJ":
                (root / f"DR1IFF_{cycle}.xpt").touch()
            with patch.object(va34, "HAM", root), \
                    patch.object(va34.pyreadstat, "read_xport", side_effect=ValueError("bad file")):
                with self.assertRaisesRegex(ValueError, "cannot read day-one"):
                    va34.gunluk_kod924()


if __name__ == "__main__":
    unittest.main()
