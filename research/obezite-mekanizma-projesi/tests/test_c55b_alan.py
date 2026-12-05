"""VA55B alan (domain) aktivite testleri (Ç-55b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: met_dakika GPAQ skorlaması doğru; koşum sonrası VA55B-alan.csv
alan satırlarını (is/ulasim/rekreasyon/sedanter) DXA için içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va55b_alan_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA55B-alan.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va55b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestMetDakika(unittest.TestCase):
    def test_skorlama(self):
        mod = modulu_yukle()
        self.assertEqual(mod.met_dakika(3, 30, 8), 720.0)
        self.assertEqual(mod.met_dakika(5, 20, 4), 400.0)


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA55B-alan.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        for t in ("alan_is_m1_dxa", "alan_ulasim_m1_dxa", "alan_rekreasyon_m1_dxa", "sedanter_m2_dxa"):
            self.assertIn(t, satirlar)
        satir = df.loc[df["term"] == "alan_is_m1_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)


if __name__ == "__main__":
    unittest.main()
