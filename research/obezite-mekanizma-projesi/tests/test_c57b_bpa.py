"""VA57B BPA/BPS/BPF analizi testleri (Ç-57b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: ondalik_skoru 0-9 monoton; koşum sonrası VA57B-bpa-karisim.csv
kadın/erkek joint_psi satırları içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va57b_bpa_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA57B-bpa-karisim.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va57b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestOndalikSkoru(unittest.TestCase):
    def test_aralik_ve_monotonluk(self):
        mod = modulu_yukle()
        s = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 100.0])
        skor = mod.ondalik_skoru(s)
        self.assertTrue(skor.between(0, 9).all())
        self.assertTrue(skor.is_monotonic_increasing)
        self.assertEqual(int(skor.max()), 9)


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_joint_satirlari(self):
        self.assertTrue(CIKTI.exists(), "VA57B-bpa-karisim.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        self.assertIn("joint_psi_kadin", satirlar)
        self.assertIn("joint_psi_erkek", satirlar)
        for t in ("joint_psi_kadin", "joint_psi_erkek"):
            n = float(df.loc[df["term"] == t].iloc[0]["n"])
            self.assertGreater(n, 300)


if __name__ == "__main__":
    unittest.main()
