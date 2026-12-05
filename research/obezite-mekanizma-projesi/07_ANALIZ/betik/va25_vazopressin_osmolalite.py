"""
VA-25 · VAZOPRESSİN VEKİLİ: SERUM SODYUM/OSMOLALİTE × Obezite
Birleşik NHANES 2005-2020

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Dış AI sentezine göre (Tur 19), vazopressin (V1a) yağ yakımını bloke eden
  ve insülinden bağımsız çalışan bir "ikinci fren"dir. Dehidrasyon ve yüksek
  osmolalite, vazopressini uyararak vücudu su tutmaya ve yağ yakımını 
  durdurmaya (metabolik suyu korumak için) yöneltir.
  Epidemiyolojik test: Serum sodyumu ve serum osmolalitesi yüksek olan 
  bireyler (kronik olarak düşük hidrasyon / yüksek vazopressin tonu), aynı 
  kalori/yaş/cinsiyete rağmen daha yüksek BMI'a sahip midir?

MANTIK
  Serum Sodyumu (LBXSNASI) ve Serum Osmolalitesi (LBXSOSSI), vazopressin
  (Copeptin) sekresyonunun doğrudan fizyolojik tetikleyicileridir. Yüksek
  sodyum, kronik dehidrasyonu (ve dolayısıyla yüksek vazopressini) yansıtır.
  Eğer V1a antilipolitik freni insanda nüfus düzeyinde çalışıyorsa, yüksek
  serum sodyumu BMI ve yağlanma ile doğrudan ilişkili olmalıdır.

BİRİNCİL SONLANIM (tek)
  - BMI ~ Serum Sodyumu (LBXSNASI) + Yaş + Kadın
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - LBXSNASI (Sodyum) katsayısı pozitif ve anlamlı (p < 0.01) ise:
    Vazopressin-dehidrasyon-obezite (H02/H03/Tur 19) hipotezi Z4 (doz-yanıt)
    testini geçer.

============================================================================
EK — eGFR KONTROLLÜ TEST (2026-09-26, "Büyük Sentez" öncesi zorunlu kontrol)
============================================================================
BAĞLAM: [DUZELTME-2026-09-25.md §A.1](../DUZELTME-2026-09-25.md), VA-07'nin
  kendi dersini (α-klotho–BMI ilişkisi eGFR eklenince kayboldu, p=0.13)
  bu analize hiç uygulamamıştı. Osmolalite/sodyum böbrek fonksiyonuyla
  doğrudan ilişkilidir (böbrek konsantrasyon yeteneği azaldıkça serum
  ozmolalitesi de değişir) — eGFR kontrol edilmeden "vazopressin kilidi"
  yorumu güvenilir değildir.

ÖNGÖRÜ (K13, veri görülmeden yazıldı): VA-07'nin klotho dersi tekrarlanabilir
  — osmolalite-BMI ilişkisinin bir kısmının eGFR'den geçtiğini, ama VA-07'den
  farklı olarak TAMAMEN kaybolmayacağını bekliyorum, çünkü osmolalite-BMI
  ilişkisinin biyolojik mekanizması (hücresel hacim/tonisite) böbrek
  fonksiyonundan ayrı bir yoldan da (doğrudan hipotalamik/hücresel algı)
  işleyebilir — klotho'nunkinden (dolaşımdaki bir böbrek hormonu) farklı.

YORUM KURALI (önceden yazıldı):
  eGFR eklenince osmolalite katsayısı:
    - Aynı büyüklük ve anlamlılıkta kalırsa -> ilişki eGFR'den bağımsız,
      "Büyük Sentez"in bir pillar'ı olarak KULLANILABİLİR.
    - Küçülür ama anlamlı kalırsa -> kısmen confound, "zayıflatılmış destek"
      olarak kullanılır, çürütülmez dil YASAK.
    - Anlamlılığını kaybederse (VA-07/klotho gibi) -> pillar olarak
      KULLANILAMAZ, yalnızca hipotez notu olarak kalır.

============================================================================
EK — TAT/PALATABİLİTE KARIŞTIRICISI TESTİ (2026-09-27, Tur 22 §4e'den)
============================================================================
BAĞLAM: Bolhuis ve ark. (J Nutr 2016;146:838-845), insan RKÇ'de (n=48) tuzun
  yağ konsantrasyonundan bağımsız olarak yiyecek/enerji alımını %11 artırdığını
  ve yağ-kaynaklı doygunluk sinyalini geçersiz kıldığını bulmuştu — TAT/
  PALATABİLİTE üzerinden, ozmotik/vazopressin yolu değil. Bu, VA-25'in
  "saf sodyum obeziteyi yordamıyor (p=0.123)" bulgusuyla YANLIŞLIKLA
  çözülmüş sayılabilir bir karıştırıcı: o test SERUM sodyumu (böbrek
  tarafından dar bir aralıkta homeostatik olarak tutulan bir KONSANTRASYON)
  kullanıyordu, Bolhuis'in mekanizması ise DİYETSEL sodyum ALIMI üzerinden
  işliyor — ikisi aynı şey değil, biri diğerini test etmez.
ÖNGÖRÜ (K13, veri görülmeden yazıldı): Diyetsel sodyum alımını (DR1TSODI) ve
  toplam kalori alımını (DR1TKCAL) modele eklediğimde, osmolalitenin BMI
  katsayısının KÜÇÜLMESİNİ bekliyorum (tat/palatabilite yolu gerçekse, bir
  kısmı bununla açıklanacaktır) ama TAMAMEN kaybolmamasını bekliyorum
  (iki mekanizma birbirini dışlamıyor, paralel çalışabilir).
YORUM KURALI: Osmolalite katsayısı diyetsel sodyum/kalori eklenince de
  anlamlı kalırsa, tat/palatabilite karıştırıcısı tek başına açıklama
  değildir. Kaybolursa, VA-25'in "osmotik kilit" iddiası büyük ölçüde
  Bolhuis'in tat-mekanizmasının bir yansıması olabilir.
============================================================================
"""
from __future__ import annotations

import pandas as pd
import numpy as np
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
HAM = nh.KOK / "veri" / "ham"

def biopro_yukle() -> pd.DataFrame:
    # 2005-2018 BIOPRO dosyaları
    dosyalar = ["BIOPRO_D", "BIOPRO_E", "BIOPRO_F", "BIOPRO_G", "BIOPRO_H", "BIOPRO_I", "BIOPRO_J", "P_BIOPRO"]
    parcalar = []
    
    import pyreadstat
    for d in dosyalar:
        hedef = HAM / f"{d}.xpt"
        if hedef.exists():
            for enc in (None, "latin1", "cp1252"):
                try:
                    df, _ = pyreadstat.read_xport(str(hedef), encoding=enc)
                    break
                # hygiene: allow alternative XPT encoding is the fallback
                except Exception:
                    continue
            else:
                continue
            df.columns = [c.upper() for c in df.columns]
            
            # Gerekli sütunlar: SEQN, LBXSNASI (Serum Sodium mmol/L), LBXSOSSI (Serum Osmolality mmol/Kg)
            cols = ["SEQN"]
            if "LBXSNASI" in df.columns:
                cols.append("LBXSNASI")
            if "LBXSOSSI" in df.columns:
                cols.append("LBXSOSSI")
                
            parcalar.append(df[cols])
            
    birl = pd.concat(parcalar, ignore_index=True)
    # Sütunları standartlaştır (hepsi yoksa bile)
    return birl

def egfr_ckdepi2021(scr, yas, kadin):
    """CKD-EPI 2021, ırk içermeyen. (va07_klotho.py ile aynı formül.)"""
    k = np.where(kadin == 1, 0.7, 0.9)
    a = np.where(kadin == 1, -0.241, -0.302)
    mn = np.minimum(scr / k, 1) ** a
    mx = np.maximum(scr / k, 1) ** -1.200
    return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)


def hazirla() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    biopro = biopro_yukle()

    df = vt.merge(biopro, on="SEQN", how="inner")

    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & (df.BMI > 0)]
    df = df[df.LBXSNASI.notna() & (df.LBXSNASI > 120) & (df.LBXSNASI < 160)]  # Uç değerleri filtrele
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]

    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    if "KREATININ" in df.columns:
        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)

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
    print("VA-25: VAZOPRESSİN VEKİLİ OLARAK SERUM SODYUMU × BMI")
    print("=" * 78)
    df = hazirla()
    
    print("\nBİRİNCİL SONLANIM: BMI ~ Serum Sodyumu + Yaş + Kadın")
    m1, n1 = model_wls(df, "BMI", ["LBXSNASI", "YAS", "KADIN"])
    print("-" * 78)
    print(m1.summary().tables[1])
    
    if "LBXSOSSI" in df.columns and df["LBXSOSSI"].notna().sum() > 1000:
        print("\nALTERNATİF SONLANIM: BMI ~ Serum Osmolalitesi + Yaş + Kadın")
        m2, n2 = model_wls(df, "BMI", ["LBXSOSSI", "YAS", "KADIN"])
        print("-" * 78)
        print(m2.summary().tables[1])
        
        print("\nKONTROLLÜ SONLANIM: BMI ~ Serum Osmolalitesi + HbA1c + Yaş + Kadın")
        if "HBA1C" in df.columns:
            m3, n3 = model_wls(df, "BMI", ["LBXSOSSI", "HBA1C", "YAS", "KADIN"])
            print("-" * 78)
            print(m3.summary().tables[1])

        if "EGFR" in df.columns and df.EGFR.notna().sum() > 1000:
            print("\n" + "=" * 78)
            print("EK — eGFR KONTROLLÜ TEST (2026-09-26, Büyük Sentez öncesi zorunlu)")
            print("=" * 78)
            print("\nBMI ~ Serum Osmolalitesi + eGFR + Yaş + Kadın")
            m4, n4 = model_wls(df, "BMI", ["LBXSOSSI", "EGFR", "YAS", "KADIN"])
            print("-" * 78); print(f"n={n4}"); print(m4.summary().tables[1])

            print("\nBMI ~ Serum Osmolalitesi + eGFR + HbA1c + Yaş + Kadın (en katı)")
            if "HBA1C" in df.columns:
                m5, n5 = model_wls(df, "BMI", ["LBXSOSSI", "EGFR", "HBA1C", "YAS", "KADIN"])
                print("-" * 78); print(f"n={n5}"); print(m5.summary().tables[1])

        # ---------------- TAT/PALATABİLİTE KARIŞTIRICISI TESTİ ---------------- #
        diyet = diyet_yukle()
        df2 = df.merge(diyet, on="SEQN", how="inner")
        df2 = df2[df2.DR1TKCAL.notna() & (df2.DR1TKCAL > 0) & df2.DR1TSODI.notna()]
        print(f"\n{'=' * 78}\nEK — TAT/PALATABİLİTE KARIŞTIRICISI TESTİ (2026-09-27, n={len(df2):,})\n{'=' * 78}")

        print("\nBMI ~ Serum Osmolalitesi + Diyet Sodyumu + Toplam Kalori + Yaş + Kadın")
        m6, n6 = model_wls(df2, "BMI", ["LBXSOSSI", "DR1TSODI", "DR1TKCAL", "YAS", "KADIN"])
        print("-" * 78); print(f"n={n6}"); print(m6.summary().tables[1])

        if "EGFR" in df2.columns and "HBA1C" in df2.columns:
            print("\nBMI ~ Serum Osmolalitesi + Diyet Sodyumu + Toplam Kalori + eGFR + HbA1c + Yaş + Kadın (en katı)")
            m7, n7 = model_wls(df2, "BMI", ["LBXSOSSI", "DR1TSODI", "DR1TKCAL", "EGFR", "HBA1C", "YAS", "KADIN"])
            print("-" * 78); print(f"n={n7}"); print(m7.summary().tables[1])


def diyet_yukle() -> pd.DataFrame:
    """DR1TOT (diyet 1. gün toplamları) dosyalarından DR1TSODI (mg) ve DR1TKCAL çeker."""
    import pyreadstat
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar = []
    for harf in harfler:
        hedef = HAM / f"DR1TOT_{harf}.xpt"
        if not hedef.exists():
            continue
        try:
            df, _ = pyreadstat.read_xport(str(hedef))
            df.columns = [c.upper() for c in df.columns]
            cols = ["SEQN"]
            if "DR1TSODI" in df.columns:
                cols.append("DR1TSODI")
            if "DR1TKCAL" in df.columns:
                cols.append("DR1TKCAL")
            if len(cols) == 3:
                parcalar.append(df[cols])
        # hygiene: allow optional file: a missing cycle is expected
        except Exception:
            continue
    if not parcalar:
        return pd.DataFrame(columns=["SEQN", "DR1TSODI", "DR1TKCAL"])
    return pd.concat(parcalar, ignore_index=True).drop_duplicates("SEQN")


if __name__ == "__main__":
    main()
