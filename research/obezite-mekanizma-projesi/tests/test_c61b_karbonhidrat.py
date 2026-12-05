"""VA61B karbonhidrat analizi testleri (Ç-61b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: karb_yuzde dönüşümü doğru; koşum sonrası VA61B-karbonhidrat.csv
karb/şeker satırlarını (DXA+BMI) içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va61b_karbonhidrat_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA61B-karbonhidrat.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va61b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestKarbYuzde(unittest.TestCase):
    def test_donusum(self):
        mod = modulu_yukle()
        self.assertAlmostEqual(mod.karb_yuzde(200.0, 2000.0), 40.0)
        self.assertAlmostEqual(mod.karb_yuzde(100.0, 1000.0), 40.0)


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA61B-karbonhidrat.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        for t in ("karb_m1_dxa", "karb_m2_dxa", "seker_m2_dxa", "karb_m2_bmi"):
            self.assertIn(t, satirlar)
        satir = df.loc[df["term"] == "karb_m2_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)


if __name__ == "__main__":
    unittest.main()
