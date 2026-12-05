"""
KÜRESEL ÜLKE-YIL PANELİ KURUCU
  Sonuç   : WHO GHO (NCD-RisC tahminleri) — ortalama BMI, ≥25, ≥30, <18.5; ülke × cinsiyet × yıl 1975-2016
  Maruziyet: FAOSTAT Gıda Denge Tabloları — ülke × yıl × kalem, kcal/kişi/gün; 1961-2013 (tarihsel) + 2010+ (yeni)

Çıktı: veri/kuresel/who_bmi.parquet, fao_arz.parquet, panel.parquet
Kanıt kodu: D9/E1 (ekolojik; ülke düzeyi). GUIDELINE §5.2 sıra 8 — Z1/Z3 için.
"""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

import nhanes as nh

KURESEL = nh.KOK / "veri" / "kuresel"
KURESEL.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": nh.UA}

# --------------------------------------------------------------------------- #
# WHO GHO
# --------------------------------------------------------------------------- #
GHO = "https://ghoapi.azureedge.net/api/{ind}"
GHO_IND = {"NCD_BMI_MEAN": "BMI_ORT", "NCD_BMI_30A": "OBEZ_PCT",
           "NCD_BMI_25A": "FAZLA_PCT", "NCD_BMI_18A": "ZAYIF_PCT"}
CINS = {"SEX_MLE": "E", "SEX_FMLE": "K", "SEX_BTSX": "T"}


def who_indir() -> pd.DataFrame:
    hedef = KURESEL / "who_bmi.parquet"
    if hedef.exists():
        return pd.read_parquet(hedef)
    parcalar = []
    for ind, ad in GHO_IND.items():
        r = requests.get(GHO.format(ind=ind), headers=UA, timeout=300)
        r.raise_for_status()
        v = pd.DataFrame(r.json()["value"])
        v = v[v.SpatialDimType == "COUNTRY"]
        v = v[["SpatialDim", "TimeDim", "Dim1", "NumericValue", "Low", "High"]]
        v.columns = ["ISO3", "YIL", "CINS", ad, ad + "_ALT", ad + "_UST"]
        v["CINS"] = v.CINS.map(CINS)
        parcalar.append(v)
        print(f"  WHO {ind:14s} -> {ad:10s} {len(v):6d} satır")
    who = parcalar[0]
    for p in parcalar[1:]:
        who = who.merge(p, on=["ISO3", "YIL", "CINS"], how="outer")
    who.to_parquet(hedef, index=False)
    return who


# --------------------------------------------------------------------------- #
# FAOSTAT
# --------------------------------------------------------------------------- #
FAO_URL = {
    "hist": "https://bulks-faostat.fao.org/production/FoodBalanceSheetsHistoric_E_All_Data_(Normalized).zip",
    "yeni": "https://bulks-faostat.fao.org/production/FoodBalanceSheets_E_All_Data_(Normalized).zip",
}
# Kalemler (FAO standart adları) -> kısa ad. Element: "Food supply (kcal/capita/day)" ve gram karşılıkları.
FAO_KALEM = {
    "Grand Total": "TOPLAM",
    "Sugar & Sweeteners": "SEKER_TATLANDIRICI",
    "Sugar (Raw Equivalent)": "SEKER_HAM",
    "Sweeteners, Other": "TATLANDIRICI_DIGER",
    "Vegetable Oils": "BITKISEL_YAG",
    "Soyabean Oil": "SOYA_YAGI",
    "Animal fats": "HAYVANSAL_YAG",
    "Animal Products": "HAYVANSAL_URUNLER",
    "Vegetal Products": "BITKISEL_URUNLER",
    "Cereals - Excluding Beer": "TAHIL",
    "Meat": "ET",
    "Milk - Excluding Butter": "SUT",
    "Fruits - Excluding Wine": "MEYVE",
    "Vegetables": "SEBZE",
    "Alcoholic Beverages": "ALKOL",
}
FAO_ELEMENT = {
    "Food supply (kcal/capita/day)": "KCAL",
    "Protein supply quantity (g/capita/day)": "PROTEIN_G",
    "Fat supply quantity (g/capita/day)": "YAG_G",
}


def fao_indir(anahtar: str) -> pd.DataFrame:
    hedef = KURESEL / f"fao_{anahtar}.parquet"
    if hedef.exists():
        return pd.read_parquet(hedef)
    zipyol = KURESEL / f"fao_{anahtar}.zip"
    if not zipyol.exists():
        print(f"  FAOSTAT {anahtar}: indiriliyor ...")
        nh._indir_buyuk(FAO_URL[anahtar], zipyol)
    with zipfile.ZipFile(zipyol) as z:
        csvler = [n for n in z.namelist() if n.lower().endswith(".csv") and "Normalized" in n]
        ad = csvler[0]
        print(f"  FAOSTAT {anahtar}: {ad} okunuyor ...")
        with z.open(ad) as f:  # hygiene: allow binary zip member stream, not text
            df = pd.read_csv(f, encoding="latin1", low_memory=False)
    print(f"    ham: {df.shape}, sütunlar: {list(df.columns)}")
    # FAOSTAT'ta ISO3 yok; "Area Code (M49)" (UN numerik) var -> pycountry ile ISO3'e çevir
    import pycountry
    kol = {c.lower(): c for c in df.columns}
    m49 = next((kol[k] for k in kol if "m49" in k), None)
    area = kol.get("area"); item = kol.get("item"); elem = kol.get("element")
    yil = kol.get("year"); val = kol.get("value")
    df = df[df[item].isin(FAO_KALEM) & df[elem].isin(FAO_ELEMENT)].copy()

    def m49_iso3(v):
        s = str(v).strip().lstrip("'").zfill(3)
        c = pycountry.countries.get(numeric=s)
        return c.alpha_3 if c else None
    kodlar = df[m49].astype(str).unique()
    esleme = {k: m49_iso3(k) for k in kodlar}
    df["ISO3"] = df[m49].astype(str).map(esleme)
    eslesmeyen = df[df.ISO3.isna()][area].unique()
    out = pd.DataFrame({
        "ISO3": df.ISO3, "M49": df[m49].astype(str).str.lstrip("'"), "ULKE": df[area],
        "KALEM": df[item].map(FAO_KALEM), "ELEMENT": df[elem].map(FAO_ELEMENT),
        "YIL": df[yil].astype(int), "DEGER": df[val].astype(float),
    })
    out["KAYNAK"] = anahtar
    out = out[out.ISO3.notna()]          # bölgesel toplamlar (World, Africa...) ISO3 almaz, düşer
    out.to_parquet(hedef, index=False)
    print(f"    filtrelenmiş: {out.shape}; ISO3 eşleşmeyen alan sayısı: {len(eslesmeyen)} (bölgesel toplamlar beklenir)")
    if len(eslesmeyen) <= 25:
        print("    eşleşmeyen:", list(eslesmeyen))
    return out


def fao_genis(fao: pd.DataFrame) -> pd.DataFrame:
    """Uzun -> geniş: her satır ülke-yıl, sütunlar KALEM_ELEMENT."""
    fao = fao.copy()
    fao["SUTUN"] = fao.KALEM + "_" + fao.ELEMENT
    g = fao.pivot_table(index=["ISO3", "ULKE", "YIL"], columns="SUTUN", values="DEGER", aggfunc="first").reset_index()
    g.columns.name = None
    return g


def main():
    print("=== WHO GHO ===")
    who = who_indir()
    print(f"WHO: {who.shape}, ülke: {who.ISO3.nunique()}, yıl: {who.YIL.min()}-{who.YIL.max()}")

    print("\n=== FAOSTAT ===")
    h = fao_indir("hist")
    y = fao_indir("yeni")
    # Örtüşen 2010-2013: tarihsel öncelikli (metodoloji tutarlılığı)
    y = y[y.YIL > h.YIL.max()]
    fao = pd.concat([h, y], ignore_index=True)
    fao_g = fao_genis(fao)
    fao_g.to_parquet(KURESEL / "fao_arz.parquet", index=False)
    print(f"FAO geniş: {fao_g.shape}, ülke: {fao_g.ISO3.nunique()}, yıl: {fao_g.YIL.min()}-{fao_g.YIL.max()}")
    print("Sütunlar:", [c for c in fao_g.columns if c not in ("ISO3", "ULKE", "YIL")])

    print("\n=== PANEL ===")
    who_t = who[who.CINS == "T"].drop(columns=["CINS"])
    panel = who_t.merge(fao_g, on=["ISO3", "YIL"], how="inner")
    panel.to_parquet(KURESEL / "panel.parquet", index=False)
    print(f"Panel (her iki cinsiyet birlikte): {panel.shape}, ülke: {panel.ISO3.nunique()}, yıl: {panel.YIL.min()}-{panel.YIL.max()}")
    print(panel[["ISO3", "YIL", "BMI_ORT", "OBEZ_PCT", "TOPLAM_KCAL", "SEKER_TATLANDIRICI_KCAL", "BITKISEL_YAG_KCAL"]]
          .query("ISO3 == 'USA' and YIL % 10 == 0").to_string(index=False))


if __name__ == "__main__":
    main()
