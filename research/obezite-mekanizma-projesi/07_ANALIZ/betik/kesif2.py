"""Yeni kaynak keşfi — NHANES ek modülleri + dış API'ler."""
import requests
import nhanes as nh
from nhanes_dosya_kesif import var_mi

# NHANES ek modülleri: kavram -> aday temel adlar
ADAY = {
    "WHQ (kilo geçmişi)":      ["WHQ"],
    "PAQ (aktivite)":          ["PAQ"],
    "RXQ_RX (reçete)":         ["RXQ_RX"],
    "DSQTOT (takviye toplam)": ["DSQTOT", "DSQ1", "DSQ"],
    "DR1TOT (diyet gün 1)":    ["DR1TOT", "DRXTOT"],
    "BPX (kan basıncı)":       ["BPX", "BPXO"],
    "SLQ (uyku)":              ["SLQ"],
    "DIQ (diyabet anketi)":    ["DIQ"],
    "SMQ (sigara)":            ["SMQ"],
    "MCQ (tıbbi durum)":       ["MCQ"],
}
print("=== NHANES ek modülleri (XPT imzası ile) ===")
for d in nh.DONGULER:
    satir = []
    for kavram, adaylar in ADAY.items():
        b = ""
        for t in adaylar:
            ad = d.dosya(t)
            if var_mi(nh.BASE.format(yil=d.yil, dosya=ad)):
                b = ad; break
        satir.append(b or "—")
    print(f"{d.ad:13s} " + " | ".join(f"{s:9s}" for s in satir))
print("kavramlar:", " | ".join(k.split(" ")[0] for k in ADAY))

print("\n=== Dış API'ler ===")
UA = {"User-Agent": nh.UA}
for ad, url in [
    ("World Bank GDP pc (USA)", "https://api.worldbank.org/v2/country/USA/indicator/NY.GDP.PCAP.KD?format=json&per_page=5"),
    ("World Bank urban % (USA)", "https://api.worldbank.org/v2/country/USA/indicator/SP.URB.TOTL.IN.ZS?format=json&per_page=5"),
    ("CDC BRFSS SMART API",     "https://data.cdc.gov/api/views/dttw-5yxu/rows.json?$limit=1"),
    ("OECD obesity",            "https://sdmx.oecd.org/public/rest/data/OECD.ELS.HD,DSD_HEALTH_STAT@DF_OVERWEIGHT,/all?lastNObservations=1&format=csv"),
    ("Eurostat EHIS BMI",       "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hlth_ehis_bm1e?format=JSON&lang=EN&geo=DE&time=2019"),
    ("USDA FPED (added sugars)","https://www.ars.usda.gov/ARSUserFiles/80400530/pdf/fped/FPED_1718.zip"),
]:
    try:
        r = requests.get(url, headers=UA, timeout=45, stream=True)
        ilk = next(r.iter_content(2048), b"")
        print(f"  {ad:26s} HTTP {r.status_code}  {len(ilk)} bayt  {ilk[:60]!r}")
        r.close()
    except Exception as e:
        print(f"  {ad:26s} HATA {str(e)[:60]}")
