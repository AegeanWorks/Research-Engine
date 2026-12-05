"""VA44B PFAS karisim analizi testleri (Ç-44b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: ondalik_skoru 0-9 aralığında monoton skor üretir; koşum
sonrası VA44B-pfas-karisim.csv joint_psi satırı ve bileşik katsayıları içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va44b_pfas_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA44B-pfas-karisim.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va44b", BETIK)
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
    def test_csv_var_ve_joint_satiri(self):
        self.assertTrue(CIKTI.exists(), "VA44B-pfas-karisim.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        self.assertIn("joint_psi", set(df["term"]))
        joint = df.loc[df["term"] == "joint_psi"].iloc[0]
        self.assertGreater(float(joint["n"]), 500)
        bileşikler = set(df["term"]) - {"joint_psi"}
        self.assertGreaterEqual(len(bileşikler), 5)


if __name__ == "__main__":
    unittest.main()
