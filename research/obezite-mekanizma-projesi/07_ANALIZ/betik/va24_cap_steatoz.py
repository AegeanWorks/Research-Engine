"""
VA-24 · CAP (HEPATİK STEATOZ) × BMI × DİYET
Birleşik NHANES 2017-2020

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Karaciğer yağlanması (hepatik steatoz - CAP) yalnızca BMI'ın bir türevi midir,
  yoksa sabit BMI'de belirli makrobesinler (karbonhidrat/şeker/kalori) karaciğer
  yağlanmasını yordar mı?

MANTIK
  Hepatik steatoz (DNL sonucu), insülin direncinin (ve lipogenezin) ana merkezidir.
  Glikojen doygunluğu (Tur 08) veya fruktoz aşırı yüklemesi (Tur 10), karaciğerde 
  DNL'yi artırır. Eğer belli bir makrobesin (özellikle şeker/karbonhidrat) metabolik
  bozukluğun nedeniyse, o besin sabit vücut ağırlığında bile (BMI düzeltmeli)
  CAP skoru ile pozitif ilişkili olmalıdır.

BİRİNCİL SONLANIM (tek)
  - LUXCAPM (CAP) ~ Kcal + Protein(g) + Karbonhidrat(g) + Yağ(g) + BMI + Yaş + Kadın
  - WLS (Weights: W_MEC), cluster robust SE.

İKİNCİL
  - Makrobesinlerin izokalorik (enerji yoğunluğu) % oranları (Örn: % Karbonhidrat) kullanılarak
    yapılan modelleme (Mutlak gramajlar toplam kaloriyle çok ilişkili olduğu için).

YORUM KURALI
  - Karbonhidrat veya Şeker yüzdesi katsayısı pozitif ve anlamlı (p < 0.01) ise:
    Diyet kompozisyonu hepatik steatoza BMI'dan bağımsız katkı yapar.
  - Sadece BMI ve Toplam Kalori anlamlı, makrobesin yüzdeleri null ise: 
    Hepatik steatoz büyük oranda genel adipozitenin ve enerji fazlasının yan ürünüdür.

SINIRLAMALAR
  1. Diyet verisi (DR1TOT) 24 saatlik hatırlamaya (24h recall) dayanır,
     eksik bildirim (underreporting) şiddetlidir ve özellikle obezlerde daha
     yüksektir (Tur 18 / H04 raporunda kanıtlanmıştır).
  2. CAP ölçümü (FibroScan) elastografi cihazıyla yapılır, 2017-2020 aralığında
     mevcuttur.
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
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "LUXCAPM"]]
    diyet = pd.read_parquet(GENIS / "diyet.parquet")[["SEQN", "DR1TKCAL", "DR1TPROT", "DR1TCARB", "DR1TTFAT", "DR1TSUGR"]]
    
    df = vt.merge(vucut, on="SEQN", how="inner").merge(diyet, on="SEQN", how="inner")
    
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & (df.BMI > 0)]
    df = df[df.LUXCAPM.notna() & (df.LUXCAPM > 0)]
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    
    # Kalori filtresi (absürt verileri çıkar)
    df = df[(df.DR1TKCAL >= 500) & (df.DR1TKCAL <= 8000)]
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # Makrobesin yüzdeleri
    df["PCT_PROT"] = (df.DR1TPROT * 4) / df.DR1TKCAL * 100
    df["PCT_CARB"] = (df.DR1TCARB * 4) / df.DR1TKCAL * 100
    df["PCT_FAT"] = (df.DR1TTFAT * 9) / df.DR1TKCAL * 100
    df["PCT_SUGR"] = (df.DR1TSUGR * 4) / df.DR1TKCAL * 100
        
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
    print("VA-24: CAP (HEPATİK STEATOZ) × BMI × DİYET")
    print("=" * 78)
    df = hazirla()
    
    print("\nBİRİNCİL SONLANIM: CAP ~ Gram Makrobesinler + BMI + Yaş + Kadın")
    m1, n1 = model_wls(df, "LUXCAPM", ["BMI", "DR1TKCAL", "DR1TCARB", "DR1TPROT", "DR1TTFAT", "YAS", "KADIN"])
    print("-" * 78)
    print(m1.summary().tables[1])
    
    print("\nİKİNCİL SONLANIM: CAP ~ % Makrobesinler (Enerji İzokalorik) + BMI")
    # PCT_FAT'i dışlayıp referans yapıyoruz (çoklu bağlantıdan kaçınmak için)
    m2, n2 = model_wls(df, "LUXCAPM", ["BMI", "DR1TKCAL", "PCT_CARB", "PCT_PROT", "YAS", "KADIN"])
    print("-" * 78)
    print(m2.summary().tables[1])
    
    print("\nÜÇÜNCÜL SONLANIM: Şeker Özel Testi (CAP ~ % Şeker + BMI)")
    m3, n3 = model_wls(df, "LUXCAPM", ["BMI", "DR1TKCAL", "PCT_SUGR", "YAS", "KADIN"])
    print("-" * 78)
    print(m3.summary().tables[1])

if __name__ == "__main__":
    main()
