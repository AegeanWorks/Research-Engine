"""
DIŞ AÇIK VERİ KAYNAKLARI — İNDİRME VE KURULUM

Yoklama sonuçlarına göre (dis_kaynak_yokla.py) programla çekilebilen kaynaklar
indirilir ve parquet'e çevrilir. Çıktı: veri/dis/

ÇEKİLEN KAYNAKLAR
  1. NCD-RisC (Nature 2026)  — ülke × yıl × cinsiyet BMI ortalama + prevalans,
                               ayrıca YAŞA ÖZGÜ dosyalar. VA-04'ün kullandığı WHO
                               toplamlarından daha ayrıntılı; VA-02d (yaş) için girdi.
  2. OWID grapher CSV        — obezite, kalori arzı vb. kararlı uç nokta.
  3. CDC BRFSS (Socrata)     — eyalet düzeyi obezite/aktivite/beslenme, 2011+.
  4. WHO GHO OData           — ham gösterge kayıtları.

⚠ ERİŞİLEMEYENLER (yoklamada doğrulandı, tahmin değil):
  • BRFSS ham yıllık dosyalar (1984+) -> HTTP 403. CDC bot engeli.
    VA-01'in 1980-88 boşluğu BU YOLLA KAPANMIYOR.
  • USDA ERS besin öğesi arzı (niasin serisi) -> URL 404. Ayrıca aranacak (VA-17a).
  • www.ncdrisc.org -> HTTP 421. `ncdrisc.org` (www YOK) kullanılmalı.
"""
from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

import nhanes as nh

DIS = nh.KOK / "veri" / "dis"
DIS.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": nh.UA}
# ⚠ www YOK — www.ncdrisc.org HTTP 421 (Misdirected Request) veriyor
NCD = "https://ncdrisc.org/downloads/bmi-2026/adult/"

NCD_DOSYA = {
    "ncdrisc_ulke":  "NCD_RisC_Nature_2026_BMI_age_standardised_country.csv",
    "ncdrisc_bolge": "NCD_RisC_Nature_2026_BMI_age_standardised_region.csv",
    "ncdrisc_dunya": "NCD_RisC_Nature_2026_BMI_age_standardised_world.csv",
}
NCD_ZIP = {
    "ncdrisc_yas_kadin": "NCD_RisC_Nature_2026_BMI_female_age_specific_country.zip",
    "ncdrisc_yas_erkek": "NCD_RisC_Nature_2026_BMI_male_age_specific_country.zip",
}

OWID = {
    "owid_obezite":  "https://ourworldindata.org/grapher/share-of-adults-defined-as-obese.csv?csvType=full",
    "owid_kalori":   "https://ourworldindata.org/grapher/daily-per-capita-caloric-supply.csv?csvType=full",
}

SOCRATA = {
    "brfss_obezite": "https://data.cdc.gov/resource/hn4x-zwk7.csv",
    "brfss_prev":    "https://data.cdc.gov/resource/dttw-5yxu.csv",
}


def indir(url: str, ad: str) -> bytes | None:
    try:
        r = requests.get(url, headers=UA, timeout=300)
        if r.status_code != 200 or len(r.content) < 500:
            print(f"    ✗ {ad}: HTTP {r.status_code}, {len(r.content)} bayt")
            return None
        print(f"    ✓ {ad}: {len(r.content):,} bayt")
        return r.content
    except Exception as e:
        print(f"    ✗ {ad}: {type(e).__name__} {str(e)[:60]}")
        return None


def kaydet(df: pd.DataFrame, ad: str) -> None:
    df.columns = [str(c).strip() for c in df.columns]
    df.to_parquet(DIS / f"{ad}.parquet", index=False)
    print(f"      -> {ad}.parquet  {df.shape[0]:,} × {df.shape[1]}")


def ncdrisc():
    print("\n[1] NCD-RisC (Nature 2026)")
    for ad, dosya in NCD_DOSYA.items():
        ham = indir(NCD + dosya, dosya)
        if ham:
            kaydet(pd.read_csv(io.BytesIO(ham)), ad)
    for ad, dosya in NCD_ZIP.items():
        ham = indir(NCD + dosya.replace(" ", "%20"), dosya)
        if not ham:
            continue
        try:
            with zipfile.ZipFile(io.BytesIO(ham)) as z:
                icler = [n for n in z.namelist() if n.lower().endswith(".csv")]
                print(f"      zip içi {len(icler)} csv")
                parcalar = []
                for n in icler:
                    with z.open(n) as fh:  # hygiene: allow binary zip member stream, not text
                        parcalar.append(pd.read_csv(fh))
                kaydet(pd.concat(parcalar, ignore_index=True), ad)
        except Exception as e:
            print(f"      ✗ zip okunamadı: {e}")


def owid():
    print("\n[2] Our World in Data")
    for ad, url in OWID.items():
        ham = indir(url, ad)
        if ham:
            kaydet(pd.read_csv(io.BytesIO(ham)), ad)


def socrata():
    print("\n[3] CDC BRFSS (Socrata, sayfalı)")
    for ad, temel in SOCRATA.items():
        parcalar, ofset, limit = [], 0, 50_000
        while True:
            url = f"{temel}?$limit={limit}&$offset={ofset}"
            try:
                r = requests.get(url, headers=UA, timeout=300)
                if r.status_code != 200:
                    print(f"    ✗ {ad}: HTTP {r.status_code}"); break
                p = pd.read_csv(io.BytesIO(r.content), low_memory=False)
            except Exception as e:
                print(f"    ✗ {ad}: {str(e)[:60]}"); break
            if len(p) == 0:
                break
            parcalar.append(p); ofset += limit
            print(f"    … {ad}: {ofset:,} satıra kadar çekildi")
            if len(p) < limit or ofset >= 500_000:
                break
        if parcalar:
            kaydet(pd.concat(parcalar, ignore_index=True), ad)


def who_gho():
    print("\n[4] WHO GHO OData")
    for ad, kod in {"who_bmi30_ham": "NCD_BMI_30C", "who_bmi_ort_ham": "NCD_BMI_MEANC"}.items():
        ham = indir(f"https://ghoapi.azureedge.net/api/{kod}", kod)
        if ham:
            try:
                kaydet(pd.json_normalize(pd.read_json(io.BytesIO(ham))["value"]), ad)
            except Exception as e:
                print(f"      ✗ ayrıştırılamadı: {e}")


def main():
    print("=" * 78); print("DIŞ AÇIK VERİ KAYNAKLARI — İNDİRME"); print("=" * 78)
    ncdrisc(); owid(); socrata(); who_gho()

    print("\n" + "=" * 78); print("ÜRETİLEN DOSYALAR"); print("=" * 78)
    for p in sorted(DIS.glob("*.parquet")):
        d = pd.read_parquet(p)
        print(f"  {p.name:28s} {d.shape[0]:>9,} × {d.shape[1]:<3}  {list(d.columns)[:6]}")


if __name__ == "__main__":
    main()
