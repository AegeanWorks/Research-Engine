"""
VA-38: TİROİD, REDÜKTİF STRES, OSMOLALİTE VE VİSSERAL YAĞ (DEV SENTEZ)

============================================================================
DÜZELTME (2026-09-26): Bu betik daha önce hiç çalışmıyordu (LBXSNASI ana
birleşik veri setinde yok — KeyError) ve bu yüzden hiç raporlanmamıştı
(bkz. INDEX §6n, "yetim betikler"). Düzeltme: va25/va27'deki gibi
BIOPRO_*.xpt dosyalarından ayrıca sodyum çekildi; eGFR (zaten birleşik
veri setinde bulunan KREATININ üzerinden) kontrolü eklendi, çünkü bu da
bir "sodyum/osmolalite → X" testi ve DUZELTME-2026-09-25 §A.1 deseni
burada da geçerli.
ÖNGÖRÜ (K13): VA-35'te (n=3.115) sodyum→Serbest T3 ilişkisi zaten anlamsız
  çıkmıştı (p=0.171, doğru yönde ama zayıf). Burada TEST 1'in (deiyodinaz
  aktivitesi ~ GGT + sodyum) de benzer şekilde zayıf/anlamsız çıkmasını
  bekliyorum — VA-35 ile aynı veri kaynağı (Tiroid Profili yalnızca
  2007-2012) ve küçük örneklem kullanıldığı için.
============================================================================
"""
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh
import pyreadstat

def biopro_sodyum_yukle(HAM) -> pd.DataFrame:
    dosyalar = ["BIOPRO_D", "BIOPRO_E", "BIOPRO_F", "BIOPRO_G", "BIOPRO_H", "BIOPRO_I", "BIOPRO_J", "P_BIOPRO"]
    parcalar = []
    for d in dosyalar:
        hedef = HAM / f"{d}.xpt"
        if not hedef.exists():
            continue
        try:
            df, _ = pyreadstat.read_xport(str(hedef))
        # hygiene: allow optional file: a missing cycle is expected
        except Exception:
            continue
        df.columns = [c.upper() for c in df.columns]
        if "LBXSNASI" in df.columns:
            parcalar.append(df[["SEQN", "LBXSNASI"]])
    if not parcalar:
        return pd.DataFrame(columns=["SEQN", "LBXSNASI"])
    return pd.concat(parcalar, ignore_index=True).drop_duplicates("SEQN")

def egfr_ckdepi2021(scr, yas, kadin):
    k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
    mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
    return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)

def main():
    BIRLESIK = nh.KOK / "veri" / "birlesik"
    GENIS = nh.KOK / "veri" / "genis"
    HAM = nh.KOK / "veri" / "ham"

    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    endo = pd.read_parquet(GENIS / "endokrin.parquet")
    vu = pd.read_parquet(GENIS / "vucut.parquet")
    sodyum = biopro_sodyum_yukle(HAM)

    # Tiroid değişkenleri (Sadece 2007-2012 arası var)
    endo_cols = ["SEQN", "DONGU", "LBXT4F", "LBXT3F"]
    endo_sub = endo[[c for c in endo_cols if c in endo.columns]].copy()
    endo_sub["FT4"] = endo_sub.get("LBXT4F", np.nan)
    endo_sub["FT3"] = endo_sub.get("LBXT3F", np.nan)

    # DXA Vücut (Yağ) değişkenleri
    vu_cols = ["SEQN", "DONGU", "DXXVFATM", "DXXSATM"]
    vu_sub = vu[[c for c in vu_cols if c in vu.columns]].copy()

    # Birleştirme
    df = vt.merge(endo_sub[["SEQN", "DONGU", "FT4", "FT3"]], on=["SEQN", "DONGU"], how="left")
    df = df.merge(vu_sub, on=["SEQN", "DONGU"], how="left")
    df = df.merge(sodyum, on="SEQN", how="left")

    df = df[(df.YAS >= 20) & (df.GEBE != 1)].copy()
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # Redüktif stres göstergesi (GGT)
    valid_ggt = df.GGT.notna() & (df.GGT > 0)
    df.loc[valid_ggt, "LOG_GGT"] = np.log(df.loc[valid_ggt, "GGT"])
    
    # Deiyodinaz Aktivitesi
    valid_t = df.FT3.notna() & (df.FT4 > 0)
    df.loc[valid_t, "DEIYODINAZ"] = df.loc[valid_t, "FT3"] / df.loc[valid_t, "FT4"]
    
    print("==============================================================================")
    print("VA-38: TİROİD, REDÜKTİF STRES, OSMOLALİTE VE VİSSERAL YAĞ (DEV SENTEZ)")
    print("==============================================================================")
    
    # 1. Redüktif Stres ve Osmolalite Deiyodinaz'ı bozar mı?
    d1 = df.dropna(subset=["DEIYODINAZ", "LOG_GGT", "LBXSNASI", "BMI", "YAS", "KADIN", "W_MEC"]).copy()
    if len(d1) > 0:
        print(f"\nTEST 1: Deiyodinaz Aktivitesi (FT3/FT4) ~ Redüktif Stres (LOG_GGT) + Osmolalite (Na) + BMI (n={len(d1)})")
        X1 = sm.add_constant(d1[["LOG_GGT", "LBXSNASI", "BMI", "YAS", "KADIN"]])
        m1 = sm.WLS(d1.DEIYODINAZ, X1, weights=d1.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d1.KUME)[0]})
        print(m1.summary().tables[1])
        _tablo = pd.DataFrame({"term": list(m1.params.index), "estimate": m1.params.values, "se": m1.bse.values, "t": m1.tvalues.values, "p": m1.pvalues.values, "n": int(m1.nobs)})
        _tablo.to_csv(nh.CIKTI / "VA38-tiroid-test1.csv", index=False)

        if "KREATININ" in d1.columns:
            d1e = d1.dropna(subset=["KREATININ"]).copy()
            d1e["EGFR"] = egfr_ckdepi2021(d1e.KREATININ, d1e.YAS, d1e.KADIN)
            print(f"\nEK — eGFR KONTROLLÜ TEST (n={len(d1e)}):")
            X1e = sm.add_constant(d1e[["LOG_GGT", "LBXSNASI", "BMI", "EGFR", "YAS", "KADIN"]])
            m1e = sm.WLS(d1e.DEIYODINAZ, X1e, weights=d1e.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d1e.KUME)[0]})
            print(m1e.summary().tables[1])
    
    # 2. Deiyodinaz Çöküşü Visseral Yağlanmayı tetikler mi?
    if "DXXVFATM" in df.columns:
        d2 = df.dropna(subset=["DXXVFATM", "DXXSATM", "DEIYODINAZ", "BMI", "YAS", "KADIN", "W_MEC"]).copy()
        if len(d2) > 0:
            print(f"\nTEST 2: Visseral Yağ (DXXVFATM) ~ Deiyodinaz Aktivitesi (FT3/FT4) + Subkütan Yağ (DXXSATM) + BMI (n={len(d2)})")
            X2 = sm.add_constant(d2[["DEIYODINAZ", "DXXSATM", "BMI", "YAS", "KADIN"]])
            m2 = sm.WLS(d2.DXXVFATM, X2, weights=d2.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d2.KUME)[0]})
            print(m2.summary().tables[1])
            
            print(f"\nTEST 3: Subkütan Yağ (DXXSATM) ~ Deiyodinaz Aktivitesi (FT3/FT4) + BMI (n={len(d2)})")
            X3 = sm.add_constant(d2[["DEIYODINAZ", "BMI", "YAS", "KADIN"]])
            m3 = sm.WLS(d2.DXXSATM, X3, weights=d2.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d2.KUME)[0]})
            print(m3.summary().tables[1])
        else:
            print("TEST 2 için yeterli DXA ve Tiroid verisi kesişimi bulunamadı.")

if __name__ == '__main__':
    main()
