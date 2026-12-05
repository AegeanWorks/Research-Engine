import requests

import nhanes as nh

UA = {"User-Agent": nh.UA}
ADAY = [
    "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/1985/HPDPSMKG.zip",
    "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/1990/HPDPSAMP.zip",
    "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/1986/VITAMINS.zip",
    "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/1997/personsx.zip",
    "http://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/1985/HPDPSMKG.zip",
]
for u in ADAY:
    try:
        r = requests.get(u, headers=UA, timeout=180, allow_redirects=True)
        print(f"{u.rsplit('/', 2)[-2]}/{u.rsplit('/', 1)[-1]:16s} HTTP {r.status_code}  "
              f"{len(r.content):>10,}b  ct={r.headers.get('Content-Type', '')[:30]:30s} "
              f"ilk={r.content[:24]!r}")
    except Exception as e:
        print(f"{u:80s} HATA {type(e).__name__} {str(e)[:60]}")
