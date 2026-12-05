"""
DIŞ KAYNAK YOKLAMASI — 2. TUR

Hedef: NHANES dışına çıkmak. Öncelik, projedeki AÇIK sorulara bağlı:

  • VA-17d  "Artan niasin nereden geliyor?" -> gıda bileşim veri tabanları
            (USDA FoodData Central) + NHANES bireysel besin kayıtları
  • Katkı maddeleri (kullanıcının açık isteği) -> Open Food Facts
            ürün düzeyinde E-numarası/katkı maddesi verisi, ülke ve zamanla
  • H34 mekanizma (NNMT) -> GTEx doku ifadesi
  • Ekolojik testler -> WHO GHO tam gösterge listesi, Eurostat, OECD
  • ABD uzun seri -> NHIS

Bu betik SONUÇ ÜRETMEZ; hangi uç noktanın çalıştığını söyler.
Çıktı: cikti/dis_kaynak2_durum.csv
"""
from __future__ import annotations

import pandas as pd
import requests

import nhanes as nh

UA = {"User-Agent": nh.UA}

ADAYLAR = [
    # ---- Open Food Facts: katkı maddeleri ----
    ("OFF additives listesi", "https://world.openfoodfacts.org/additives.json"),
    ("OFF additive ürünleri", "https://world.openfoodfacts.org/additive/e330-citric-acid.json?page_size=5"),
    ("OFF arama API v2", "https://world.openfoodfacts.org/api/v2/search?categories_tags_en=breakfast-cereals&fields=code,product_name,additives_tags&page_size=5"),
    ("OFF ülke US", "https://us.openfoodfacts.org/additives.json"),
    ("OFF kategori listesi", "https://world.openfoodfacts.org/categories.json"),
    # ---- USDA FoodData Central ----
    ("FDC API (DEMO_KEY)", "https://api.nal.usda.gov/fdc/v1/foods/search?query=enriched%20wheat%20flour&pageSize=3&api_key=DEMO_KEY"),
    ("FDC bulk dizini", "https://fdc.nal.usda.gov/fdc-datasets/"),
    ("FDC SR Legacy zip", "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip"),
    # ---- GTEx (mekanizma) ----
    ("GTEx gen arama NNMT", "https://gtexportal.org/api/v2/reference/gene?geneId=NNMT"),
    ("GTEx doku listesi", "https://gtexportal.org/api/v2/dataset/tissueSiteDetail"),
    # ---- WHO GHO tam liste ----
    ("WHO GHO gösterge listesi", "https://ghoapi.azureedge.net/api/Indicator"),
    # ---- Eurostat / OECD ----
    ("Eurostat BMI (EHIS)", "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hlth_ehis_bm1e?format=JSON&lang=EN"),
    ("OECD sağlık SDMX", "https://sdmx.oecd.org/public/rest/data/OECD.ELS.HD,DSD_HEALTH_LVNG@DF_HEALTH_LVNG_BW,/all?format=csvfile&lastNObservations=1"),
    # ---- ABD diğer ----
    ("NHIS ftp dizini", "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/"),
    ("CDC WONDER API", "https://wonder.cdc.gov/controller/datarequest/D76"),
    # ---- Kimyasal / toksikoloji ----
    ("EPA CompTox arama", "https://comptox.epa.gov/dashboard-api/ccdapp1/search/chemical/start-with/niacin"),
    ("PubChem niasin", "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/niacin/property/MolecularFormula/JSON"),
    ("ClinicalTrials.gov v2", "https://clinicaltrials.gov/api/v2/studies?query.term=obesity%20niacin&pageSize=3"),
]


def yokla(ad: str, url: str) -> dict:
    try:
        r = requests.get(url, headers=UA, timeout=90, stream=True)
        ilk = next(r.iter_content(4096), b"")
        ct = r.headers.get("Content-Type", "")[:35]
        r.close()
        if ilk[:2] == b"PK":
            tip = "ZIP"
        elif ilk[:1] in (b"{", b"["):
            tip = "JSON"
        elif b"<html" in ilk[:500].lower():
            tip = "HTML (veri değil)"
        elif b"<?xml" in ilk[:200].lower():
            tip = "XML"
        else:
            tip = "metin/CSV"
        return {"kaynak": ad, "url": url, "http": r.status_code, "tip": tip,
                "content_type": ct, "ilk": ilk[:90].decode("utf-8", "replace").replace("\n", " ")}
    except Exception as e:
        return {"kaynak": ad, "url": url, "http": 0, "tip": "HATA",
                "content_type": "", "ilk": f"{type(e).__name__}: {str(e)[:60]}"}


def main():
    print("=" * 108)
    print("DIŞ KAYNAK YOKLAMASI — 2. TUR")
    print("=" * 108)
    satir = []
    for ad, url in ADAYLAR:
        s = yokla(ad, url)
        satir.append(s)
        ok = s["http"] == 200 and s["tip"] in ("JSON", "ZIP", "metin/CSV", "XML")
        print(f"  {'✓' if ok else '✗'} {ad:26s} HTTP {s['http']:3}  {s['tip']:17s} {s['ilk'][:52]}")
    df = pd.DataFrame(satir)
    df.to_csv(nh.CIKTI / "dis_kaynak2_durum.csv", index=False, encoding="utf-8")
    ok = (df.http.eq(200) & df.tip.isin(["JSON", "ZIP", "metin/CSV", "XML"])).sum()
    print(f"\nKullanılabilir: {ok} / {len(df)}")
    print(f"Çıktı: {nh.CIKTI / 'dis_kaynak2_durum.csv'}")


if __name__ == "__main__":
    main()
