"""Hipotez + soru katmanlarini research-engine'a TASIMA (yalniz CLI mekaniklari).

Kaynaklar:
  - 03_HIPOTEZLER/aday-mekanizma-envanteri.md §A tablosu (H01-H36, Z1-Z7 skorlari)
  - 01_SORULAR/soru-haritasi.md (§0 cerceve + §2 kapanmis + S19 satirlari)

Engin icine dokunulmaz: tum yazmalar hypothesis add / hypothesis outcome /
question add / question close komutlariyladir; DB'ye SQL yazilmaz.
Hedef --db ile acikca verilir (once kopya). Artimli state resume destekler.

Esleme:
  hypothesis.statement = '<Hid>: <ad> [<model>]'
  hypothesis.criterion = 'Z1=.. Z7=..; Sinif: <ilk cumle> (envanter <Hid>)'
  hypothesis.confidence: 'Kuvvetle dogrulandi' -> 0.8; 'ELENDI' -> 0.1;
    'surucu degil'/'Belirtec' -> 0.3; diger -> 0.5
  ELENDI hipotezler outcome REFUTED ile kapatilir.
  question.text = '<Sid>: <soru>' (+ kapanmissa ' [KAPANDI] <cevap ozeti>')
  Kapanmis sorular question close ile kapatilir.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PROJE = Path(__file__).resolve().parent.parent
ENGINE_CMD = PROJE.parent / "research-engine" / "research-engine.cmd"
SLUG = "obezite-mekanizma-projesi"


def metin_temizle(metin: str, azami: int) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", str(metin))
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s[:azami]


def ilk_cumle(metin: str, azami: int = 400) -> str:
    parca = metin.split(". ", 1)[0].strip()
    return (parca or metin.strip())[:azami]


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


def hucreler(satir: str) -> list[str]:
    return [c.strip() for c in satir.strip().strip("|").split("|")]


def hipotezleri_parse(md: str) -> list[dict]:
    """§A tablosundan H satirlarini ayiklar (ID, ad, model, Z1-Z7, sinif)."""
    sonuc = []
    for satir in md.splitlines():
        if not satir.startswith("|"):
            continue
        hucre = hucreler(satir)
        if len(hucre) < 11:
            continue
        hid = hucre[0].replace("~", "").replace("*", "").strip()
        if not re.fullmatch(r"H\d{2}[A-Z]?", hid):
            continue
        sinif = " | ".join(hucre[10:])
        sonuc.append({
            "id": hid,
            "ad": metin_temizle(hucre[1], 300),
            "model": metin_temizle(hucre[2], 60),
            "z": [metin_temizle(hucre[3 + i], 10) for i in range(7)],
            "sinif": sinif,
            "elendi": "~~" in hucre[0] or "ELENDİ" in sinif or "ELENDI" in sinif,
        })
    return sonuc


def guven_hesapla(h: dict) -> float:
    sinif = h["sinif"]
    if h["elendi"]:
        return 0.1
    if sinif.startswith("Kuvvetle doğrulandı"):
        return 0.8
    if "sürücü değil" in sinif or sinif.startswith("Belirteç"):
        return 0.3
    return 0.5


def h37_karti_ekle(sonuc: list[dict]) -> list[dict]:
    """Envanter tablosunda olmayan H37 modul hipotezi kart dosyasindan eklenir."""
    if any(h["id"] == "H37" for h in sonuc):
        return sonuc
    kartlar = PROJE / "03_HIPOTEZLER" / "kartlar"
    adaylar = sorted(kartlar.glob("H37*.md")) if kartlar.exists() else []
    if not adaylar:
        return sonuc
    metin = adaylar[0].read_text(encoding="utf-8")
    ilk = next((l for l in metin.splitlines() if l.strip()), "")
    sonuc.append({
        "id": "H37",
        "ad": metin_temizle(ilk.lstrip("# ").strip(), 300) or "Histaminerjik modul",
        "model": "M-HIST",
        "z": ["?"] * 7,
        "sinif": ilk_cumle(metin_temizle(metin, 2000), 400),
        "elendi": False,
    })
    return sonuc


def sorulari_parse(md: str) -> list[dict]:
    """Soru haritasindaki tum S satirlarini bolum baglamiyla ayiklar.

    §2 (KAPANMIŞ SORULAR) bolumundekiler kapandi=True; digerleri acik.
    Ayni ID iki tabloda geciyorsa §2 satiri tercih edilir (kapali hali).
    """
    bolum = ""
    bulunan: dict[str, dict] = {}
    for satir in md.splitlines():
        if satir.startswith("## "):
            bolum = satir
            continue
        if not satir.startswith("|"):
            continue
        hucre = hucreler(satir)
        if len(hucre) < 3:
            continue
        sid = hucre[0].replace("**", "").strip()
        if not re.fullmatch(r"S\d{2}(?:\.\d+[a-z]?)?(?:-B)?(?:\s*\(ABD\))?", sid):
            continue
        kapandi = bolum.startswith("## 2.")
        kayit = {
            "id": sid,
            "soru": metin_temizle(hucre[1], 600),
            "kapandi": kapandi,
            "cevap": metin_temizle(hucre[2], 400) if kapandi and len(hucre) > 2 else "",
        }
        eski = bulunan.get(sid)
        if eski is None or (kapandi and not eski["kapandi"]):
            bulunan[sid] = kayit
    return list(bulunan.values())


def main() -> None:
    ap = argparse.ArgumentParser(description="Hipotez+soru katmanlarini research-engine CLI ile tasir")
    ap.add_argument("--db", required=True)
    ap.add_argument("--state", default=None)
    ap.add_argument("--research", default=None, help="Research id (varsayilan: slug'dan bulunur)")
    args = ap.parse_args()

    hip_md = (PROJE / "03_HIPOTEZLER" / "aday-mekanizma-envanteri.md").read_text(encoding="utf-8")
    soru_md = (PROJE / "01_SORULAR" / "soru-haritasi.md").read_text(encoding="utf-8")
    hipotezler = h37_karti_ekle(hipotezleri_parse(hip_md))
    sorular = sorulari_parse(soru_md)
    print(f"parse: {len(hipotezler)} hipotez, {len(sorular)} soru")

    motor = Engine(args.db)
    rid = args.research
    if not rid:
        cikti = motor.kos("research", "list", "--json")
        kayitlar = json.loads(cikti)
        satirlar = kayitlar if isinstance(kayitlar, list) else kayitlar.get("research", [])
        for k in satirlar:
            if isinstance(k, dict) and k.get("slug") == SLUG:
                rid = str(k["id"])
                break
    if not rid:
        raise SystemExit("research bulunamadi; once claim portu kosulmali (r_000002 olusmali)")

    durum_yolu = Path(args.state) if args.state else Path(args.db + ".hq-state.json")
    durum = json.loads(durum_yolu.read_text(encoding="utf-8")) if durum_yolu.exists() else {"questions": {}, "hypotheses": {}}

    def kaydet() -> None:
        durum_yolu.write_text(json.dumps(durum, ensure_ascii=False, indent=1), encoding="utf-8")

    nq = 0
    for s in sorular:
        if s["id"] in durum["questions"]:
            continue
        metin = f"{s['id']}: {s['soru']}"
        if s["kapandi"] and s["cevap"]:
            metin += f" [KAPANDI: {ilk_cumle(s['cevap'], 300)}]"
        cikti = motor.kos("question", "add", rid, metin[:1500])
        qid = cikti.split()[0]
        durum["questions"][s["id"]] = qid
        nq += 1
        if s["kapandi"]:
            motor.kos("question", "close", qid)
        if nq % 10 == 0:
            kaydet()
            print(f"... soru {nq} ({s['id']})")
    kaydet()
    print(f"sorular tamam: toplam eslenen {len(durum['questions'])} (bu kosuda {nq})")

    nh = 0
    for h in hipotezler:
        if h["id"] in durum["hypotheses"]:
            continue
        zmetin = " ".join(f"Z{i+1}={z}" for i, z in enumerate(h["z"]))
        kriter = f"{zmetin}; Sinif: {ilk_cumle(metin_temizle(h['sinif'], 400), 300)} (aday-mekanizma-envanteri.md {h['id']})"
        cikti = motor.kos(
            "hypothesis", "add",
            "--statement", f"{h['id']}: {h['ad']} [{h['model']}]"[:500],
            "--criterion", kriter[:900],
            "--confidence", str(guven_hesapla(h)),
            rid,
        )
        hid = cikti.split()[0]
        durum["hypotheses"][h["id"]] = hid
        nh += 1
        if h["elendi"]:
            motor.kos(
                "hypothesis", "outcome", "--status", "REFUTED",
                "--evidence", "aday-mekanizma-envanteri: ELENDI", hid,
            )
        if nh % 10 == 0:
            kaydet()
            print(f"... hipotez {nh} ({h['id']})")
    kaydet()
    print(f"hipotezler tamam: toplam eslenen {len(durum['hypotheses'])} (bu kosuda {nh})")


if __name__ == "__main__":
    main()