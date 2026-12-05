"""
VA-21 · ÇEVRESEL TOKSİNLER (OBEZOJEN) TARAMASI
Ftalat, BPA ve Ağır metallerin BMI ile doz-yanıt (Z4) testi
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

TOKSINLER = {
    "URXMHP": ("MEHP (Ftalat)", True),
    "URXMEP": ("MEP (Ftalat)", True),
    "URXMZP": ("MBzP (Ftalat)", True),
    "URXBPH": ("BPA", True),
    "LBXBPB": ("Kurşun (Pb)", False),
    "LBXBCD": ("Kadmiyum (Cd)", False),
    "LBXTHG": ("Cıva (Hg)", False)
}

def model(d: pd.DataFrame, y: str, kolonlar: list[str]):
    X = d[kolonlar].copy()
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    if "KADIN" in X.columns and X.KADIN.nunique() < 2:
        X = X.drop(columns=["KADIN"])
    return sm.WLS(d[y], sm.add_constant(X), weights=d.WTMEC2YR).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})

def main():
    print("=" * 78)
    print("VA-21 · ÇEVRESEL TOKSİNLERİN BMI İLE DOZ-YANIT (Z4) TESTİ")
    print("=" * 78)

    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "BMI", "YAS", "CINSIYET", "GEBE",
                                  "ETNIK", "WTMEC2YR", "TABAKA", "PSU", "KANONIK_SERI"])
    cev = pd.read_parquet(GENIS / "cevresel.parquet")
    
    # Merge datasets
    df = vt.merge(cev, on="SEQN", how="inner")
    
    # Filter
    df = df[df.KANONIK_SERI]
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1) & df.BMI.notna() & df.WTMEC2YR.notna() & (df.WTMEC2YR > 0)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)

    sonuclar = []
    print(f"\n{'Toksin':>20s} {'n':>8s} {'BMI Katsayısı (log)':>22s} {'p-değeri':>10s}")
    print("-" * 65)

    for var, (ad, idrar_mi) in TOKSINLER.items():
        if var not in df.columns:
            continue
            
        d = df.copy()
        if idrar_mi:
            # Kreatinin düzeltmesi (ug/g creatinine)
            if "URXUCR" not in d.columns:
                continue
            d = d[(d[var].notna()) & (d.URXUCR.notna()) & (d.URXUCR > 0) & (d[var] > 0)]
            d["VAL"] = d[var] * 100 / d.URXUCR
        else:
            d = d[(d[var].notna()) & (d[var] > 0)]
            d["VAL"] = d[var]

        d["LOG_VAL"] = np.log(d.VAL)
        
        # OLS w/ weights
        d_model = d[["BMI", "LOG_VAL", "YAS", "KADIN", "WTMEC2YR", "KUME", "ETNIK"]].dropna()
        if len(d_model) < 500:
            continue
            
        m = model(d_model, "BMI", ["LOG_VAL", "YAS", "KADIN"])
        b = m.params["LOG_VAL"]
        p = m.pvalues["LOG_VAL"]
        
        print(f"{ad:>20s} {len(d_model):8d} {b:+22.4f} {p:10.4f}")
        
        # Save output
        sonuclar.append({
            "Toksin": ad,
            "n": len(d_model),
            "beta": b,
            "p": p
        })

    pd.DataFrame(sonuclar).to_csv(nh.CIKTI / "va21_toksinler_bmi.csv", index=False)
    print(f"\nRapor yazıldı: {nh.CIKTI / 'va21_toksinler_bmi.csv'}")

if __name__ == "__main__":
    main()
