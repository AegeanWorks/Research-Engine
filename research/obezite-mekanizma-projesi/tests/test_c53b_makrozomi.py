"""VA53B makrozomi serisi testleri (Ç-53b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: yas_grubu sınırları doğru; koşum sonrası VA53B-makrozomi.csv
standartlaştırılmış seri satırları (H/I/J) içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va53b_makrozomi_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA53B-makrozomi.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va53b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestYasGrubu(unittest.TestCase):
    def test_sinirlar(self):
        mod = modulu_yukle()
        self.assertEqual(mod.yas_grubu(20), "y20_29")
        self.assertEqual(mod.yas_grubu(39), "y30_39")
        self.assertEqual(mod.yas_grubu(47), "y40_49")
        self.assertEqual(mod.yas_grubu(60), "y60plus")


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA53B-makrozomi.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        for t in ("seri_std_H", "seri_std_I", "seri_std_J"):
            self.assertIn(t, satirlar)
        satir = df.loc[df["term"] == "seri_std_H"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)
        self.assertGreater(float(satir["n_grup"]), 100)


if __name__ == "__main__":
    unittest.main()
