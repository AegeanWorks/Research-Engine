"""
TAM YEREL AYNA — NHANES'in tamamını diske indirir ve DOĞRULAR

NEDEN
  Ağa bağımlı keşif GÜVENİLMEZ (bkz. nhanes_katalog.py başlığı): CDC kısıtlaması
  sessiz yanlış negatif üretiyor ve yerel önbellek bunu maskeliyor.
  Çözüm: her şeyi bir kez indir, doğrula, bir daha ağa çıkma.

GİRDİ  : cikti/nhanes_resmi_katalog.csv  (CDC'nin kendi listesi, 1 598 dosya)
ÇIKTI  : veri/ham/*.xpt  +  cikti/yerel_ayna_manifest.csv

DOĞRULAMA (her dosya için)
  • boyut >= MIN_BAYT (50 KB)          — hata sayfası değil
  • ilk baytlar SAS XPT imzası taşıyor — gerçekten XPT
  • sha256 kaydedilir                  — tekrarlanabilirlik

SÜRDÜRÜLEBİLİR: zaten doğrulanmış dosyalar atlanır; betik kesilirse kaldığı
yerden devam eder.

ÖNCELİK SIRASI: analitik yoğunluğu yüksek bileşenler önce; devasa bireysel
besin dosyaları (Dietary) en sona.
"""
from __future__ import annotations

import hashlib
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

import nhanes as nh

XPT_IMZA = b"HEADER RECORD*******LIBRARY HEADER RECORD"
MANIFEST = nh.CIKTI / "yerel_ayna_manifest.csv"
ES_ZAMANLI = 3
DENEME = 5
ONCELIK = {"Demographics": 0, "Examination": 1, "Laboratory": 2,
           "Questionnaire": 3, "Dietary": 4}


def yerel_dogrula(yol) -> tuple[bool, int, str]:
    """Diskteki dosya geçerli bir XPT mi?"""
    if not yol.exists():
        return False, 0, ""
    boyut = yol.stat().st_size
    if boyut < nh.MIN_BAYT:
        return False, boyut, ""
    with open(yol, "rb") as f:
        if not f.read(len(XPT_IMZA)).startswith(XPT_IMZA):
            return False, boyut, ""
    h = hashlib.sha256()
    with open(yol, "rb") as f:
        for parca in iter(lambda: f.read(1 << 20), b""):
            h.update(parca)
    return True, boyut, h.hexdigest()


def indir(satir: dict) -> dict:
    ad, url = satir["dosya_adi"], satir["xpt_url"]
    yol = nh.HAM / f"{ad}.xpt"

    tamam, boyut, sha = yerel_dogrula(yol)
    if tamam:
        return {**satir, "durum": "ZATEN_VAR", "boyut": boyut, "sha256": sha}

    for k in range(DENEME):
        try:
            r = requests.get(url, headers={"User-Agent": nh.UA}, timeout=600)
            if r.status_code == 404:
                return {**satir, "durum": "404", "boyut": 0, "sha256": ""}
            if r.status_code != 200 or len(r.content) < nh.MIN_BAYT:
                time.sleep(2 * (k + 1)); continue
            if not r.content.startswith(XPT_IMZA):
                time.sleep(2 * (k + 1)); continue      # muhtemelen kısıtlama/hata sayfası
            yol.write_bytes(r.content)
            return {**satir, "durum": "INDIRILDI", "boyut": len(r.content),
                    "sha256": hashlib.sha256(r.content).hexdigest()}
        except Exception:
            time.sleep(2 * (k + 1))
    return {**satir, "durum": "BASARISIZ", "boyut": 0, "sha256": ""}


def main():
    kat = pd.read_csv(nh.CIKTI / "nhanes_resmi_katalog.csv")
    kat["oncelik"] = kat.bilesen.map(ONCELIK).fillna(9)
    kat = kat.sort_values(["oncelik", "yillar", "dosya_adi"]).reset_index(drop=True)

    print("=" * 78); print(f"TAM YEREL AYNA — {len(kat):,} dosya"); print("=" * 78)
    var = sum(1 for a in kat.dosya_adi if (nh.HAM / f"{a}.xpt").exists())
    print(f"Diskte hâlihazırda: {var:,}   indirilecek (yaklaşık): {len(kat) - var:,}\n")

    sonuc, toplam_bayt, n = [], 0, 0
    with ThreadPoolExecutor(max_workers=ES_ZAMANLI) as ex:
        for s in ex.map(indir, kat.to_dict("records")):
            sonuc.append(s); n += 1; toplam_bayt += s["boyut"]
            if s["durum"] in ("INDIRILDI", "BASARISIZ", "404") or n % 50 == 0:
                print(f"  [{n:4d}/{len(kat)}] {s['dosya_adi']:22s} {s['durum']:10s} "
                      f"{s['boyut'] / 1e6:8.1f} MB   toplam {toplam_bayt / 1e9:.2f} GB")

    man = pd.DataFrame(sonuc)
    man.to_csv(MANIFEST, index=False, encoding="utf-8")

    print("\n" + "=" * 78); print("SONUÇ"); print("=" * 78)
    print(man.durum.value_counts().to_string())
    print(f"\nToplam yerel boyut: {man.boyut.sum() / 1e9:.2f} GB")
    kotu = man[man.durum.isin(["BASARISIZ", "404"])]
    if len(kotu):
        print(f"\n⚠ Alınamayan {len(kotu)} dosya:")
        print(kotu[["bilesen", "yillar", "dosya_adi", "durum"]].head(40).to_string(index=False))
    print(f"\nManifest: {MANIFEST}")


if __name__ == "__main__":
    main()
