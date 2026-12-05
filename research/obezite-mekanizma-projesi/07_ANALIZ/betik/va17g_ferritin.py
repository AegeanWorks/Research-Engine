"""
VA-17g · FERRİTİN × BMI DOZ-YANIT (H35 - DEMİR YÜKÜ)
Birleşik NHANES 1999-2023

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Vücut demir yükü (ferritin) ile BMI arasında pozitif bir doz-yanıt ilişkisi
  var mı? (H35 - demir zenginleştirmesi / demir yükü hipotezi).

MANTIK
  Eğer niasin zenginleştirmesine eşlik eden demir zenginleştirmesi (veya
  başka bir yolla artan demir yükü) adipozite sürücüsü ise, biyobelirteci
  olan ferritin ile BMI arasında güçlü, pürüzsüz bir doz-yanıt ilişkisi (Z4)
  beklenir. Ayrıca, ferritin seviyesinde 1999-2023 arası artış (Z1) beklenir.

BİRİNCİL SONLANIM (tek)
  - BMI ~ log(Ferritin) + Yaş + Cinsiyet + Döngü
  - WLS (Weights: W_MEC), cluster robust SE.
  (Ferritin dağılımı sağa çarpık olduğundan log(Ferritin) kullanılır)

İKİNCİL
  - Ferritin seküler trendi: log(Ferritin) ~ Yıl + Yaş + Cinsiyet + BMI
  - İnflamasyon (CRP) düzeltmeli doz-yanıt (çünkü ferritin akut faz reaktanıdır)

YORUM KURALI
  - log(Ferritin) katsayısı pozitif ve anlamlı (p < 0.01) ise: H35 Z4 kapısını GEÇER.
  - Anlamlı değilse veya ters yönlüyse: H35 Z4 kapısında ELENİR.

SINIRLAMALAR
  1. Ferritin aynı zamanda bir akut faz reaktanıdır (inflamasyonla artar).
     Obezitedeki düşük dereceli inflamasyon (CRP artışı), demir bağımsız olarak
     ferritini artırabilir (ters nedensellik / confounding). Bunu ayırmak için
     CRP düzeltmesi model 2'de eklenecektir.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

def hazirla() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    endo = pd.read_parquet(GENIS / "endokrin.parquet")[["SEQN", "LBXFER"]]
    df = vt.merge(endo, on="SEQN", how="inner")
    
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & (df.BMI < 100)]
    df = df[df.LBXFER.notna() & (df.LBXFER > 0)]
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    
    df["LOG_FER"] = np.log(df.LBXFER)
    df["YIL10"] = (df.ORTA_NOKTA - 1999.5) / 10.0
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    if "CRP_MGL" in df.columns:
        valid_crp = df.CRP_MGL.notna() & (df.CRP_MGL > 0)
        df.loc[valid_crp, "LOG_CRP"] = np.log(df.loc[valid_crp, "CRP_MGL"])
    else:
        df["LOG_CRP"] = np.nan
        
    print(f"Örneklem büyüklüğü: {len(df):,}")
    return df

def model_wls(df: pd.DataFrame, y: str, x_cols: list[str], weight_col: str = "W_MEC"):
    sub = df[[y, weight_col, "KUME"] + x_cols].dropna()
    X = sm.add_constant(sub[x_cols])
    y_vals = sub[y].values
    w_vals = sub[weight_col].values
    
    m = sm.WLS(y_vals, X, weights=w_vals).fit(cov_type="cluster", 
                                             cov_kwds={"groups": pd.factorize(sub.KUME)[0]})
    return m, len(sub)

def main():
    print("=" * 78)
    print("VA-17g: FERRİTİN × BMI DOZ-YANIT (H35)")
    print("=" * 78)
    df = hazirla()
    
    m1, n1 = model_wls(df, "BMI", ["LOG_FER", "YAS", "KADIN", "YIL10"])
    print(f"\nBİRİNCİL SONLANIM: BMI ~ log(Ferritin)  (n={n1:,})")
    print("-" * 78)
    b = m1.params["LOG_FER"]
    p = m1.pvalues["LOG_FER"]
    print(f"  log(Ferritin) Katsayısı : {b:+.4f} (p={p:.4e})")
    print(m1.summary().tables[1])
    
    if df.LOG_CRP.notna().sum() > 0:
        m2, n2 = model_wls(df, "BMI", ["LOG_FER", "LOG_CRP", "YAS", "KADIN", "YIL10"])
        print(f"\nMODEL 2: İnflamasyon (CRP) Düzeltmeli Doz-Yanıt (n={n2:,})")
        print("-" * 78)
        b2 = m2.params["LOG_FER"]
        p2 = m2.pvalues["LOG_FER"]
        b_crp = m2.params["LOG_CRP"]
        p_crp = m2.pvalues["LOG_CRP"]
        print(f"  log(Ferritin) Katsayısı : {b2:+.4f} (p={p2:.4e})")
        print(f"  log(CRP) Katsayısı      : {b_crp:+.4f} (p={p_crp:.4e})")
        print(m2.summary().tables[1])
        
    m3, n3 = model_wls(df, "LOG_FER", ["BMI", "YAS", "KADIN", "YIL10"])
    print(f"\nMODEL 3: Sabit BMI'de Seküler Trend (log(Ferritin) ~ YIL10) (n={n3:,})")
    print("-" * 78)
    b3 = m3.params["YIL10"]
    p3 = m3.pvalues["YIL10"]
    etki = (np.exp(b3) - 1) * 100
    print(f"  Yıl Katsayısı : {b3:+.4f} (p={p3:.4e}) -> %+4.1f%% / 10 yıl" % etki)
    print(m3.summary().tables[1])

if __name__ == "__main__":
    main()
