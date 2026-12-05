"""
VA-04f · KÜRESEL PANEL Q2, GELİŞMİŞLİK KONTROLÜYLE
Dünya Bankası: GDP/kişi (sabit 2015 USD), kentleşme %. 1980→2013 Δ.

Önceden yazılan soru: VA-04 Q2'de gıda arzı Δ'ları BMI Δ'yı öngörmüyordu (R²=0.16) ve
alkol tek anlamlıydı (gelişmişlik vekili şüphesi). GDP ve kentleşme eklenince:
  (a) alkol etkisi kayboluyor mu  (b) herhangi bir gıda kalemi ortaya çıkıyor mu
  (c) gelişmişliğin kendisi BMI/dispersiyon Δ'yı öngörüyor mu
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import requests
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

KURESEL = nh.KOK / "veri" / "kuresel"
WB = "https://api.worldbank.org/v2/country/all/indicator/{ind}?format=json&per_page=20000&date=1975:2023"


def wb_indir(ind: str, ad: str) -> pd.DataFrame:
    hedef = KURESEL / f"wb_{ad}.parquet"
    if hedef.exists():
        return pd.read_parquet(hedef)
    r = requests.get(WB.format(ind=ind), headers={"User-Agent": nh.UA}, timeout=300)
    r.raise_for_status()
    v = pd.DataFrame(r.json()[1])
    out = pd.DataFrame({"ISO3": v.countryiso3code, "YIL": v.date.astype(int), ad: v.value.astype(float)})
    out = out[out.ISO3.str.len() == 3]
    out.to_parquet(hedef, index=False)
    print(f"  WB {ind:18s} -> {ad}: {len(out)} satır, {out.ISO3.nunique()} ülke")
    return out


def main():
    print("=== Dünya Bankası ===")
    gdp = wb_indir("NY.GDP.PCAP.KD", "GDP_PC")
    urb = wb_indir("SP.URB.TOTL.IN.ZS", "KENT_PCT")
    wb = gdp.merge(urb, on=["ISO3", "YIL"], how="outer")
    wb.to_parquet(KURESEL / "wb.parquet", index=False)

    w = pd.read_parquet(KURESEL / "who_bmi_lognormal.parquet")
    w = w[(w.CINS == "T") & w.SIGMA_LN.notna()]
    fao = pd.read_parquet(KURESEL / "fao_arz.parquet")

    f80 = fao[fao.YIL == 1980].set_index("ISO3"); f13 = fao[fao.YIL == 2013].set_index("ISO3")
    w80 = w[w.YIL == 1980].set_index("ISO3"); w13 = w[w.YIL == 2013].set_index("ISO3")
    b80 = wb[wb.YIL == 1980].set_index("ISO3"); b13 = wb[wb.YIL == 2013].set_index("ISO3")
    ortak = f80.index.intersection(f13.index).intersection(w80.index).intersection(w13.index).intersection(b80.index).intersection(b13.index)

    kalem = ["SEKER_TATLANDIRICI_KCAL", "BITKISEL_YAG_KCAL", "HAYVANSAL_YAG_KCAL", "TOPLAM_KCAL", "TOPLAM_PROTEIN_G", "ALKOL_KCAL"]
    d = pd.DataFrame(index=ortak)
    for k in kalem:
        d["d_" + k] = f13.loc[ortak, k] - f80.loc[ortak, k]
    d["d_BMI"] = w13.loc[ortak, "BMI_ORT"] - w80.loc[ortak, "BMI_ORT"]
    d["d_S"] = w13.loc[ortak, "SIGMA_LN"] - w80.loc[ortak, "SIGMA_LN"]
    d["BMI_1980"] = w80.loc[ortak, "BMI_ORT"]
    d["lnGDP_1980"] = np.log(b80.loc[ortak, "GDP_PC"])
    d["d_lnGDP"] = np.log(b13.loc[ortak, "GDP_PC"]) - d.lnGDP_1980
    d["KENT_1980"] = b80.loc[ortak, "KENT_PCT"]
    d["d_KENT"] = b13.loc[ortak, "KENT_PCT"] - d.KENT_1980
    d = d.dropna()
    print(f"\nÜlke (FAO ∩ WHO ∩ WB, 1980 & 2013 tam): {len(d)}")

    for hedef, ad in (("d_BMI", "ΔBMI"), ("d_S", "Δσ")):
        print(f"\n{'=' * 78}\n{ad} — çok değişkenli (standardize β*, HC1)\n{'=' * 78}")
        for etiket, X in (("gıda yalnız", ["d_" + k for k in kalem] + ["BMI_1980"]),
                          ("+ gelişmişlik", ["d_" + k for k in kalem] + ["BMI_1980", "lnGDP_1980", "d_lnGDP", "KENT_1980", "d_KENT"]),
                          ("gelişmişlik yalnız", ["BMI_1980", "lnGDP_1980", "d_lnGDP", "KENT_1980", "d_KENT"])):
            Z = (d[X] - d[X].mean()) / d[X].std(); yz = (d[hedef] - d[hedef].mean()) / d[hedef].std()
            m = sm.OLS(yz, sm.add_constant(Z)).fit(cov_type="HC1")
            print(f"  [{etiket}]  R² = {m.rsquared:.3f}")
            for k in X:
                yild = "***" if m.pvalues[k] < 0.001 else "**" if m.pvalues[k] < 0.01 else "*" if m.pvalues[k] < 0.05 else ""
                print(f"     {k:28s} {m.params[k]:+.3f}  p={m.pvalues[k]:.3f} {yild}")
    d.to_csv(nh.CIKTI / "va04f_gdp_kontrol.csv", encoding="utf-8")


if __name__ == "__main__":
    main()
