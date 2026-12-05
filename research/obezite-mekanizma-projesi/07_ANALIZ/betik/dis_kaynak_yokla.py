"""
DIŞ AÇIK VERİ KAYNAKLARI — YOKLAMA (sonuç üretmez, yalnızca ne erişilebilir onu söyler)

Amaç: NHANES dışındaki açık veri tabanlarından hangilerinin PROGRAMLA çekilebildiğini
deneyerek bulmak. Tahmin edilmez, denenir. Çıktı: cikti/dis_kaynak_durum.csv

Öncelik gerekçeleri (projedeki açık işlere bağlı):
  • USDA ERS besin arzı  -> VA-17a/VA-17d: ABD kişi başı NİASİN zaman serisi (1909+).
                            Zhou'nun kullandığı seri. H34'ün Z1/Z2 köprüsü.
  • NCD-RisC              -> VA-04'ün kullandığı WHO toplamlarından daha ayrıntılı
                            ülke-yaş-cinsiyet BMI dağılımı.
  • BRFSS (1984+)         -> VA-01: 1980-88 boşluğu. Öz-bildirim (D3z) ama TEK aday.
  • OWID grapher CSV      -> çok sayıda göstergeyi tek biçimde veren kararlı uç nokta.
  • CDC Socrata (data.cdc.gov) -> NCHS/BRFSS türev tabloları.
"""
from __future__ import annotations

import pandas as pd
import requests

import nhanes as nh

UA = {"User-Agent": nh.UA}

ADAYLAR = [
    # ---- USDA ERS — besin ve BESİN ÖĞESİ arzı (niasin!) ----
    ("USDA ERS nutrient xlsx", "https://www.ers.usda.gov/sites/default/files/_laserfiche/DataFiles/50472/nutrients.xlsx"),
    ("USDA ERS nutrient alt", "https://www.ers.usda.gov/webdocs/DataFiles/50472/nutrients.xlsx"),
    ("USDA ERS FADS landing", "https://www.ers.usda.gov/data-products/food-availability-per-capita-data-system/"),
    # ---- NCD-RisC ----
    ("NCD-RisC BMI 2017 ülke", "https://www.ncdrisc.org/downloads/bmi/adults/NCD_RisC_Lancet_2017_BMI_age_standardised_country.csv"),
    ("NCD-RisC BMI 2024 ülke", "https://www.ncdrisc.org/downloads/bmi/NCD_RisC_Lancet_2024_BMI_age_standardised_country.csv"),
    ("NCD-RisC indirme sayfası", "https://www.ncdrisc.org/data-downloads-adiposity.html"),
    # ---- Our World in Data (kararlı grapher CSV) ----
    ("OWID obezite", "https://ourworldindata.org/grapher/share-of-adults-defined-as-obese.csv?csvType=full"),
    ("OWID günlük kalori", "https://ourworldindata.org/grapher/daily-per-capita-caloric-supply.csv?csvType=full"),
    ("OWID şeker arzı", "https://ourworldindata.org/grapher/sugar-per-person.csv?csvType=full"),
    # ---- CDC Socrata ----
    ("CDC BRFSS obezite/beslenme", "https://data.cdc.gov/resource/hn4x-zwk7.csv?$limit=5"),
    ("CDC BRFSS prevalans", "https://data.cdc.gov/resource/dttw-5yxu.csv?$limit=5"),
    ("CDC NHANES seçilmiş", "https://data.cdc.gov/resource/hzd5-m9zx.csv?$limit=5"),
    # ---- BRFSS ham yıllık ----
    ("BRFSS 1984 XPT zip", "https://www.cdc.gov/brfss/annual_data/1984/files/CDBRFS84XPT.zip"),
    ("BRFSS 1990 XPT zip", "https://www.cdc.gov/brfss/annual_data/1990/files/CDBRFS90XPT.zip"),
    # ---- Diğer ----
    ("WHO GHO OData BMI", "https://ghoapi.azureedge.net/api/NCD_BMI_30C"),
    ("FAOSTAT bulk FBS", "https://bulks-faostat.fao.org/production/FoodBalanceSheets_E_All_Data_(Normalized).zip"),
    ("GTEx medyan ifade", "https://gtexportal.org/api/v2/expression/medianGeneExpression?gencodeId=ENSG00000166741.5"),
    ("IHME GBD sonuç aracı", "https://vizhub.healthdata.org/gbd-results/"),
]


def yokla(ad: str, url: str) -> dict:
    try:
        r = requests.get(url, headers=UA, timeout=60, stream=True)
        ilk = next(r.iter_content(4096), b"")
        ct = r.headers.get("Content-Type", "")[:40]
        cl = r.headers.get("Content-Length", "?")
        r.close()
        # içerik tipi tahmini
        if ilk[:2] == b"PK":
            tip = "ZIP/XLSX"
        elif ilk[:5] == b"%PDF-":
            tip = "PDF"
        elif ilk[:1] in (b"{", b"["):
            tip = "JSON"
        elif b"<html" in ilk[:400].lower():
            tip = "HTML (veri değil)"
        else:
            tip = "metin/CSV"
        return {"kaynak": ad, "url": url, "http": r.status_code, "tip": tip,
                "boyut": cl, "content_type": ct,
                "ilk": ilk[:70].decode("utf-8", "replace").replace("\n", " ")}
    except Exception as e:
        return {"kaynak": ad, "url": url, "http": 0, "tip": "HATA",
                "boyut": "", "content_type": "", "ilk": str(e)[:70]}


def main():
    print("=" * 100)
    print("DIŞ AÇIK VERİ KAYNAKLARI — YOKLAMA")
    print("=" * 100)
    satir = []
    for ad, url in ADAYLAR:
        s = yokla(ad, url)
        satir.append(s)
        bayrak = "✓" if (s["http"] == 200 and s["tip"] not in ("HTML (veri değil)", "HATA", "PDF")) else "✗"
        print(f"  {bayrak} {ad:28s} HTTP {s['http']:3}  {s['tip']:16s} {s['boyut']:>12s}  {s['ilk'][:50]}")
    df = pd.DataFrame(satir)
    df.to_csv(nh.CIKTI / "dis_kaynak_durum.csv", index=False, encoding="utf-8")
    print(f"\nKullanılabilir: {(df.http.eq(200) & ~df.tip.isin(['HTML (veri değil)', 'HATA', 'PDF'])).sum()} / {len(df)}")
    print(f"Çıktı: {nh.CIKTI / 'dis_kaynak_durum.csv'}")


if __name__ == "__main__":
    main()
