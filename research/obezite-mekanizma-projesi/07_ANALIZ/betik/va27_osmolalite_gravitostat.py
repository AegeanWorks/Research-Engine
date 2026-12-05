"""
VA-27 · OSMOLALİTE VE GRAVİTOSTAT YIKIMI (V1A KEMİK HASARI)
Birleşik NHANES 2005-2018 Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Literatür, Vazopressinin (AVP) V1a reseptörü üzerinden osteoblastları 
  (kemik yapan hücreler) baskıladığını ve osteoklastları (kemik yıkan hücreler) 
  uyardığını göstermektedir. 
  Peki epidemiyolojik olarak, kan osmolalitesi (AVP salgısını tetikleyen ana faktör) 
  yüksek olan kişilerin Kemik Mineral Yoğunlukları (KMY), obezitelerinden (BMI)
  bağımsız olarak daha mı düşüktür?

MANTIK
  Eğer yüksek osmolalite (Enerji içecekleri, tuz, dehidrasyon) KMY'yi düşürüyorsa, 
  bu durum Vücut Ağırlığı Sensörü olan Gravitostat'ın (kemik) donanımına doğrudan
  zarar veriyor demektir. Kemik eridiğinde / sensör hücreler azaldığında, 
  beyne giden "yeterince ağırız, yemeyi durdur" sinyali (LCN2) zayıflayacaktır.

BİRİNCİL SONLANIM
  - DXXNKBMD (Femur Boynu KMY) ~ Osmolalite + BMI + YAS + KADIN
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - Osmolalite katsayısı negatif ve anlamlı ise (p < 0.05):
    Hiperosmolalite, kemik kütlesini (Gravitostat sensörünü) aktif olarak
    yıkmaktadır. Obeziteye giden "Sensör Körleşmesi" yolu doğrulanır.

============================================================================
EK — eGFR KONTROLLÜ TEST (2026-09-26, "Büyük Sentez" öncesi zorunlu kontrol)
============================================================================
BAĞLAM: [DUZELTME-2026-09-25.md §A.1](../DUZELTME-2026-09-25.md). Kemik-böbrek
  ekseni (CKD-mineral kemik hastalığı) klinik olarak iyi bilinir — böbrek
  fonksiyonu azaldıkça sekonder hiperparatiroidizm ve kemik kaybı olur. Bu,
  eGFR'yi burada ÖZELLİKLE kritik bir karıştırıcı yapar.

ÖNGÖRÜ (K13, veri görülmeden yazıldı): VA-25'in osmolalite-BMI ilişkisinden
  FARKLI olarak, burada eGFR eklenmesinin sodyum katsayısını ÖNEMLİ ÖLÇÜDE
  küçülteceğini/anlamlılığını kaybettireceğini bekliyorum — çünkü kemik-böbrek
  ekseni doğrudan ve güçlü bilinen bir karıştırıcı yoldur (VA-07/klotho'dakine
  benzer bir sonuç bekliyorum, VA-25'inkinden farklı).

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
GENIS = nh.KOK / "veri" / "genis"
HAM = nh.KOK / "veri" / "ham"

def biopro_yukle() -> pd.DataFrame:
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar = []
    
    for harf in harfler:
        d_adi = f"BIOPRO_{harf}"
        hedef = HAM / f"{d_adi}.xpt"
        
        yil1 = 2005 + (ord(harf) - 68) * 2
        yil2 = yil1 + 1
        
        if not hedef.exists():
            url = f"https://wwwn.cdc.gov/Nchs/Nhanes/{yil1}-{yil2}/{d_adi}.XPT"
            try:
                nh._indir_buyuk(url, hedef)
            # hygiene: allow optional file: a missing cycle is expected
            except Exception as e:
                continue
                
        if hedef.exists():
            for enc in (None, "latin1", "cp1252"):
                try:
                    df, _ = pyreadstat.read_xport(str(hedef), encoding=enc)
                    df.columns = [c.upper() for c in df.columns]
                    cols = ["SEQN"]
                    if "LBXSNASI" in df.columns: cols.append("LBXSNASI") # Sodium mmol/L
                    if "LBXSBU" in df.columns: cols.append("LBXSBU") # BUN mg/dL
                    if "LBXSGL" in df.columns: cols.append("LBXSGL") # Glucose mg/dL
                    
                    mevcut = [c for c in cols if c in df.columns]
                    if len(mevcut) > 1:
                        parcalar.append(df[mevcut])
                    break
                # hygiene: allow alternative XPT encoding is the fallback
                except:
                    continue
    
    if not parcalar:
        return pd.DataFrame()
        
    birl = pd.concat(parcalar, ignore_index=True)
    return birl.loc[:, ~birl.columns.duplicated()]

def main():
    print("=" * 78)
    print("VA-27: OSMOLALİTE VE GRAVİTOSTAT YIKIMI (Vazopressin Kemik Hasarı)")
    print("=" * 78)
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "DXXNKBMD"]]
    df = vt.merge(vucut, on="SEQN", how="inner")
    
    biopro = biopro_yukle()
    if not biopro.empty:
        df = df.merge(biopro, on="SEQN", how="inner")
    else:
        print("Biyokimya verisi bulunamadı!")
        return
        
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    
    # Osmolalite Hesabı (2 * Na + BUN/2.8 + Glu/18)
    # Eğer eksikse hesaplamıyoruz
    df = df.dropna(subset=["LBXSNASI", "LBXSBU", "LBXSGL", "DXXNKBMD", "BMI"])
    df["OSMOLALITE"] = 2 * df["LBXSNASI"] + (df["LBXSBU"] / 2.8) + (df["LBXSGL"] / 18)
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    sub = df[["DXXNKBMD", "OSMOLALITE", "LBXSNASI", "BMI", "YAS", "KADIN", "W_MEC", "KUME"]].copy()
    print(f"\nÖrneklem büyüklüğü: {len(sub):,}")
    
    X_cols = ["LBXSNASI", "BMI", "YAS", "KADIN"]
    X = sm.add_constant(sub[X_cols])
    
    m = sm.WLS(sub["DXXNKBMD"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 1: Femur Boynu KMY ~ Sodyum (Tonicity) + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m.summary().tables[1])
    _tablo = pd.DataFrame({"term": list(m.params.index), "estimate": m.params.values, "se": m.bse.values, "t": m.tvalues.values, "p": m.pvalues.values, "n": int(m.nobs)})
    _tablo.to_csv(nh.CIKTI / "VA27-osmolalite-model1.csv", index=False)

    if "KREATININ" in df.columns:
        def egfr_ckdepi2021(scr, yas, kadin):
            k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
            mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
            return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)

        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
        sub2 = df[["DXXNKBMD", "LBXSNASI", "BMI", "EGFR", "YAS", "KADIN", "W_MEC", "KUME"]].dropna()
        print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (2026-09-26, Büyük Sentez öncesi zorunlu)\n{'=' * 78}")
        print(f"n={len(sub2):,}")
        X2 = sm.add_constant(sub2[["LBXSNASI", "BMI", "EGFR", "YAS", "KADIN"]])
        m2 = sm.WLS(sub2["DXXNKBMD"].values, X2, weights=sub2["W_MEC"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub2.KUME)[0]})
        print("\nFemur Boynu KMY ~ Sodyum + BMI + eGFR + Yaş + Kadın")
        print("-" * 78)
        print(m2.summary().tables[1])

if __name__ == "__main__":
    main()
