"""VA60B linoleat (18:2) analizi testleri (Ç-60b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: kosum sonrası VA60B-linoleat.csv linoleat satırlarını (DXA + BMI)
içerir; ölçek 10 g/gün birimindedir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va60b_linoleat_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA60B-linoleat.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va60b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA60B-linoleat.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        self.assertIn("linoleat_m1_dxa", satirlar)
        self.assertIn("linoleat_m1_bmi", satirlar)
        satir = df.loc[df["term"] == "linoleat_m1_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)


if __name__ == "__main__":
    unittest.main()
