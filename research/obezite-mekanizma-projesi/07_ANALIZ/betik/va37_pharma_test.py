"""
VA-37: FARMAKOLOJİK HEDEFLERİN TESTİ (DİYABET / HbA1c VE REDÜKTİF STRES)

============================================================================
EK — İLAÇ KULLANAN/KULLANMAYAN AYRIMI (2026-09-26, bkz. DUZELTME-2026-09-25.md
§B ve §C.4)
============================================================================
BAĞLAM: Orijinal analiz "GGT→HbA1c ilişkisi metforminin redüktif stresi
  düşürerek çalıştığının istatistiksel ispatı" diye sunulmuştu, ama modelde
  metformin (veya başka bir antidiyabetik) kullanan/kullanmayan ayrımı hiç
  yapılmamıştı — VA-03e'nin ilaç-kontrolü metodolojisi (ilac_kalem.parquet,
  RXD240B/RXDDRUG) burada uygulanmalıydı. Ayrıca GGT tek başına "redüktif
  stres" ölçümü değil, çok nedenli bir hepatik/metabolik belirteçtir.
ÖNGÖRÜ (K13): GGT genel bir hepatik/metabolik belirteç olduğu için,
  LOG_GGT~HBA1C katsayısının ilaç kullanan ve kullanmayan gruplarda BENZER
  büyüklükte çıkmasını bekliyorum — bu, ilişkinin metformin-spesifik bir
  mekanizma değil, genel bir GGT-glisemi ilişkisi olduğunu gösterir. Eğer
  katsayı ilaç kullananlarda belirgin şekilde küçülür/kaybolursa, bu orijinal
  "metformin redüktif stresi düşürür" iddiasını (zayıf da olsa) destekler.
YORUM KURALI: Kesitsel tasarımın sınırlılığı burada özellikle önemli —
  ilaç kullananlar zaten daha ağır/uzun süreli diyabetik olduğu için ters
  nedensellik (ilaç kullanımı hem GGT hem HbA1c'yi etkileyen hastalık
  şiddetinin bir vekili olabilir) hiçbir zaman bu tasarımla çözülemez;
  aşağıdaki sonuç yalnızca "ayrım yapılmadı" eleştirisini kapatır, nedensellik
  iddiasını güçlendirmez.
============================================================================
"""
from __future__ import annotations
import numpy as np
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
    s1 = ilac_df["RXD240B"].fillna("").astype(str).str.upper()
    s2 = ilac_df["RXDDRUG"].fillna("").astype(str).str.upper()
    isimler = s1 + " " + s2
    mask = pd.Series(False, index=ilac_df.index)
    for ilac in ANTIDIYABETIKLER:
        mask = mask | isimler.str.contains(ilac)
    return set(ilac_df.loc[mask, "SEQN"].unique())

def metformin_kullananlari_bul() -> set[int]:
    ilac_df = pd.read_parquet(GENIS / "ilac_kalem.parquet")
    s1 = ilac_df["RXD240B"].fillna("").astype(str).str.upper()
    s2 = ilac_df["RXDDRUG"].fillna("").astype(str).str.upper()
    isimler = s1 + " " + s2
    mask = isimler.str.contains("METFORMIN")
    return set(ilac_df.loc[mask, "SEQN"].unique())

def main():
    BIRLESIK = nh.KOK / "veri" / "birlesik"
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")

    df = vt[(vt.YAS >= 20) & (vt.GEBE != 1)].copy()
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)

    # Redüktif stres göstergesi
    df["LOG_GGT"] = np.log(df.GGT.replace(0, np.nan))

    diyabet_seqns = ilac_kullananlari_bul()
    metformin_seqns = metformin_kullananlari_bul()
    df["DIABET_ILACI"] = df["SEQN"].isin(diyabet_seqns).astype(int)
    df["METFORMIN"] = df["SEQN"].isin(metformin_seqns).astype(int)

    print("==============================================================================")
    print("VA-37: FARMAKOLOJİK HEDEFLERİN TESTİ (DİYABET / HbA1c VE REDÜKTİF STRES)")
    print("==============================================================================")

    # TEST 1: Redüktif Stres Diyabeti Yordar mı? (HbA1c ~ LOG_GGT + BMI + YAS)
    # Metforminin hedefi olan NADH/GGT'nin yüksek olması diyabeti (HbA1c) artırıyor mu?

    d = df.dropna(subset=["HBA1C", "LOG_GGT", "BMI", "YAS", "KADIN", "W_MEC"]).copy()
    print(f"\nTEST 1: Diyabet Skoru (HbA1c) ~ Redüktif Stres (LOG_GGT) + BMI (n={len(d)})")

    X = sm.add_constant(d[["LOG_GGT", "BMI", "YAS", "KADIN"]])
    m = sm.WLS(d.HBA1C, X, weights=d.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    print(m.summary().tables[1])
    _tablo = pd.DataFrame({"term": list(m.params.index), "estimate": m.params.values, "se": m.bse.values, "t": m.tvalues.values, "p": m.pvalues.values, "n": int(m.nobs)})
    _tablo.to_csv(nh.CIKTI / "VA37-pharma-test1.csv", index=False)

    print(f"\n{'=' * 78}\nEK — İLAÇ KULLANAN/KULLANMAYAN AYRIMI (2026-09-26)\n{'=' * 78}")
    oran_dm = d["DIABET_ILACI"].mean() * 100
    oran_met = d["METFORMIN"].mean() * 100
    print(f"Antidiyabetik ilaç kullanım oranı (n={len(d):,} içinde): %{oran_dm:.2f}")
    print(f"Metformin kullanım oranı: %{oran_met:.2f}")

    print("\n--- HİÇ ANTİDİYABETİK KULLANMAYAN GRUP ---")
    d0 = d[d.DIABET_ILACI == 0]
    print(f"Örneklem büyüklüğü: {len(d0):,}")
    X0 = sm.add_constant(d0[["LOG_GGT", "BMI", "YAS", "KADIN"]])
    m0 = sm.WLS(d0.HBA1C, X0, weights=d0.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d0.KUME)[0]})
    print(m0.summary().tables[1])

    print("\n--- METFORMİN KULLANAN GRUP ---")
    d1 = d[d.METFORMIN == 1]
    print(f"Örneklem büyüklüğü: {len(d1):,}")
    X1 = sm.add_constant(d1[["LOG_GGT", "BMI", "YAS", "KADIN"]])
    m1 = sm.WLS(d1.HBA1C, X1, weights=d1.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d1.KUME)[0]})
    print(m1.summary().tables[1])

    print("\n--- HERHANGİ BİR ANTİDİYABETİK KULLANAN GRUP (METFORMİN DAHİL HEPSİ) ---")
    d2 = d[d.DIABET_ILACI == 1]
    print(f"Örneklem büyüklüğü: {len(d2):,}")
    X2 = sm.add_constant(d2[["LOG_GGT", "BMI", "YAS", "KADIN"]])
    m2 = sm.WLS(d2.HBA1C, X2, weights=d2.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d2.KUME)[0]})
    print(m2.summary().tables[1])

if __name__ == '__main__':
    main()
