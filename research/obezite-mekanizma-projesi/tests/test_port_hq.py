"""Hipotez/soru port surucusu ayristirici testleri (DB yazimi yok)."""
import importlib.util
import pathlib
import unittest

KOK = pathlib.Path(__file__).resolve().parent.parent
MODUL = KOK / "08_ARACLAR" / "port_hypothesis_question.py"


def modulu_yukle():
    spec = importlib.util.spec_from_file_location("port_hq", MODUL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestHipotezParse(unittest.TestCase):
    def test_kalin_id_ve_elendi(self):
        mod = modulu_yukle()
        md = "| **H31** | Test aday | M-X | + | - | ? | + | - | + | - | Kuvvetle doğrulandı cümlesi. |\n" + "| ~~H08~~ | Elenen | M-Y | - | - | - | - | - | - | - | ELENDI mezarlik |"
        sonuc = mod.hipotezleri_parse(md)
        self.assertEqual([h["id"] for h in sonuc], ["H31", "H08"])
        self.assertTrue(sonuc[1]["elendi"])
        self.assertEqual(mod.guven_hesapla(sonuc[0]), 0.8)
        self.assertEqual(mod.guven_hesapla(sonuc[1]), 0.1)


class TestSoruParse(unittest.TestCase):
    def test_bolum_baglamı_ve_b_harfı(self):
        mod = modulu_yukle()
        md = "## 0. CERCEVE\n| S00.5 | Harcama sorusu? | neden | veri | durum |\n" + "## 2. KAPANMIS\n| S19.1b | Organ sorusu? | Veri acigi | gerekce | 2026-01-01 |"
        sonuc = mod.sorulari_parse(md)
        harita = {s["id"]: s for s in sonuc}
        self.assertFalse(harita["S00.5"]["kapandi"])
        self.assertTrue(harita["S19.1b"]["kapandi"])


if __name__ == "__main__":
    unittest.main()
