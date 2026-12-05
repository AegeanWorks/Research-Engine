"""VA63B protein kaldirac analizi testleri (Ç-63b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: protein_yuzde dönüşümü doğru; koşum sonrası VA63B-protein.csv
enerji (birincil mekanizma) + DXA satırlarını içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va63b_protein_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA63B-protein.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va63b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestProteinYuzde(unittest.TestCase):
    def test_donusum(self):
        mod = modulu_yukle()
        self.assertAlmostEqual(mod.protein_yuzde(75.0, 2000.0), 15.0)
        self.assertAlmostEqual(mod.protein_yuzde(50.0, 2000.0), 10.0)


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA63B-protein.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        for t in ("protE_enerji_m1", "protE_dxa_m1", "protG_enerji_m1"):
            self.assertIn(t, satirlar)
        satir = df.loc[df["term"] == "protE_enerji_m1"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)


if __name__ == "__main__":
    unittest.main()
