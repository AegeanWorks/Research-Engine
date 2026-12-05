"""
VA-16b · GRAVİTOSTAT DOYGUNLUĞU (Sensörün Kilitlenmesi)
Birleşik NHANES (DXA) Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Gravitostat (Kemik Yük Sensörü) obeziteyi durdurmak için vücut ağırlığını 
  algılar. Ancak çok yüksek BMI seviyelerine çıkıldığında, osteositlerin (kemik
  hücrelerinin) algılayabileceği maksimum mekanik stres kapasitesine ulaşılıp
  "sensör doygunluğa" ulaşıyor mu? Yani BMI artmaya devam ederken Kemik Mineral 
  Yoğunluğu (KMY) artışı duruyor veya yavaşlıyor mu?

MANTIK
  Eğer kemik sensörü kapasitesini doldurursa (doygunluk), beyne giden "çok 
  ağırlaştık, yağ yak" sinyali (LCN2 vb. üzerinden) bir noktadan sonra hiç
  artmaz. Vücut bu eşikten sonra körleşir ve ölümcül süper-obezite başlar.
  Bunu test etmek için BMI ile Femur Boynu KMY (DXXNKBMD) arasındaki ilişkinin 
  doğrusal (Linear) değil, ters U (Quadratic) şeklinde olduğunu göstermeliyiz.

BİRİNCİL SONLANIM
  - DXXNKBMD ~ BMI + BMI_KARE + YAS + KADIN
  - BMI_KARE (BMI^2) katsayısının negatif ve istatistiksel olarak anlamlı 
    olması test edilecektir.
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh
import matplotlib.pyplot as plt

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

def main():
    print("=" * 78)
    print("VA-16b: GRAVİTOSTAT DOYGUNLUĞU (Kemik Sensörü Kilitlenmesi)")
    print("=" * 78)
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    
    # Femur Boynu KMY (DXXNKBMD)
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "DXXNKBMD"]]
    df = vt.merge(vucut, on="SEQN", how="inner")
    
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # BMI Karesini oluştur
    df["BMI_KARE"] = df["BMI"] ** 2
    
    sub = df[["DXXNKBMD", "BMI", "BMI_KARE", "YAS", "KADIN", "W_MEC", "KUME"]].dropna()
    print(f"\nÖrneklem büyüklüğü: {len(sub):,}")
    
    # Doğrusal Model
    X_lin = sm.add_constant(sub[["BMI", "YAS", "KADIN"]])
    m_lin = sm.WLS(sub["DXXNKBMD"].values, X_lin, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    # Kuadratik (Karesel) Model
    X_quad = sm.add_constant(sub[["BMI", "BMI_KARE", "YAS", "KADIN"]])
    m_quad = sm.WLS(sub["DXXNKBMD"].values, X_quad, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 1: Doğrusal (Linear) Gravitostat Tepkisi")
    print("-" * 78)
    print(m_lin.summary().tables[1])
    
    print("\nMODEL 2: Kuadratik (Doygunluk/Kilitlenme) Gravitostat Tepkisi")
    print("-" * 78)
    print(m_quad.summary().tables[1])
    
    # Tepe noktasını (Saturation Point) hesapla: -b / 2a
    coef_bmi = m_quad.params["BMI"] if "BMI" in m_quad.params else m_quad.params[1]
    coef_bmi2 = m_quad.params["BMI_KARE"] if "BMI_KARE" in m_quad.params else m_quad.params[2]
    
    if coef_bmi2 < 0:
        tepe = -coef_bmi / (2 * coef_bmi2)
        print(f"\n=> GRAVİTOSTAT DOYGUNLUK NOKTASI (Tepe Noktası): BMI = {tepe:.1f}")
        print("   Bu noktanın ötesinde, kemikler ağırlığı algılamayı bırakır (sensör körleşir).")
    else:
        print("\n=> DOYGUNLUK YOK: Sensör doğrusal olarak çalışmaya devam ediyor.")

    print(f"\n{'=' * 78}\nEK — EKSTRAPOLASYON ARALIĞI KONTROLÜ (2026-09-26, bkz.")
    print("DUZELTME-2026-09-25.md §B/§C.1: tepe noktası dağılımın en seyrek ucunda")
    print(f"mı, güvenilir mi?)\n{'=' * 78}")
    bmi = sub["BMI"]
    n_toplam = len(bmi)
    for p in [50, 90, 95, 99, 99.5]:
        print(f"  BMI %{p} persentil: {np.percentile(bmi, p):.1f}")
    print(f"  BMI maksimum (bu DXA örnekleminde): {bmi.max():.1f}")
    if coef_bmi2 < 0:
        pencere = sub[(bmi >= tepe - 3) & (bmi <= tepe + 3)]
        n_pencere = len(pencere)
        oran_ustunde = (bmi >= tepe).mean() * 100
        print(f"\n  Tepe noktası (BMI={tepe:.1f}) ±3 birim penceresinde gözlem sayısı: {n_pencere:,} ({n_pencere/n_toplam*100:.2f}% of n={n_toplam:,})")
        print(f"  Örneklemin BMI>={tepe:.1f} olan kısmı: %{oran_ustunde:.2f}")
        print("  YORUM: Tepe noktası, DXA cihazının kendi ağırlık limiti nedeniyle zaten")
        print("  örneklem dışı bırakılan en ağır bireylerin olduğu bölgede (bkz. VA-22 §4)")
        print("  ve bu penceredeki gözlem sayısı azsa, kuadratik katsayı buraya kadar")
        print("  güvenilir şekilde ekstrapole edilemez — tepe noktası 'kemik sensörünün")
        print("  fiziksel kilitlenme eşiği' olarak DEĞİL, yalnızca 'gözlenen veri aralığında")
        print("  eğrinin yavaşladığı yön' olarak yorumlanmalıdır.")

if __name__ == "__main__":
    main()
