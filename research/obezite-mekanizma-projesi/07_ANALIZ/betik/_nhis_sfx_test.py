import io
import zipfile

import requests

import nhanes as nh

UA = {"User-Agent": nh.UA}
KOK = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/"

for yil, dosya in [(1985, "HPDPSMKG.zip"), (1990, "HPDPSAMP.zip"),
                   (1986, "VITAMINS.zip"), (1997, "personsx.zip")]:
    r = requests.get(f"{KOK}{yil}/{dosya}", headers=UA, timeout=300)
    print(f"\n{yil}/{dosya}  {len(r.content):,}b  ilk2={r.content[:2]!r}")
    try:
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            for i in z.infolist():
                print(f"    {i.filename:30s} {i.file_size:>12,}b")
    except Exception as e:
        print(f"    ✗ zipfile açamadı: {type(e).__name__} {str(e)[:70]}")
