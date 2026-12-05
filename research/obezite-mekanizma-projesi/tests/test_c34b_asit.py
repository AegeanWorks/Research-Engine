"""VA34B asit-bastirici analizi testleri (Ç-34b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: kosum sonrası VA34B-asit.csv asit satırları (DXA + BMI)
ve maruz n içerir; anahtar taraması metin-temelli, ülseratif kolit hariç.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va34b_asit_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA34B-asit.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va34b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestAnahtarTarama(unittest.TestCase):
    def test_eslesme(self):
        mod = modulu_yukle()
        self.assertTrue(mod.neden_eslesiyor("Gastro-esophageal reflux disease"))
        self.assertTrue(mod.neden_eslesiyor("Functional dyspepsia"))
        self.assertFalse(mod.neden_eslesiyor("Ulcerative colitis"))
        self.assertFalse(mod.neden_eslesiyor("Essential (primary) hypertension"))


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA34B-asit.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        self.assertIn("asitbastirici_m1_dxa", satirlar)
        self.assertIn("asitbastirici_m1_bmi", satirlar)
        satir = df.loc[df["term"] == "asitbastirici_m1_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)
        self.assertGreater(float(satir["n_maruz"]), 100)


if __name__ == "__main__":
    unittest.main()
