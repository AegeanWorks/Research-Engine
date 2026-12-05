"""VA45B psikotropik analizi testleri (Ç-45b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: phq9_skoru 0-27 aralığında; koşum sonrası VA45B-psikotropik.csv
psikotropik satırları (Model1/Model2) ve maruz n içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va45b_psikotropik_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA45B-psikotropik.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va45b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestPhq9(unittest.TestCase):
    def test_aralik(self):
        mod = modulu_yukle()
        df = pd.DataFrame({f"DPQ{i * 10:03d}": [1] for i in range(1, 10)})
        skor = mod.phq9_skoru(df)
        self.assertTrue(skor.between(0, 27).all())
        self.assertEqual(float(skor.iloc[0]), 9.0)


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA45B-psikotropik.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        self.assertIn("psikotropik_m1_dxa", satirlar)
        self.assertIn("psikotropik_m2_dxa", satirlar)
        m1 = df.loc[df["term"] == "psikotropik_m1_dxa"].iloc[0]
        self.assertGreater(float(m1["n"]), 1000)
        self.assertGreater(float(m1["n_maruz"]), 100)


if __name__ == "__main__":
    unittest.main()
