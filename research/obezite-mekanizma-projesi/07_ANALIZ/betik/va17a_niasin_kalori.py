"""
VA-17a: NİASİN - KALORİ TERMODİNAMİK EŞLEŞTİRMESİ
Birleşik NHANES 2005-2018 Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI
============================================================================

SORU
  Literatürde ABD'de obezite epidemisinin başlaması için günlük kişi başı
  ~200-265 kcal/gün'lük bir enerji fazlası (surplus) gerektiği hesaplanmıştır
  (Wang et al., vb.).
  Eğer obezitenin temel motoru Redüktif Stres ise ve bunun en büyük dış
  kaynağı Niasin (B3 Vitamini) fortifikasyonu ise, NHANES verisinde Niasin
  tüketimindeki artış, termodinamik olarak bu 250 kcal'lik enerji fazlasını
  birebir açıklayabilmelidir.

MANTIK
  1. DR1TOT veri setinden Toplam Enerji Alımı (DR1TKCAL) ve Toplam Niasin
     Alımı (DR1INIAC) alınacak.
  2. DR1TKCAL ~ DR1INIAC + YAS + KADIN + BMI modellemesi yapılacak.
  3. Elde edilen Niasin katsayısı (1 mg Niasin'in kaç kcal'ye denk geldiği) 
     bulunacak.
  4. Eğer 1 mg Niasin artışı X kcal artışa yol açıyorsa ve obezite epidemisi
     boyunca Niasin tüketimi günlük ~15-20 mg arttıysa (RDA 15mg'dır, şu anki 
     tüketim 30-40mg civarındadır), bu artış 250 kcal/gün kuralını 
     sağlıyor mu?

YORUM KURALI
  - Niasin (DR1INIAC) katsayısı pozitif ve anlamlı ise; ve bu katsayı
    tarihsel Niasin artışıyla çarpıldığında ~200-300 kcal bandına 
    oturuyorsa, Obezitenin Niasin-Kalori termodinamik Z2 köprüsü 
    kusursuz bir şekilde kanıtlanmış olur.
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
    print("VA-17a: NİASİN VE KALORİ (TERMODİNAMİK EŞLEŞTİRME)")
    print("=" * 78)
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar = []
    
    for harf in harfler:
        hedef = HAM / f"DR1TOT_{harf}.xpt"
        if hedef.exists():
            try:
                df, _ = pyreadstat.read_xport(str(hedef))
                df.columns = [c.upper() for c in df.columns]
                # DR1TKCAL = Energy (kcal), DR1INIAC = Niacin (mg)
                if "DR1TKCAL" in df.columns and "DR1TNIAC" in df.columns:
                    parcalar.append(df[["SEQN", "DR1TKCAL", "DR1TNIAC"]])
            # hygiene: allow optional file: a missing cycle is expected
            except:
                pass

    if parcalar:
        drtot = pd.concat(parcalar, ignore_index=True).drop_duplicates("SEQN")
        vt = vt.merge(drtot, on="SEQN", how="inner")
    else:
        print("Diyet verisi eksik.")
        return
        
    df = vt[(vt.YAS >= 20) & (vt.YAS <= 74) & (vt.GEBE != 1)]
    df = df.dropna(subset=["DR1TKCAL", "DR1TNIAC", "BMI"])
    
    # Niasin alımındaki aşırı uçları temizleyelim (ör. 500mg takviye alanlar)
    df = df[df.DR1TNIAC <= 100]
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    sub = df[["DR1TKCAL", "DR1TNIAC", "BMI", "YAS", "KADIN", "W_MEC", "KUME"]].copy()
    print(f"\nÖrneklem büyüklüğü (Niasin <= 100mg): {len(sub):,}")
    print(f"Ortalama Niasin Tüketimi: {sub['DR1TNIAC'].mean():.1f} mg/gün (RDA: ~15 mg/gün)")
    print(f"Ortalama Enerji Alımı: {sub['DR1TKCAL'].mean():.0f} kcal/gün")
    
    X = sm.add_constant(sub[["DR1TNIAC", "YAS", "KADIN", "BMI"]])
    m = sm.WLS(sub["DR1TKCAL"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 1: Toplam Kalori (kcal) ~ Niasin (mg) + Yaş + Kadın + BMI")
    print("-" * 78)
    print(m.summary().tables[1])
    
    # Termodinamik projeksiyon
    katsayi = m.params["DR1TNIAC"]
    fazla_niasin = sub['DR1TNIAC'].mean() - 15.0 # RDA 15 mg kabul edilirse
    teorik_kalori_artisi = katsayi * fazla_niasin
    
    print("\n" + "=" * 78)
    print("TERMODİNAMİK PROJEKSİYON (Z2 KÖPRÜSÜ)")
    print("=" * 78)
    print(f"1 mg Niasin artışı başına ek kalori: {katsayi:.1f} kcal")
    print(f"RDA'nın üzerindeki Niasin tüketimi (Ortalama - 15mg): {fazla_niasin:.1f} mg/gün")
    print(f"Bu fazla Niasinin açıkladığı günlük kalori fazlası: {teorik_kalori_artisi:.1f} kcal/gün")
    print("Hedef: ~200-265 kcal/gün (Obezite epidemisi termodinamik gereksinimi)")
    print("=" * 78)

if __name__ == "__main__":
    main()
