"""VA52B sigara-birakma analizi testleri (Ç-52b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: birakma_suresi_yil birim dönüşümü doğru; koşum sonrası
VA52B-sigara-birakma.csv süre grupları satırlarını içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va52b_sigara_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA52B-sigara-birakma.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va52b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestBirakmaSuresi(unittest.TestCase):
    def test_birim_donusumu(self):
        mod = modulu_yukle()
        self.assertAlmostEqual(mod.birakma_suresi_yil(24, 3), 2.0)
        self.assertAlmostEqual(mod.birakma_suresi_yil(10, 4), 10.0)
        self.assertAlmostEqual(mod.birakma_suresi_yil(52, 2), 1.0)
        self.assertTrue(pd.isna(mod.birakma_suresi_yil(66666, 4)))


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA52B-sigara-birakma.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        self.assertIn("eski_10plusy_m2_dxa", satirlar)
        self.assertIn("suanki_m2_dxa", satirlar)
        satir = df.loc[df["term"] == "eski_10plusy_m2_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)
        self.assertGreater(float(satir["n_grup"]), 100)


if __name__ == "__main__":
    unittest.main()
