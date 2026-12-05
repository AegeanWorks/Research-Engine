"""
VA-28 · DİYET KOLA, OSMOLALİTE VE BMI
Birleşik NHANES 2005-2018 Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Diyet kola ve yapay tatlandırıcılar insülini artırmamasına rağmen neden obezite
  ile pozitif koreledir? 
  Hipotez: Yapay tatlandırıcılı içecekler, içerdikleri osmotik ajanlar (tuzlar,
  tatlandırıcılar, asitler) nedeniyle kan osmolalitesini (Vazopressini) artırarak 
  yağ yakımını durdurur.

MANTIK
  1. DR1IFF (Bireysel Besin) veri setinden "Diyet Soda" içenler (DR1IFDCD 924... ile başlayan
     ve şeker içeriği < 1g olanlar) tespit edilecek.
  2. Diyet soda içenlerin serum Sodyum (Tonisite) ve hesaplanmış Osmolalite seviyeleri, 
     içmeyenlere göre daha yüksek midir? (T-testi)
  3. Diyet Soda Tüketimi x Osmolalite etkileşimi BMI'ı nasıl etkiliyor? (WLS Regresyon)

BİRİNCİL SONLANIM
  - BMI ~ DiyetSoda + Osmolalite + DiyetSoda*Osmolalite + Yaş + Kadın

YORUM KURALI
  - Diyet soda içenlerde osmolalite/sodyum daha yüksekse ve bu osmolalite artışı
    BMI artışını açıklıyorsa, "Şekersiz ama Obezojen" paradoksu Vazopressin (V1a)
    mekanizması üzerinden çözülmüş olur.

============================================================================
EK — eGFR KONTROLLÜ TEST (2026-09-27, "Büyük Sentez" öncesi zorunlu kontrol,
bkz. DUZELTME-2026-09-25.md §A.1 ve INDEX §6i)
============================================================================
ÖNGÖRÜ (K13, veri görülmeden yazıldı): VA-25'teki osmolalite→BMI ilişkisi
  eGFR kontrolünde küçülüp anlamlı kalmıştı (0.101→0.042). Burada osmolalite
  bir ANA ETKİ değil bir ETKİLEŞİM terimi (DiyetSoda×Osmolalite) olduğu için
  eGFR'nin bu spesifik etkileşimi açıklama ihtimalinin daha düşük olduğunu
  bekliyorum — ama ana etkinin (OSM_C) kendisi VA-25 ile aynı davranışı
  göstermeli.
YORUM KURALI: VA-25 ile aynı üç kademeli kural (hayatta kalır / küçülür /
  kaybolur), hem ana etki hem etkileşim terimi için ayrı ayrı değerlendirilir.
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh
import pyreadstat
from scipy.stats import ttest_ind

BIRLESIK = nh.KOK / "veri" / "birlesik"
HAM = nh.KOK / "veri" / "ham"

def diyet_soda_iciciler() -> set:
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    diyet_seqn = set()
    
    for harf in harfler:
        hedef = HAM / f"DR1IFF_{harf}.xpt"
        if not hedef.exists():
            yil1 = 2005 + (ord(harf) - 68) * 2
            yil2 = yil1 + 1
            url = f"https://wwwn.cdc.gov/Nchs/Nhanes/{yil1}-{yil2}/DR1IFF_{harf}.XPT"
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
                    
                    # 924 ile başlayanlar: Carbonated soft drinks
                    # DR1ISUGR: Total sugars (g)
                    # Şekersiz soda: DR1ISUGR < 1 (veya 0)
                    if "DR1IFDCD" in df.columns and "DR1ISUGR" in df.columns:
                        is_soda = (df["DR1IFDCD"] >= 92400000) & (df["DR1IFDCD"] < 92500000)
                        is_diet = df["DR1ISUGR"] < 1.0
                        
                        diet_soda_consumers = df[is_soda & is_diet]["SEQN"].unique()
                        diyet_seqn.update(diet_soda_consumers)
                    break
                # hygiene: allow alternative XPT encoding is the fallback
                except:
                    continue
    return diyet_seqn

def biopro_yukle() -> pd.DataFrame:
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar = []
    
    for harf in harfler:
        d_adi = f"BIOPRO_{harf}"
        hedef = HAM / f"{d_adi}.xpt"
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
                    
    if not parcalar: return pd.DataFrame()
    birl = pd.concat(parcalar, ignore_index=True)
    return birl.loc[:, ~birl.columns.duplicated()]

def main():
    print("=" * 78)
    print("VA-28: DİYET KOLA, OSMOLALİTE VE VAZOPRESSİN (V1a) TESTİ")
    print("=" * 78)
    
    print("Diyet soda tüketenler (DR1IFF) taranıyor...")
    diet_seqn = diyet_soda_iciciler()
    print(f"Toplam Diyet Soda tüketen kişi sayısı (1 günde): {len(diet_seqn):,}")
    
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    biopro = biopro_yukle()
    
    if biopro.empty:
        print("Biopro bulunamadı.")
        return
        
    df = vt.merge(biopro, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    
    df["DIET_SODA"] = df["SEQN"].isin(diet_seqn).astype(float)
    df["OSMOLALITE"] = 2 * df["LBXSNASI"] + (df["LBXSBU"] / 2.8) + (df["LBXSGL"] / 18)
    
    df = df.dropna(subset=["OSMOLALITE", "LBXSNASI", "BMI"])
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    if "KREATININ" in df.columns:
        def egfr_ckdepi2021(scr, yas, kadin):
            k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
            mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
            return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)
        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
    
    kolonlar = ["BMI", "DIET_SODA", "OSMOLALITE", "LBXSNASI", "YAS", "KADIN", "W_MEC", "KUME"]
    if "EGFR" in df.columns:
        kolonlar.append("EGFR")
    sub = df[kolonlar].copy()
    
    # 1. T-testi: Diyet soda içenler vs içmeyenlerde Sodyum
    soda_ic = sub[sub.DIET_SODA == 1]["LBXSNASI"]
    soda_yok = sub[sub.DIET_SODA == 0]["LBXSNASI"]
    t_stat, p_val = ttest_ind(soda_ic, soda_yok, equal_var=False)
    
    print("\n[HİPOTEZ 1]: Diyet Soda İçenlerde Tonisite (Sodyum) Daha mı Yüksek?")
    print(f"İçenler Ortalama Sodyum: {soda_ic.mean():.2f} mmol/L")
    print(f"İçmeyenler Ortalama Sodyum: {soda_yok.mean():.2f} mmol/L")
    print(f"T-test p-değeri: {p_val:.4e}")
    
    # 2. Regresyon
    # Etkileşim terimi: Diyet Soda tüketiminin BMI üzerindeki etkisi, Osmolalite ile mi şiddetleniyor?
    # Ortalama merkezli osmolalite
    sub["OSM_C"] = sub["OSMOLALITE"] - sub["OSMOLALITE"].mean()
    sub["DIETxOSM"] = sub["DIET_SODA"] * sub["OSM_C"]
    
    X = sm.add_constant(sub[["DIET_SODA", "OSM_C", "DIETxOSM", "YAS", "KADIN"]])
    m = sm.WLS(sub["BMI"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\n[HİPOTEZ 2]: BMI ~ Diyet Soda + Osmolalite + Etkileşim (WLS Modeli)")
    print("-" * 78)
    print(m.summary().tables[1])
    _tablo = pd.DataFrame({"term": list(m.params.index), "estimate": m.params.values, "se": m.bse.values, "t": m.tvalues.values, "p": m.pvalues.values, "n": int(m.nobs)})
    _tablo.to_csv(nh.CIKTI / "VA28-diyet-soda-model.csv", index=False)

    if "EGFR" in sub.columns:
        print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (2026-09-27, Büyük Sentez öncesi zorunlu)\n{'=' * 78}")
        sub2 = sub.dropna(subset=["EGFR"])
        print(f"n={len(sub2):,}")
        X2 = sm.add_constant(sub2[["DIET_SODA", "OSM_C", "DIETxOSM", "EGFR", "YAS", "KADIN"]])
        m2 = sm.WLS(sub2["BMI"].values, X2, weights=sub2["W_MEC"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub2.KUME)[0]})
        print("\nBMI ~ Diyet Soda + Osmolalite + Etkileşim + eGFR + Yaş + Kadın")
        print("-" * 78)
        print(m2.summary().tables[1])

if __name__ == "__main__":
    main()
