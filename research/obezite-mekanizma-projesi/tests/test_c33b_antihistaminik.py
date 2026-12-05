"""VA33B antihistaminik analizi testleri (Ç-33b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: kosum sonrası VA33B-antihistaminik.csv satırları (DXA + BMI)
içerir; anahtar taraması ifade-temelli, dermatit döküntü hariç.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va33b_antihistaminik_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA33B-antihistaminik.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va33b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestAnahtarTarama(unittest.TestCase):
    def test_eslesme(self):
        mod = modulu_yukle()
        self.assertTrue(mod.neden_eslesiyor("Allergic rhinitis, unspecified"))
        self.assertTrue(mod.neden_eslesiyor("Allergy, unspecified"))
        self.assertFalse(mod.neden_eslesiyor("Allergic contact dermatitis"))
        self.assertFalse(mod.neden_eslesiyor("Essential (primary) hypertension"))


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA33B-antihistaminik.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        self.assertIn("antihistaminik_m1_dxa", satirlar)
        self.assertIn("antihistaminik_m1_bmi", satirlar)
        satir = df.loc[df["term"] == "antihistaminik_m1_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 1000)
        self.assertGreater(float(satir["n_maruz"]), 50)


if __name__ == "__main__":
    unittest.main()
