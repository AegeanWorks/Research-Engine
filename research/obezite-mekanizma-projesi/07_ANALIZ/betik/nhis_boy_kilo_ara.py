"""
NHIS'te BOY/KİLO hangi yıllarda var? — VA-01 (1980-88 boşluğu) için kritik.

NHIS 1963-2025 arası yıllık; ama boy/kilo her yıl SORULMADI. Ek modüllerde
(Health Habits 1976, Health Promotion & Disease Prevention 1985/1990, sonra
düzenli olarak 1997+ Sample Adult) bulunuyor.

Bu betik aday zip'leri indirip İÇİNDEKİ dokümantasyonda boy/kilo değişkeni
arar. Ham veriyi ÇÖZMEZ — yalnızca "hangi yılda var" sorusunu cevaplar.

⚠ NHIS ÖZ-BİLDİRİMDİR (D3z). VA-01'i KAPATMAZ; ölçümlü seriyle aynı sınıfta
değildir. Yalnızca kırılmanın yılını daraltmak için yön kontrolü sağlar ve
öz-bildirim yanlılığının zamanla değişmesi sahte eğilim üretebilir.
"""
from __future__ import annotations

import io
import re
import zipfile

import pandas as pd
import requests

import nhanes as nh

KOK = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/"
UA = {"User-Agent": nh.UA}

# Boy/kilo taşıma ihtimali olan dosyalar (yıl, dosya)
ADAYLAR = [
    (1976, "HLTHHABS.zip"), (1977, "H1SUPPLT.ZIP"),
    (1983, "ALCOHOLH.ZIP"),
    (1985, "HPDPSMKG.zip"), (1985, "PERSONSX.zip"),
    (1987, "CANCEPID.zip"), (1988, "ALCOHOLX.zip"),
    (1990, "PERSONSX.zip"), (1991, "ENVRHLTH.zip"),
    (1992, "CANCEPID.zip"),
    (1997, "personsx.zip"), (1998, "personsx.zip"),
]

DESEN = re.compile(r"(HEIGHT|WEIGHT|HGT|WGT|BMI|TALL|POUNDS|INCHES)", re.I)


def dizin(yil: int) -> list[str]:
    try:
        r = requests.get(f"{KOK}{yil}/", headers=UA, timeout=90)
        return [l.rsplit("/", 1)[-1] for l in re.findall(r'<A HREF="([^"]+)">', r.text, re.I)
                if "." in l.rsplit("/", 1)[-1]]
    except Exception:
        return []


def incele(yil: int, dosya: str) -> dict:
    url = f"{KOK}{yil}/{dosya}"
    try:
        r = requests.get(url, headers=UA, timeout=300)
        if r.status_code != 200:
            return {"yil": yil, "dosya": dosya, "durum": f"HTTP {r.status_code}", "bulgu": ""}
        if r.content[:2] != b"PK":
            return {"yil": yil, "dosya": dosya, "durum": "zip değil", "bulgu": ""}
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            adlar = z.namelist()
            bulgu = []
            for n in adlar:
                # dokümantasyon / layout dosyalarında ara
                if n.lower().endswith((".txt", ".sas", ".pdf", ".doc", ".sps", ".dct", ".do")):
                    try:
                        with z.open(n) as fh:  # hygiene: allow binary zip member stream, not text
                            metin = fh.read(600_000).decode("latin1", "replace")
                        for m in set(x.upper() for x in DESEN.findall(metin)):
                            bulgu.append(m)
                    # hygiene: allow optional file: a missing cycle is expected
                    except Exception:
                        pass
            return {"yil": yil, "dosya": dosya, "durum": f"OK ({len(r.content):,}b)",
                    "icerik": "; ".join(adlar[:6]),
                    "bulgu": ", ".join(sorted(set(bulgu))[:8])}
    except Exception as e:
        return {"yil": yil, "dosya": dosya, "durum": f"{type(e).__name__}", "bulgu": ""}


def main():
    print("=" * 96); print("NHIS — BOY/KİLO ARAMASI"); print("=" * 96)
    print("\n1980-1990 klasörlerinin tam içeriği:")
    for y in range(1980, 1991):
        d = dizin(y)
        print(f"  {y}: {d}")

    print("\n" + "=" * 96)
    print("Aday dosyaların dokümantasyonunda boy/kilo değişkeni araması")
    print("=" * 96)
    satir = []
    for yil, dosya in ADAYLAR:
        s = incele(yil, dosya)
        satir.append(s)
        isaret = "✓" if s["bulgu"] else "·"
        print(f"  {isaret} {yil} {dosya:16s} {s['durum']:18s} {s['bulgu'][:60]}")
    pd.DataFrame(satir).to_csv(nh.CIKTI / "nhis_boy_kilo_arama.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'nhis_boy_kilo_arama.csv'}")


if __name__ == "__main__":
    main()
