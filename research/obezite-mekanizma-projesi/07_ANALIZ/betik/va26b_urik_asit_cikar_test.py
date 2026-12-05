"""
VA-26b · OSMOLALİTE VE ÜRİK ASİT (REDÜKTİF STRES DOĞRULAMASI)
NHANES 2005-2018 BIOPRO Verisi ile

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Yüksek kan osmolalitesi (susuzluk/tuzluluk), hücreleri poliol yolağını 
  çalıştırmaya zorlayarak früktoz üretimine ve dolayısıyla hücresel ATP 
  tüketimine / Ürik Asit artışına neden olur mu?

MANTIK
  GGT analizinde (VA-26) ters nedensellik (üre çöküşü) tuzağına düştük. 
  Ancak Ürik Asit (LBXSUA), früktoz metabolizmasının ve redüktif stresin (NADH)
  doğrudan ve saf bir atık ürünüdür. Eğer osmolalite, adipoziteden (BMI) 
  bağımsız olarak Ürik Asit'i artırıyorsa, Poliol yolağının "kilo yaptıran" 
  (Vazopressin+Früktoz) mekanizması doğrulanacaktır.

BİRİNCİL SONLANIM
  - Ürik Asit (LBXSUA) ~ Osmolalite + BMI + Yaş + Kadın
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - Osmolalite katsayısı pozitif ve anlamlı ise (p < 0.05):
    Hiperosmolalite, obeziteden bağımsız olarak hücreleri früktoz üretmeye
    ve redüktif strese girmeye zorluyor (Poliol yolağı AKTİF).

============================================================================
EK — eGFR KONTROLLÜ TEST VE JOHNSON HİPOTEZİ BAĞLAMI (2026-09-27, Tur 22,
bkz. 01_SORULAR/tur-22-osmolalite-mudahaleler-hibernasyon.md)
============================================================================
BAĞLAM: Bu betik 2026-09-25'te yazılmış ama hiç çalıştırılıp raporlanmamıştı
  (VA-26 üç-yönlü ID çakışmasının üçüncü, hiç kapanmamış kolu — bkz. INDEX
  §6h). Ürik asit, Richard Johnson/Miguel Lanaspa grubunun früktoz-hayatta-
  kalma hipotezinde (JCI Insight 2020, PNAS 2018) kullandığı asıl belirteçtir
  — GGT'den (VA-26-OSM'de zaten ters yönde çıkmıştı) daha früktoz-metabolizma-
  özgüldür. Ürik asit böbrekten atılır — VA-07/klotho ve VA-34 emsali gereği
  eGFR kontrolü zorunlu.
ÖNGÖRÜ (K13): VA-34'te (diyet soda → ürik asit, aynı yön testi farklı
  maruziyetle) eGFR eklenince ilişki KÜÇÜLMEDİ, GÜÇLENDİ (beklenenin aksine).
  Aynı örüntüyü burada da bekliyorum: osmolalite katsayısının eGFR ile
  neredeyse değişmemesini veya güçlenmesini bekliyorum.
YORUM KURALI: Üç kademeli — (a) anlamsız/ters → poliol yolağı bu düzeyde
  desteklenmiyor; (b) anlamlı+pozitif, eGFR ile küçülüyor/kayboluyor → böbrek
  fonksiyonu vekili, poliol yolağı iddiası zayıf; (c) anlamlı+pozitif, eGFR
  ile kalıyor → poliol yolağı/Johnson hipotezi bu düzeyde destekleniyor.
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

def biopro_yukle() -> pd.DataFrame:
    # 2005-2006 (D) to 2017-2018 (J)
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar = []
    
    for harf in harfler:
        d_adi = f"BIOPRO_{harf}"
        hedef = HAM / f"{d_adi}.xpt"
        
        if not hedef.exists():
            url = f"https://wwwn.cdc.gov/Nchs/Nhanes/200{int(harf > 'E') * 2 + (ord(harf)-68)*2 + 5}-200{int(harf > 'D') * 2 + (ord(harf)-68)*2 + 6}/{d_adi}.XPT"
            # Aslında daha kolay bir URL mapping yapabiliriz:
            # D: 2005-2006
            # E: 2007-2008
            # F: 2009-2010
            # G: 2011-2012
            # H: 2013-2014
            # I: 2015-2016
            # J: 2017-2018
            yil1 = 2005 + (ord(harf) - 68) * 2
            yil2 = yil1 + 1
            url = f"https://wwwn.cdc.gov/Nchs/Nhanes/{yil1}-{yil2}/{d_adi}.XPT"
            try:
                nh._indir_buyuk(url, hedef)
            except Exception as e:
                print(f"İndirme hatası {d_adi}: {e}")
                continue
                
        if hedef.exists():
            for enc in (None, "latin1", "cp1252"):
                try:
                    df, _ = pyreadstat.read_xport(str(hedef), encoding=enc)
                    df.columns = [c.upper() for c in df.columns]
                    cols = ["SEQN"]
                    if "LBXSUA" in df.columns: cols.append("LBXSUA")
                    if len(cols) == 2:
                        parcalar.append(df[cols])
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
    print("VA-26b: OSMOLALİTE VE ÜRİK ASİT (Poliol Yolağı Redüktif Stres)")
    print("=" * 78)
    
    print("Biyokimya (BIOPRO) paneli indiriliyor/yükleniyor...")
    biopro = biopro_yukle()
    if biopro.empty:
        print("Biyokimya verileri bulunamadı.")
        return
        
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    df = vt.merge(biopro, on="SEQN", how="inner")
    
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    
    # Osmolalite hesabı
    na_col = "SODYUM" if "SODYUM" in df.columns else "LBXSNASI"
    bun_col = "BUN" if "BUN" in df.columns else "LBXSBU"
    glu_col = "GLUKOZ_ACLIK" if "GLUKOZ_ACLIK" in df.columns else "LBXSGL"
    
    if na_col in df.columns:
        sodyum = df[na_col]
        bun = df[bun_col] if bun_col in df.columns else 14.0
        glu = df[glu_col] if glu_col in df.columns else 100.0
        df["OSMOLALITE"] = 2 * sodyum + (bun / 2.8) + (glu / 18)
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)

    def egfr_ckdepi2021(scr, yas, kadin):
        k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
        mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
        return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)

    if "KREATININ" in df.columns:
        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)

    kolonlar = ["LBXSUA", "OSMOLALITE", "BMI", "YAS", "KADIN", "W_MEC", "KUME"]
    if "EGFR" in df.columns:
        kolonlar.append("EGFR")
    sub = df[kolonlar].dropna()
    print(f"\nÖrneklem büyüklüğü: {len(sub):,}")

    X_cols = ["OSMOLALITE", "BMI", "YAS", "KADIN"]
    X = sm.add_constant(sub[X_cols])

    m = sm.WLS(sub["LBXSUA"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )

    print("\nSONLANIM 1: Ürik Asit (LBXSUA) ~ Osmolalite + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m.summary().tables[1])

    if "EGFR" in sub.columns:
        print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (2026-09-27, n={len(sub):,})\n{'=' * 78}")
        Xe = sm.add_constant(sub[["OSMOLALITE", "BMI", "EGFR", "YAS", "KADIN"]])
        me = sm.WLS(sub["LBXSUA"].values, Xe, weights=sub["W_MEC"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
        )
        print("\nSONLANIM 1b: Ürik Asit ~ Osmolalite + BMI + eGFR + Yaş + Kadın")
        print("-" * 78)
        print(me.summary().tables[1])

if __name__ == "__main__":
    main()
