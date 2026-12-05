"""Obezite defterini research-engine'a TASIMA surucusu (yalniz CLI mekaniklari).

Engin icini HICBIR bicimde duzenlemez: tum yazmalar research-engine
CLI komutlariyla (research add / source add / claim add / claim verdict)
yapilir; DB'ye dogrudan SQL yazilmaz, sayaclar/kimlikler enginin kendi
uretimidir. Hedef --db ile acikca verilir; varsayilan gercek DB'ye
dokunmak YOKTUR (once kopyada dogrulama).

Esleme (defter -> engine):
  research : slug obezite-mekanizma-projesi (yoksa eklenir, varsa bulunur)
  source   : tek kaynak 'Obezite Mekanizma Projesi iddia defteri'
  claim.text     : defter iddia hucresi (markdown temizlenmis, azami 6000 kr)
  claim.quote    : ayni metnin ilk cumlesi (azami 500 kr) - denetlenebilirlik
  claim.locator  : 'iddia-defteri.md:<satir> (iddia N)'
  claim.basis    : defter kaynak hucresi (azami 500 kr)
  kind     : olasi/spekulatif -> speculation, digerleri empirical
  hukum->durum/guven: kanitli PROVEN/0.8, olasi UNVERIFIED/0.5 (verdict atlanir),
    celiskili UNKNOWN/0.3, curutuldu RETRACTED/0.1, diger UNKNOWN/0.4,
    backfill-bekliyor UNVERIFIED/0.2 (verdict atlanir)
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PROJE = Path(__file__).resolve().parent.parent
_ENGINE_ADAYLAR = [
    PROJE.parent / "research-engine" / "rust" / "target" / "x86_64-pc-windows-gnu" / "release" / "research-engine.exe",
    PROJE.parent / "research-engine" / "rust" / "target" / "release" / "research-engine.exe",
    PROJE.parent / "research-engine" / "research-engine.cmd",
]
ENGINE_CMD = next((p for p in _ENGINE_ADAYLAR if p.exists()), _ENGINE_ADAYLAR[-1])
SLUG = "obezite-mekanizma-projesi"
KAYNAK_BASLIK = "Obezite Mekanizma Projesi iddia defteri"

DURUM_ESLEME = {
    "kanıtlı": ("PROVEN", 0.8),
    "olası/spekülatif": ("UNVERIFIED", 0.5),
    "çelişkili": ("UNKNOWN", 0.3),
    "çürütüldü": ("RETRACTED", 0.1),
    "diğer": ("UNKNOWN", 0.4),
    "backfill-bekliyor": ("UNVERIFIED", 0.2),
}


def metin_temizle(metin: str, azami: int) -> str:
    """Markdown baglari/boldlarini soyar, bosluklari tekler, azami uzunluga kirpar."""
    s = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", str(metin))
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s[:azami]


def ilk_cumle(metin: str, azami: int = 500) -> str:
    """Metnin ilk cumlesi (nokta sonrasi kesim); bos donerse metnin basi."""
    parca = metin.split(". ", 1)[0].strip()
    return (parca or metin.strip())[:azami]


def esleme_hesapla(satir: dict) -> tuple[str, str, float]:
    """(kind, hedef_durum, guven) - defter hukum kucugune gore."""
    buck = satir.get("bucket", "diğer")
    durum, guven = DURUM_ESLEME.get(buck, ("UNKNOWN", 0.4))
    kind = "speculation" if buck == "olası/spekülatif" else "empirical"
    return kind, durum, guven


class Engine:
    def __init__(self, db: str):
        self.db = db

    def kos(self, *args: str) -> str:
        sonuc = subprocess.run(
            [str(ENGINE_CMD), "--db", self.db, *args],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
        )
        if sonuc.returncode != 0:
            raise RuntimeError(f"engine hata: {args[:3]} ... -> {(sonuc.stderr or sonuc.stdout).strip()[:300]}")
        return sonuc.stdout.strip()

    def research_bul_veya_ekle(self) -> str:
        cikti = self.kos("research", "list", "--json")
        try:
            kayitlar = json.loads(cikti)
        except json.JSONDecodeError:
            kayitlar = []
        satirlar = kayitlar if isinstance(kayitlar, list) else kayitlar.get("research", [])
        for k in satirlar:
            if isinstance(k, dict) and k.get("slug") == SLUG:
                return str(k["id"])
        cikti = self.kos(
            "research", "add", "--slug", SLUG,
            "--scope", "Obezite Mekanizma Projesi defteri (3049 iddia) research-engine'a tasindi; kaynak: obezite-mekanizma-projesi HEAD.",
            "Obezite Mekanizma Projesi",
        )
        return cikti.split()[0]

    def source_bul_veya_ekle(self, research_id: str) -> str:
        cikti = self.kos("source", "list", "--json")
        try:
            kayitlar = json.loads(cikti)
        except json.JSONDecodeError:
            kayitlar = []
        satirlar = kayitlar if isinstance(kayitlar, list) else []
        for k in satirlar:
            if isinstance(k, dict) and k.get("title") == KAYNAK_BASLIK:
                return str(k["id"])
        cikti = self.kos(
            "source", "add", "--title", KAYNAK_BASLIK,
            "--authors", "Obezite Mekanizma Projesi", "--year", "2026", research_id,
        )
        return cikti.split()[0]


def main() -> None:
    ap = argparse.ArgumentParser(description="Defteri research-engine CLI ile tasir")
    ap.add_argument("--db", required=True, help="Hedef research.db yolu (once kopya)")
    ap.add_argument("--state", default=None, help="Ilerleme JSON yolu (varsayilan: db yolu + .port-state.json)")
    ap.add_argument("--limit", type=int, default=0, help="Bu kosuda azami yeni claim (0 = hepsi)")
    ap.add_argument("--verdicts", action="store_true", help="Durumlari claim verdict ile de uygula")
    args = ap.parse_args()

    sys.path.insert(0, str(PROJE / "08_ARACLAR"))
    import sentez_uret as s

    satirlar = s.parse_claims(s.LEDGER.read_text(encoding="utf-8"))
    motor = Engine(args.db)
    rid = motor.research_bul_veya_ekle()
    sid = motor.source_bul_veya_ekle(rid)
    print(f"research={rid} source={sid} defter_satiri={len(satirlar)}")

    durum_yolu = Path(args.state) if args.state else Path(args.db + ".port-state.json")
    durum = json.loads(durum_yolu.read_text(encoding="utf-8")) if durum_yolu.exists() else {"claims": {}, "verdicts": {}}
    eklenen = 0
    for satir in satirlar:
        did = str(satir["id"])
        if did in durum["claims"]:
            continue
        if args.limit and eklenen >= args.limit:
            break
        metin = metin_temizle(satir["claim"], 6000)
        kind, hedef_durum, guven = esleme_hesapla(satir)
        konum = f"iddia-defteri.md:{satir['line']} (iddia {did})"
        if kind == "empirical":
            komut = [
                "claim", "add", "--text", metin, "--kind", kind,
                "--source", sid, "--quote", ilk_cumle(metin),
                "--locator", konum,
                "--confidence", str(guven),
                "--basis", metin_temizle(satir.get("source", ""), 500),
                rid,
            ]
        else:
            komut = [
                "claim", "add", "--text", metin, "--kind", kind,
                "--confidence", str(guven),
                "--basis", metin_temizle(konum + " | " + satir.get("source", ""), 500),
                rid,
            ]
        cikti = motor.kos(*komut)
        eid = cikti.split()[0]
        durum["claims"][did] = eid
        eklenen += 1
        if eklenen % 50 == 0:
            durum_yolu.write_text(json.dumps(durum, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"... {eklenen} eklendi (son iddia {did})")
    durum_yolu.write_text(json.dumps(durum, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"claims tamam: bu kosuda {eklenen}, toplam eslenen {len(durum['claims'])}/{len(satirlar)}")

    if args.verdicts:
        yapilan = 0
        harita = {str(s2["id"]): s2 for s2 in satirlar}
        for did, eid in durum["claims"].items():
            if did in durum["verdicts"]:
                continue
            _, hedef_durum, _g = esleme_hesapla(harita[did])
            if hedef_durum == "UNVERIFIED":
                durum["verdicts"][did] = "atlandi-unverified"
                continue
            motor.kos(
                "claim", "verdict", "--status", hedef_durum,
                "--evidence", f"defter hukum: {harita[did].get('bucket','?')}", eid,
            )
            durum["verdicts"][did] = hedef_durum
            yapilan += 1
            if yapilan % 250 == 0:
                durum_yolu.write_text(json.dumps(durum, ensure_ascii=False, indent=1), encoding="utf-8")
                print(f"... verdict {yapilan}")
        durum_yolu.write_text(json.dumps(durum, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"verdicts tamam: bu kosuda {yapilan}, toplam {len(durum['verdicts'])}")


if __name__ == "__main__":
    main()