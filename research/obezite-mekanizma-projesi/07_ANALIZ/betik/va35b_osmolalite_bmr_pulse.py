"""
VA-35b: OSMOLALİTE, BMR ÇÖKÜŞÜ VE NABIZ (PULSE)
Birleşik NHANES 2005-2018 Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI
============================================================================

SORU
  Yüksek osmolalite Vazopressin üzerinden lipolizi kilitliyorsa, BMR çöker.
  BMR'ın klinik göstergelerinden biri istirahat nabzıdır (Pulse).
  Ancak Vazopressin aynı zamanda kan basıncını (Tansiyon) artırır.
  Tansiyon artarken nabzın düşmesi (Refleks Bradikardi veya BMR çöküşü)
  beklenir.
  Hipotez: Diyet soda tüketimi veya yüksek Sodyum, BMI'dan bağımsız olarak
  daha düşük istirahat nabzına yol açar.
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh
import pyreadstat

BIRLESIK = nh.KOK / "veri" / "birlesik"
HAM = nh.KOK / "veri" / "ham"

def main():
    print("=" * 78)
    print("VA-35b: DİYET SODA VE BMR ÇÖKÜŞÜ (NABIZ)")
    print("=" * 78)
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    
    # Diyet Soda İçenleri Alalım
    iciciler = set()
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    for harf in harfler:
        hedef = HAM / f"DR1IFF_{harf}.xpt"
        if hedef.exists():
            try:
                df, _ = pyreadstat.read_xport(str(hedef))
                df.columns = [c.upper() for c in df.columns]
                mask_kod = df["DR1IFDCD"].astype(str).str.startswith("924")
                mask_seker = df["DR1ISUGR"].fillna(0) < 1.0
                diyet = df[mask_kod & mask_seker]
                iciciler.update(diyet["SEQN"].unique())
            # hygiene: allow optional file: a missing cycle is expected
            except:
                pass
                
    vt["DIYET_SODA"] = vt["SEQN"].isin(iciciler).astype(float)
    
    parcalar_bp = []
    
    for harf in harfler:
        # Blood Pressure (BPX) for Pulse (BPXPLS)
        hedef_bp = HAM / f"BPX_{harf}.xpt"
        if hedef_bp.exists():
            try:
                df, _ = pyreadstat.read_xport(str(hedef_bp))
                df.columns = [c.upper() for c in df.columns]
                if "BPXPLS" in df.columns:
                    parcalar_bp.append(df[["SEQN", "BPXPLS"]])
            # hygiene: allow optional file: a missing cycle is expected
            except:
                pass

    if parcalar_bp:
        bpx = pd.concat(parcalar_bp, ignore_index=True).drop_duplicates("SEQN")
        vt = vt.merge(bpx, on="SEQN", how="inner")
    else:
        print("Tansiyon/Nabız verisi eksik.")
        return
        
    df = vt[(vt.YAS >= 20) & (vt.YAS <= 74) & (vt.GEBE != 1)]
    df = df.dropna(subset=["BPXPLS", "BMI", "DIYET_SODA"])
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    sub = df[["BPXPLS", "BMI", "YAS", "KADIN", "DIYET_SODA", "W_MEC", "KUME"]].copy()
    print(f"\nÖrneklem büyüklüğü: {len(sub):,}")
    
    X = sm.add_constant(sub[["DIYET_SODA", "BMI", "YAS", "KADIN"]])
    m = sm.WLS(sub["BPXPLS"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 1: Nabız (bpm) ~ Diyet Soda + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m.summary().tables[1])
    _tablo = pd.DataFrame({"term": list(m.params.index), "estimate": m.params.values, "se": m.bse.values, "t": m.tvalues.values, "p": m.pvalues.values, "n": int(m.nobs)})
    _tablo.to_csv(nh.CIKTI / "VA35B-nabiz-model1.csv", index=False)

if __name__ == "__main__":
    main()
