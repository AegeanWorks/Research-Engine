"""VA68B plato (1-yil kilo degisimi) testleri (Ç-68b Component A execution).

Önce BAŞARISIZ yazıldı (2026-12-05): script ve cikti CSV'si yokken.
Beklenen: delta_kg dönüşümü (lb->kg) doğru; koşum sonrası VA68B-plato.csv
diyetçi/tüm satırlarını (DXA+BMI) içerir.
"""
import importlib.util
import pathlib
import sys
import unittest

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
BETIK = KOK / "07_ANALIZ" / "betik" / "va68b_plato_nhanes.py"
CIKTI = KOK / "07_ANALIZ" / "cikti" / "VA68B-plato.csv"


def modulu_yukle():
    sys.path.insert(0, str(BETIK.parent))
    spec = importlib.util.spec_from_file_location("va68b", BETIK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestDeltaKg(unittest.TestCase):
    def test_donusum(self):
        mod = modulu_yukle()
        self.assertAlmostEqual(mod.delta_kg(180.0, 200.0), -9.072)
        self.assertAlmostEqual(mod.delta_kg(200.0, 200.0), 0.0)


class TestCikti(unittest.TestCase):
    def test_csv_var_ve_satirlar(self):
        self.assertTrue(CIKTI.exists(), "VA68B-plato.csv henüz üretilmedi")
        df = pd.read_csv(CIKTI)
        satirlar = set(df["term"])
        for t in ("delta_diyetci_m1_dxa", "delta_tumu_m1_dxa", "delta_diyetci_m1_bmi"):
            self.assertIn(t, satirlar)
        satir = df.loc[df["term"] == "delta_diyetci_m1_dxa"].iloc[0]
        self.assertGreater(float(satir["n"]), 500)


if __name__ == "__main__":
    unittest.main()
