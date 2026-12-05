"""
NHIS (National Health Interview Survey) KEŞFİ

NEDEN: NHANES 1999'da başlıyor (sürekli seri). [VA-01](../../02_LITERATUR/veri-aciklari.md)
projenin en yüksek öncelikli veri açığı: 1980-88 penceresinde ÖLÇÜMLÜ ulusal
antropometri yok. BRFSS ham dosyaları HTTP 403 verdi.

NHIS bir alternatif: öz-bildirim (D3z) ama uzun seri ve çok büyük n.
Boy/kilo öz-bildirimi 1997'den itibaren düzenli.

⚠ ÖNEMLİ SINIR: NHIS ÖZ-BİLDİRİMDİR. Ölçümlü seriyle aynı sınıfta değildir ve
VA-01'i KAPATMAZ — yalnızca yön kontrolü sağlar. Öz-bildirim yanlılığı zamanla
değişirse sahte eğilim üretir (bu, NHANES ile çapraz doğrulanabilir).

Bu betik yalnızca KEŞİF yapar: dizinde ne var?
"""
from __future__ import annotations

import re

import pandas as pd
import requests

import nhanes as nh

KOK = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/"
UA = {"User-Agent": nh.UA}
LINK = re.compile(r'<A HREF="([^"]+)">', re.I)


def listele(url: str) -> list[str]:
    try:
        r = requests.get(url, headers=UA, timeout=90)
        if r.status_code != 200:
            print(f"  ✗ {url} -> HTTP {r.status_code}")
            return []
        return LINK.findall(r.text)
    except Exception as e:
        print(f"  ✗ {url} -> {type(e).__name__}")
        return []


def main():
    print("=" * 78); print("NHIS DİZİN KEŞFİ"); print("=" * 78)
    ust = listele(KOK)
    print(f"\nKök dizinde {len(ust)} öğe")
    yillar = sorted({l.rstrip("/").rsplit("/", 1)[-1] for l in ust
                     if re.fullmatch(r"/.*?/(19|20)\d\d/?", l)})
    print(f"Yıl klasörleri ({len(yillar)}): {yillar}")

    satir = []
    for y in yillar:
        icerik = listele(f"{KOK}{y}/")
        dosyalar = [l.rsplit("/", 1)[-1] for l in icerik if "." in l.rsplit("/", 1)[-1]]
        satir.append({"yil": y, "dosya_sayisi": len(dosyalar), "dosyalar": "; ".join(dosyalar[:12])})
        print(f"  {y}: {len(dosyalar):3d} dosya  {dosyalar[:6]}")

    if satir:
        df = pd.DataFrame(satir)
        df.to_csv(nh.CIKTI / "nhis_dizin.csv", index=False, encoding="utf-8")
        print(f"\nÇıktı: {nh.CIKTI / 'nhis_dizin.csv'}")
        print(f"Yıl aralığı: {yillar[0]} – {yillar[-1]}" if yillar else "")


if __name__ == "__main__":
    main()
