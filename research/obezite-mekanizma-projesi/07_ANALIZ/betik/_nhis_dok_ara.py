import re

import requests

import nhanes as nh

UA = {"User-Agent": nh.UA}
KOK = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/"
LINK = re.compile(r'<A HREF="([^"]+)">', re.I)


def listele(u):
    try:
        r = requests.get(u, headers=UA, timeout=90)
        return LINK.findall(r.text) if r.status_code == 200 else []
    except Exception:
        return []


kok = listele(KOK)
yil = re.compile(r"/(19|20)\d\d/?$")
digerleri = [l for l in kok if not yil.search(l.rstrip("/"))]
print(f"Kök dizindeki YIL OLMAYAN öğeler ({len(digerleri)}):")
for l in digerleri:
    print("   ", l.rsplit("/", 2)[-2] if l.endswith("/") else l.rsplit("/", 1)[-1])

# Dokümantasyon klasörü var mı?
for aday in ["Documentation", "documentation", "docs", "DOC"]:
    icerik = listele(f"{KOK}{aday}/")
    if icerik:
        print(f"\n{aday}/ içeriği ({len(icerik)}):")
        for l in icerik[:40]:
            print("   ", l.rsplit("/", 1)[-1] or l.rsplit("/", 2)[-2])
        break

# 1985 klasöründe .zip dışında bir şey var mı?
for y in [1985, 1990, 1997]:
    ic = listele(f"{KOK}{y}/")
    adlar = [l.rsplit("/", 1)[-1] for l in ic]
    print(f"\n{y}/ tüm öğeler: {adlar}")
