"""VA64B ferritin analizi testleri (Ç-64b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: kosum sonrası VA64B-ferritin.csv cinsiyet-ayrı ferretin satırları
(DXA CRP'li/CRP'siz + BMI) içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va64b_ferritin_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA64B-ferritin.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va64b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestLogDonusumu(unittest.TestCase):
    def test_log(self):
        mod = modulu_yukle()
        self.assertAlmostEqual(mod.log_guvenli(100.0), 4.605170185988092)
        self.assertTrue(pd.isna(mod.log_guvenli(0.0)))


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA64B-ferritin.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        for t in ("fer_kadin_m1_dxa", "fer_erkek_m1_dxa", "fer_kadin_m0_dxa"):
            self.assertIn(t, satirlar)
        satir = df.loc[df["term"] == "fer_kadin_m1_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 300)


if __name__ == "__main__":
    unittest.main()
