import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh
import patsy

def main():
    BIRLESIK = nh.KOK / "veri" / "birlesik"
    GENIS = nh.KOK / "veri" / "genis"
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    diyet = pd.read_parquet(GENIS / "diyet.parquet")[["SEQN", "DR1TKCAL", "DR1TCARB", "DR1TSUGR"]]
    vt = vt.merge(diyet, on="SEQN", how="left")
    
    # Gerekli verileri filtrele
    df = vt[(vt.YAS >= 20) & (vt.GEBE != 1) & vt.BMI.notna() & vt.DR1TKCAL.notna() & (vt.DR1TKCAL > 500) & (vt.DR1TKCAL < 6000)].copy()
    
    # Karaciğer Yağlanması (CAP) ve GGT (Redüktif Stres) verisi
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # PCT_CARB hesapla
    df["PCT_CARB"] = (df.DR1TCARB * 4) / df.DR1TKCAL * 100
    df["PCT_SUGR"] = (df.DR1TSUGR * 4) / df.DR1TKCAL * 100
    
    # Log GGT (Redüktif Stres vekili)
    df["LOG_GGT"] = np.log(df.GGT.replace(0, np.nan))
    
    print("==============================================================================")
    print("VA-36: KARBONHİDRAT VE ŞEKER SADECE 'BOZUK' (REDÜKTİF STRESLİ) KİŞİLERİ Mİ ETKİLER?")
    print("==============================================================================")
    
    # TEST 1: Obezite (BMI) Üzerindeki Etkileşim
    d = df.dropna(subset=["BMI", "PCT_CARB", "LOG_GGT", "YAS", "KADIN", "DR1TKCAL", "W_MEC"]).copy()
    d["CARB_x_GGT"] = d["PCT_CARB"] * d["LOG_GGT"]
    print(f"\nTEST 1: BMI ~ %Karbonhidrat + LOG(GGT) + (%Karbonhidrat * LOG(GGT)) (n={len(d)})")
    
    X = sm.add_constant(d[["PCT_CARB", "LOG_GGT", "CARB_x_GGT", "DR1TKCAL", "YAS", "KADIN"]])
    m = sm.WLS(d.BMI, X, weights=d.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    print(m.summary().tables[1])
    
    # TEST 2: Karaciğer Yağlanması (CAP) Üzerindeki Etkileşim
    if "CAP_SKORU" in df.columns:
        d2 = df.dropna(subset=["CAP_SKORU", "PCT_SUGR", "LOG_GGT", "YAS", "KADIN", "DR1TKCAL", "BMI", "W_MEC"]).copy()
        d2["SUGR_x_GGT"] = d2["PCT_SUGR"] * d2["LOG_GGT"]
        print(f"\nTEST 2: CAP(Karaciğer Yağı) ~ %Şeker + LOG(GGT) + (%Şeker * LOG(GGT)) (n={len(d2)})")
        
        X2 = sm.add_constant(d2[["PCT_SUGR", "LOG_GGT", "SUGR_x_GGT", "DR1TKCAL", "BMI", "YAS", "KADIN"]])
        m2 = sm.WLS(d2.CAP_SKORU, X2, weights=d2.W_MEC).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d2.KUME)[0]})
        print(m2.summary().tables[1])
    else:
        print("\nCAP skoru bulunamadı.")
        
    print("\nSONUÇ:")
    print("Eğer Karbonhidratın ana etkisi Negatif/Nötr çıkıp, CARB_x_GGT (etkileşim) Pozitif çıkarsa:")
    print("Bu, karbonhidratın NORMAL insanlarda obezite yapmadığını, ancak Redüktif Stresi yüksek ('BOZUK') insanlarda zorla yağa dönüştüğünü kanıtlar!")

if __name__ == '__main__':
    main()
