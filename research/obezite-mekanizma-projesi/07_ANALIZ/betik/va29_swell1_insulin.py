"""
VA-29 · OSMOLALİTE, SWELL1 (HÜCRE BÜZÜŞMESİ) VE İNSÜLİN DİRENCİ
Birleşik NHANES 2005-2018 Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Yüksek osmolalite (ör. yüksek Sodyum), hücreden dışarı su çeker ve hücreyi
  büzüştürür (Hyperosmotic shrinkage). Literatürde, adipositlerdeki SWELL1 
  (LRRC8A) hacim sensörünün, hücre şiştiğinde aktive olup insülin sinyalini 
  açtığı; hücre büzüştüğünde (veya SWELL1 kapatıldığında) ise insülin direnci
  yarattığı bilinmektedir.
  Epidemiyolojik olarak, osmolalitesi / sodyumu yüksek olan kişilerin 
  (hücreleri daha büzüşük olanların), obezitelerinden (BMI) bağımsız olarak 
  daha yüksek İnsülin Direncine (Açlık İnsülini) sahip olmasını bekleriz.

BİRİNCİL SONLANIM
  - Açlık İnsülini (LBXIN) ~ Sodyum(Tonisite) + BMI + YAS + KADIN
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - Sodyum katsayısı pozitif ve anlamlı ise (p < 0.05):
    Hiperosmolalite (ve teorik SWELL1 inaktivasyonu), obeziteden bağımsız
    olarak insülin direncini artıran doğrudan bir mekanizmadır.

============================================================================
EK — eGFR KONTROLLÜ TEST (2026-09-26, "Büyük Sentez" öncesi zorunlu kontrol)
============================================================================
BAĞLAM: [DUZELTME-2026-09-25.md §A.1](../DUZELTME-2026-09-25.md). İnsülin
  klerensi kısmen renaldir ve KBH insülin direnciyle bağımsız olarak ilişkilidir
  — eGFR kontrolsüz bırakılamaz.

ÖNGÖRÜ (K13, veri görülmeden yazıldı): Sodyum-insülin ilişkisinin eGFR
  eklenince küçüleceğini ama VA-25'e benzer şekilde tamamen kaybolmayacağını
  bekliyorum, çünkü SWELL1/hücre hacmi mekanizması böbrek fonksiyonundan
  bağımsız hücresel bir yoldur.

YORUM KURALI (önceden yazıldı): VA-25 ile aynı üç kademeli kural.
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
    print("VA-29: SWELL1 (HÜCRE BÜZÜŞMESİ) - OSMOLALİTE VE İNSÜLİN DİRENCİ")
    print("=" * 78)
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    
    # Biyokimya (Sodyum) ve Açlık İnsülini (GLU)
    # Birleşik veri setinde LBDINSI (Açlık İnsülini) ve LBXSNASI var mıydı?
    # LBXSNASI'yi VA-27/28'de biopro'dan çektik. LBDINSI ise GLU (Fasting Plasma) dosyasında.
    
    # 1. BIOPRO (Sodyum)
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar_bio = []
    parcalar_ins = []
    
    for harf in harfler:
        # Biyokimya
        hedef_bio = HAM / f"BIOPRO_{harf}.xpt"
        if hedef_bio.exists():
            for enc in (None, "latin1", "cp1252"):
                try:
                    df, _ = pyreadstat.read_xport(str(hedef_bio), encoding=enc)
                    df.columns = [c.upper() for c in df.columns]
                    if "LBXSNASI" in df.columns:
                        parcalar_bio.append(df[["SEQN", "LBXSNASI"]])
                    break
                # hygiene: allow alternative XPT encoding is the fallback
                except:
                    pass
                    
        # Açlık İnsülini (GLU, insulin vs)
        hedef_ins1 = HAM / f"GLU_{harf}.xpt"
        hedef_ins2 = HAM / f"INS_{harf}.xpt"
        
        # INS (Insulin) is usually in GLU for some cycles, and separate for others.
        # But LBDINSI is standard.
        for h_ins in [hedef_ins1, hedef_ins2]:
            if h_ins.exists():
                for enc in (None, "latin1", "cp1252"):
                    try:
                        df, _ = pyreadstat.read_xport(str(h_ins), encoding=enc)
                        df.columns = [c.upper() for c in df.columns]
                        if "LBDINSI" in df.columns:
                            parcalar_ins.append(df[["SEQN", "LBDINSI"]])
                        break
                    # hygiene: allow alternative XPT encoding is the fallback
                    except:
                        pass
                        
    if parcalar_bio:
        biopro = pd.concat(parcalar_bio, ignore_index=True).drop_duplicates("SEQN")
        vt = vt.merge(biopro, on="SEQN", how="inner")
        
    if parcalar_ins:
        ins_df = pd.concat(parcalar_ins, ignore_index=True).drop_duplicates("SEQN")
        vt = vt.merge(ins_df, on="SEQN", how="inner")
        
    if "LBDINSI" not in vt.columns or "LBXSNASI" not in vt.columns:
        print("İnsülin veya Sodyum verisi eksik.")
        return
        
    df = vt[(vt.YAS >= 20) & (vt.YAS <= 74) & (vt.GEBE != 1)]
    df = df.dropna(subset=["LBXSNASI", "LBDINSI", "BMI"])
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # Log İnsülin (normal dağılım için)
    df["LOG_INS"] = np.log(df["LBDINSI"].clip(lower=1))
    
    sub = df[["LOG_INS", "LBXSNASI", "BMI", "YAS", "KADIN", "W_MEC", "KUME"]].copy()
    print(f"\nÖrneklem büyüklüğü: {len(sub):,}")
    
    X = sm.add_constant(sub[["LBXSNASI", "BMI", "YAS", "KADIN"]])
    m = sm.WLS(sub["LOG_INS"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 1: Log(Açlık İnsülini) ~ Sodyum(Tonisite) + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m.summary().tables[1])
    _tablo = pd.DataFrame({"term": list(m.params.index), "estimate": m.params.values, "se": m.bse.values, "t": m.tvalues.values, "p": m.pvalues.values, "n": int(m.nobs)})
    _tablo.to_csv(nh.CIKTI / "VA29-swell1-model1.csv", index=False)

    if "KREATININ" in df.columns:
        def egfr_ckdepi2021(scr, yas, kadin):
            k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
            mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
            return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)

        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
        sub2 = df[["LOG_INS", "LBXSNASI", "BMI", "EGFR", "YAS", "KADIN", "W_MEC", "KUME"]].dropna()
        print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (2026-09-26, Büyük Sentez öncesi zorunlu)\n{'=' * 78}")
        print(f"n={len(sub2):,}")
        X2 = sm.add_constant(sub2[["LBXSNASI", "BMI", "EGFR", "YAS", "KADIN"]])
        m2 = sm.WLS(sub2["LOG_INS"].values, X2, weights=sub2["W_MEC"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub2.KUME)[0]})
        print("\nLog(Açlık İnsülini) ~ Sodyum + BMI + eGFR + Yaş + Kadın")
        print("-" * 78)
        print(m2.summary().tables[1])

if __name__ == "__main__":
    main()
