"""
VA-26 · OSMOLALİTE VE REDÜKTİF STRES BAĞLANTISI (GGT / LDH)
Birleşik NHANES 2005-2018 Verisi Üzerinden (n ~ 40,000)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Yüksek kan osmolalitesi (susuzluk/tuzluluk), hücreleri poliol yolağını 
  çalıştırmaya zorlayarak NADH birikimine (Redüktif Stres) yol açar mı?

MANTIK
  Redüktif stresin (NADH yığılması) en büyük sonuçlarından biri glutatyon
  tüketimi (GGT yükselişi) ve laktat üretimidir (LDH enzimi). 
  Eğer osmolalite poliol yolağını tetikleyip redüktif strese neden oluyorsa,
  Serum Osmolalitesi'nin, BMI'dan bağımsız olarak GGT veya LDH'yi artırması 
  beklenir.

BİRİNCİL SONLANIM
  - GGT ~ Osmolalite + BMI + Yaş + Kadın + Siyah
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - Osmolalite katsayısı pozitif ve anlamlı ise (p < 0.05):
    Hiperosmolalite, obeziteden bağımsız olarak karaciğer stresini (GGT) ve
    redüktif stresi yordamaktadır.

============================================================================
EK — eGFR KONTROLLÜ TEST (2026-09-26, "Büyük Sentez" öncesi zorunlu kontrol)
============================================================================
BAĞLAM: [DUZELTME-2026-09-25.md §A.1](../DUZELTME-2026-09-25.md). Ayrıca bu
  betiğin OSMOLALITE hesabı BUN'u içeriyor — BUN, doğrudan böbrek fonksiyonunun
  bir belirtecidir. Bu, eGFR kontrolünü DAHA DA kritik kılıyor: osmolalite
  değişkeninin kendisi kısmen böbrek fonksiyonunun bir vekili olabilir.

ÖNGÖRÜ (K13, veri görülmeden yazıldı): VA-25'in osmolalite-BMI ilişkisi eGFR
  kontrolünde küçülüp anlamlı kaldı (2026-09-26, aynı gün). Burada da benzer
  bir kısmi-confound bekliyorum — ama OSMOLALITE formülünün BUN içermesi
  nedeniyle, klotho'dakinden DAHA BÜYÜK bir küçülme bekliyorum.

YORUM KURALI (önceden yazıldı): VA-25 ile aynı üç kademeli kural.
============================================================================
"""
from __future__ import annotations
import pandas as pd
import numpy as np
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"

def osmolalite_hesapla(df: pd.DataFrame) -> pd.DataFrame:
    # Serum osmolalitesi tahmini (Worthley formülü veya standart formül)
    # 2 * Na + (BUN / 2.8) + (Glukoz / 18)
    
    # Sodyum: SODYUM (mmol/L)
    # BUN: BUN (mg/dL) - kanda var mı kontrol et
    # Glukoz: GLUKOZ_AC (mg/dL)
    
    # NHANES birleşik verisinde BUN'ı bulmalıyız. Yoksa sadece Sodyum kullanılabilir.
    cols = df.columns
    na_col = "SODYUM" if "SODYUM" in cols else "LBXSNASI"
    bun_col = "BUN" if "BUN" in cols else "LBXSBU"
    glu_col = "GLUKOZ_ACLIK" if "GLUKOZ_ACLIK" in cols else "LBXSGL"
    
    if na_col in cols:
        sodyum = df[na_col]
        
        bun = df[bun_col] if bun_col in cols else 14.0 # Ortalama BUN
        glu = df[glu_col] if glu_col in cols else 100.0 # Ortalama Glukoz
        
        df["OSMOLALITE"] = 2 * sodyum + (bun / 2.8) + (glu / 18)
    
    return df

def main():
    print("=" * 78)
    print("VA-26: OSMOLALİTE VE REDÜKTİF STRES (GGT / LDH)")
    print("=" * 78)
    
    df = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    
    # Sütun isimlerini kontrol et
    cols = df.columns
    print(f"BUN mevcut mu?: {'BUN' in cols or 'LBXSBU' in cols}")
    print(f"Sodyum mevcut mu?: {'SODYUM' in cols or 'LBXSNASI' in cols}")
    
    df = osmolalite_hesapla(df)
    
    if "OSMOLALITE" not in df.columns:
        print("Osmolalite hesaplanamadı (Sodyum eksik).")
        return
        
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["SIYAH"] = (df.RIDRETH1 == 4).astype(float) if "RIDRETH1" in df.columns else 0.0
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # GGT Analizi
    if "GGT" in df.columns:
        sub = df[["GGT", "OSMOLALITE", "BMI", "YAS", "KADIN", "SIYAH", "W_MEC", "KUME"]].dropna()
        # GGT sağa çarpık olduğundan log dönüşümü
        sub["LOG_GGT"] = np.log(sub["GGT"] + 1)
        
        print(f"\nGGT Örneklem büyüklüğü: {len(sub):,}")
        
        X_cols = ["OSMOLALITE", "BMI", "YAS", "KADIN", "SIYAH"]
        X = sm.add_constant(sub[X_cols])
        
        m = sm.WLS(sub["LOG_GGT"].values, X, weights=sub["W_MEC"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
        )
        print("\nSONLANIM 1: LOG(GGT) ~ Osmolalite + BMI + Yaş + Kadın + Siyah")
        print("-" * 78)
        print(m.summary().tables[1])

        if "KREATININ" in df.columns:
            def egfr_ckdepi2021(scr, yas, kadin):
                k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
                mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
                return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)

            df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
            sub2 = df[["GGT", "OSMOLALITE", "BMI", "YAS", "KADIN", "SIYAH", "EGFR", "W_MEC", "KUME"]].dropna()
            sub2["LOG_GGT"] = np.log(sub2["GGT"] + 1)
            print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (2026-09-26, Büyük Sentez öncesi zorunlu)\n{'=' * 78}")
            print(f"n={len(sub2):,}")
            X2 = sm.add_constant(sub2[["OSMOLALITE", "BMI", "EGFR", "YAS", "KADIN", "SIYAH"]])
            m2 = sm.WLS(sub2["LOG_GGT"].values, X2, weights=sub2["W_MEC"].values).fit(
                cov_type="cluster", cov_kwds={"groups": pd.factorize(sub2.KUME)[0]})
            print("\nLOG(GGT) ~ Osmolalite + BMI + eGFR + Yaş + Kadın + Siyah")
            print("-" * 78)
            print(m2.summary().tables[1])

if __name__ == "__main__":
    main()
