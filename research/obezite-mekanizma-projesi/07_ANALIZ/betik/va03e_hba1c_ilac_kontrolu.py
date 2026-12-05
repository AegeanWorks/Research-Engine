"""
VA-03e · HBA1C SEKÜLER ARTIŞININ ANTİDİYABETİK İLAÇ KONTROLÜ
Birleşik NHANES 1999-2018 Verisi (10 Döngü) Üzerinden

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  VA-05 analizinde aynı BMI seviyesindeki bir insanın her 10 yılda bir 
  HbA1c'sinin +0.12 arttığı bulunmuştu (Popülasyon daha diyabetik oluyor).
  Ancak zaman içinde diyabet ilaçlarının (metformin, insülin vb.) kullanımı
  da dramatik şekilde arttı. Eğer ilaçlar HbA1c'yi düşürüyorsa, ilaç kullananları
  dışladığımızda doğal (biyolojik) HbA1c seküler artışı (YIL10 katsayısı)
  daha mı şiddetli çıkacaktır?

MANTIK
  İlaç kullanımı HbA1c'yi yapay olarak aşağı basar. Zamanla daha çok kişi 
  ilaç kullandığı için, seküler artış (zaman katsayısı) aslında "ilaçların 
  maskelediği" kadarıyla eksik hesaplanmıştır. İlaç kullanmayanlarda zaman
  katsayısının (YIL10) DAHA YÜKSEK çıkması beklenir.

BİRİNCİL SONLANIM
  - İlaç kullanmayan grupta (DIABET_ILACI == 0):
    HbA1c ~ BMI + Yaş + Kadın + Siyah + YIL10
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - İlaçsız grupta YIL10 katsayısı VA-05'tekinden (ör. +0.12) DAHA YÜKSEK
    veya pozitif anlamlı çıkarsa: Seküler metabolik bozulma, modern ilaçların 
    maskelediğinden çok daha şiddetlidir. Obeziteden bağımsız HbA1c artışı
    kesinleşir.
============================================================================
"""
from __future__ import annotations
import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

ANTIDIYABETIKLER = [
    "METFORMIN", "INSULIN", "GLIPIZIDE", "GLYBURIDE", "GLIMEPIRIDE", 
    "PIOGLITAZONE", "ROSIGLITAZONE", "SITAGLIPTIN", "LIRAGLUTIDE", 
    "EMPAGLIFLOZIN", "DAPAGLIFLOZIN", "CANAGLIFLOZIN", "DULAGLUTIDE", 
    "SEMAGLUTIDE", "REPAGLINIDE", "NATEGLINIDE", "ACARBOSE", 
    "TOLBUTAMIDE", "CHLORPROPAMIDE", "EXENATIDE", "SAXAGLIPTIN", 
    "LINAGLIPTIN", "ALOGLIPTIN"
]

def ilac_kullananlari_bul() -> set[int]:
    ilac_df = pd.read_parquet(GENIS / "ilac_kalem.parquet")
    
    # RXD240B (1999-2006) ve RXDDRUG (2007+)
    s1 = ilac_df["RXD240B"].fillna("").astype(str).str.upper()
    s2 = ilac_df["RXDDRUG"].fillna("").astype(str).str.upper()
    
    isimler = s1 + " " + s2
    
    # Antidiyabetik kelimelerinden herhangi birini içerenleri bul
    mask = pd.Series(False, index=ilac_df.index)
    for ilac in ANTIDIYABETIKLER:
        mask = mask | isimler.str.contains(ilac)
        
    kullanan_seqn = ilac_df.loc[mask, "SEQN"].unique()
    return set(kullanan_seqn)

def main():
    print("=" * 78)
    print("VA-03e: HBA1C SEKÜLER ARTIŞI İLAÇ KONTROLÜ")
    print("=" * 78)
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    
    # 1999-2018 Arası Kanonik Veri Seti
    vt["YIL"] = vt.DONGU.str[:4].astype(int)
    df = vt[vt.KANONIK_SERI & (vt.YIL <= 2018)].copy()
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    
    diyabet_seqns = ilac_kullananlari_bul()
    df["DIABET_ILACI"] = df["SEQN"].isin(diyabet_seqns).astype(int)
    
    # YIL10 = 10 yıllık değişim (Merkez 1999=0, 2009=1 vb.)
    df["YIL10"] = (df.YIL - 1999) / 10.0
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    cols = df.columns
    df["SIYAH"] = (df.RIDRETH1 == 4).astype(float) if "RIDRETH1" in cols else 0.0
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # İlaç Kullananlar vs Kullanmayanlar Dağılımı
    oran = df["DIABET_ILACI"].mean() * 100
    print(f"Toplam popülasyonda antidiyabetik kullanım oranı: %{oran:.2f}")
    
    # Tüm Popülasyon (Karşılaştırma için)
    print("\n--- TÜM POPÜLASYON (İLAÇ KULLANANLAR DAHİL) ---")
    sub_all = df[["HBA1C", "BMI", "YIL10", "YAS", "KADIN", "SIYAH", "W_MEC", "KUME"]].dropna()
    X_all = sm.add_constant(sub_all[["BMI", "YIL10", "YAS", "KADIN", "SIYAH"]])
    m_all = sm.WLS(sub_all["HBA1C"].values, X_all, weights=sub_all["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub_all.KUME)[0]}
    )
    print(m_all.summary().tables[1])

    print("\n--- İLAÇ KULLANMAYAN GRUP (DOĞAL BİYOLOJİK TREND) ---")
    sub = df[df.DIABET_ILACI == 0][["HBA1C", "BMI", "YIL10", "YAS", "KADIN", "SIYAH", "W_MEC", "KUME"]].dropna()
    print(f"Örneklem büyüklüğü: {len(sub):,}")
    
    X_cols = ["BMI", "YIL10", "YAS", "KADIN", "SIYAH"]
    X = sm.add_constant(sub[X_cols])
    
    m = sm.WLS(sub["HBA1C"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    print("-" * 78)
    print(m.summary().tables[1])

if __name__ == "__main__":
    main()
