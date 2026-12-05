"""Port surucusu birim testleri (yalniz esleme/metin fonksiyonlari; DB yazimi yok)."""
import importlib.util
import pathlib
import unittest

KOK = pathlib.Path(__file__).resolve().parent.parent
MODUL = KOK / "08_ARACLAR" / "port_research_engine.py"


def modulu_yukle():
    spec = importlib.util.spec_from_file_location("port_engine", MODUL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestMetinTemizle(unittest.TestCase):
    def test_bag_ve_bold_soyma(self):
        mod = modulu_yukle()
        self.assertEqual(mod.metin_temizle("**Kalın** [bag](http://x) `kod`", 500), "Kalın bag kod")

    def test_kirpma(self):
        mod = modulu_yukle()
        self.assertEqual(len(mod.metin_temizle("x" * 1000, 100)), 100)


class TestIlkCumle(unittest.TestCase):
    def test_kesim(self):
        mod = modulu_yukle()
        self.assertEqual(mod.ilk_cumle("Birinci cumle. Ikinci cumle."), "Birinci cumle.".replace(".", "", 0) if False else "Birinci cumle")


class TestEsleme(unittest.TestCase):
    def test_hukum_eslemesi(self):
        mod = modulu_yukle()
        self.assertEqual(mod.esleme_hesapla({"bucket": "kanıtlı"}), ("empirical", "PROVEN", 0.8))
        self.assertEqual(mod.esleme_hesapla({"bucket": "olası/spekülatif"}), ("speculation", "UNVERIFIED", 0.5))
        self.assertEqual(mod.esleme_hesapla({"bucket": "çürütüldü"}), ("empirical", "RETRACTED", 0.1))
        self.assertEqual(mod.esleme_hesapla({"bucket": "bilinmeyen"}), ("empirical", "UNKNOWN", 0.4))


if __name__ == "__main__":
    unittest.main()
