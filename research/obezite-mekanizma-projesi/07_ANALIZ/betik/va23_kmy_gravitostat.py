"""
VA-23 · KEMİK MİNERAL YOĞUNLUĞU × VÜCUT YÜKÜ (H33 GRAVİTOSTAT)
Birleşik NHANES 2005-2020

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Aynı vücut ağırlığına (yüke) sahip bireylerde, femur boynu kemik mineral
  yoğunluğu (DXXNKBMD) zaman içinde azalmış mıdır? (H33 Gravitostat 
  sensör zayıflaması).

MANTIK
  Gravitostat (H33), osteositlerin vücut ağırlığının yarattığı mekanik gerilimi
  algılayarak iştahı ve vücut ağırlığını kontrol ettiği bir negatif geri besleme
  sistemidir. Eğer sedanterleşme nedeniyle günlük hareket/adım sayısı azaldıysa,
  aynı vücut ağırlığı kemiklere daha az yük (strain) bindirir. Bu, kemik mineral
  yoğunluğunun azalmasıyla yansıtılır. Gravitostat sensörü zayıfladığında,
  aynı tokluk/fren sinyalini üretmek için daha yüksek bir vücut ağırlığına 
  ihtiyaç duyulur (obeziteye yol açan set-point kayması). 

BİRİNCİL SONLANIM (tek)
  - DXXNKBMD ~ YIL10 + KILO + YAS + KADIN
  - WLS (Weights: W_MEC), cluster robust SE.
  (Yıl10 katsayısı test edilecek)

İKİNCİL
  - BMI ile etkileşim (Daha ağır bireylerde bu zayıflama daha mı belirgin?)

YORUM KURALI
  - YIL10 katsayısı negatif ve anlamlı (p < 0.01) ise: H33 Z1 kapısından GEÇER
    (aynı kiloya sahip bireylerin kemikleri daha az yük alıyor/zayıflıyor).
  - Anlamlı değilse veya pozitifse: H33 Z1 kapısında ELENİR.

SINIRLAMALAR
  1. DXX (DXA) cihazları zaman içinde kalibrasyon kaymaları yaşamış olabilir.
     (Daha önceki analizlerde DXA bölgesel yağ oranlarında analizör çağı 
     artefaktı görülmüştü). Ancak Femur KMY genellikle referans cihazlarla
     çapraz kalibre edilir.
  2. KMY, yükün (strain) mükemmel bir vekili değildir; kemik mimarisi ve 
     kas çekme kuvvetleri de etkilidir.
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
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "DXXNKBMD"]]
    df = vt.merge(vucut, on="SEQN", how="inner")
    
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.KILO.notna() & (df.KILO > 0)]
    df = df[df.BMI.notna() & (df.BMI > 0)]
    df = df[df.DXXNKBMD.notna() & (df.DXXNKBMD > 0)]
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    
    # 2005-2006'ya göre normalize edelim
    df["YIL10"] = (df.ORTA_NOKTA - 2005.5) / 10.0
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
        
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
    print("VA-23: KMY × VÜCUT YÜKÜ (H33 GRAVİTOSTAT)")
    print("=" * 78)
    df = hazirla()
    
    m1, n1 = model_wls(df, "DXXNKBMD", ["KILO", "YAS", "KADIN", "YIL10"])
    print(f"\nBİRİNCİL SONLANIM: Femur KMY ~ Yıl + Kilo + Yaş + Cinsiyet (n={n1:,})")
    print("-" * 78)
    b = m1.params["YIL10"]
    p = m1.pvalues["YIL10"]
    ort_kmy = df["DXXNKBMD"].mean()
    print(f"  Ortalama KMY  : {ort_kmy:.3f} g/cm2")
    print(f"  Yıl Katsayısı : {b:+.4f} g/cm2 (p={p:.4e}) -> Ortalama KMY'nin %+4.2f%%'si / 10 yıl" % ((b / ort_kmy) * 100))
    print(m1.summary().tables[1])
    
    # BMI kontrolü (Kilo yerine BMI ile, çünkü boy uzunluğu KMY'yi etkiler)
    m2, n2 = model_wls(df, "DXXNKBMD", ["BMI", "YAS", "KADIN", "YIL10"])
    print(f"\nALTERNATİF MODEL: Femur KMY ~ Yıl + BMI + Yaş + Cinsiyet (n={n2:,})")
    print("-" * 78)
    print(m2.summary().tables[1])

    # ------------------------------------------------------------------ #
    # EK — eGFR KONTROLLÜ TEST (2026-09-26, "Büyük Sentez" öncesi zorunlu,
    # bkz. DUZELTME-2026-09-25.md §A.1). ÖNGÖRÜ (K13): popülasyonun ortalama
    # böbrek fonksiyonu döngüler arasında sistematik kaymışsa (yaşlanan
    # popülasyon yapısı, VA-23'ün kendi §32 uyarısı), bu seküler KMY eğilimini
    # kısmen açıklayabilir. eGFR eklenince YIL10 katsayısının küçülüp
    # anlamlı kalmasını bekliyorum (yaş zaten modelde olduğu için etkisi
    # sınırlı olmalı).
    # ------------------------------------------------------------------ #
    if "KREATININ" in df.columns:
        def egfr_ckdepi2021(scr, yas, kadin):
            k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
            mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
            return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)
        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
        m3, n3 = model_wls(df, "DXXNKBMD", ["KILO", "EGFR", "YAS", "KADIN", "YIL10"])
        print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (Büyük Sentez öncesi zorunlu, n={n3:,})\n{'=' * 78}")
        print(m3.summary().tables[1])

if __name__ == "__main__":
    main()
