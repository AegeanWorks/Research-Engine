"""
VA-06b · KİLO DÖNGÜSÜ (WEIGHT CYCLING) VE İNFLAMASYON (CRP)
Birleşik NHANES 2005-2018 (WHQ Anket Verisi ile)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Yo-yo diyeti veya kilo döngüsü (kilo verip geri alma), metabolik hasarın ve
  sistemik inflamasyonun (CRP) bağımsız bir yordayıcısı mıdır?

MANTIK
  Obezitenin zararı sadece taşınan sabit yağ kütlesinden değil, o kütlenin
  sürekli genişleyip büzülmesiyle (yağ hücresi ölümü, fibrozis, makrofaj
  infiltrasyonu) oluşan "tamirat" hasarından kaynaklanıyor olabilir.
  WHQ anketinde kişinin "şimdiye kadarki en yüksek kilosu" (WHD140) ile 
  "şu anki kilosu" (WHD020) arasındaki fark, kilo döngüsünün/hasarın vekilidir.

BİRİNCİL SONLANIM
  - CRP ~ (En Yüksek Kilo - Şu Anki Kilo) + Şu Anki BMI + Yaş + Kadın
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - (En Yüksek Kilo - Şu Anki Kilo) farkı pozitif ve anlamlı ise:
    Kişinin mevcut ağırlığından bağımsız olarak, geçmişte ne kadar kilo verip 
    geri aldığı (ya da ne kadar dalgalandığı) inflamasyonu artırır.
============================================================================
"""
from __future__ import annotations
import pandas as pd
import istatistik as sm
import nhanes as nh
import pyreadstat

BIRLESIK = nh.KOK / "veri" / "birlesik"
HAM = nh.KOK / "veri" / "ham"

def whq_yukle() -> pd.DataFrame:
    dosyalar = ["WHQ_D", "WHQ_E", "WHQ_F", "WHQ_G", "WHQ_H", "WHQ_I", "WHQ_J"]
    parcalar = []
    
    for d in dosyalar:
        hedef = HAM / f"{d}.xpt"
        if not hedef.exists():
            url = f"https://wwwn.cdc.gov/Nchs/Nhanes/{d.split('_')[1] if len(d.split('_'))>1 else ''}/{d}.XPT"
            try:
                nh._indir_buyuk(url, hedef)
            # hygiene: allow optional file: a missing cycle is expected
            except:
                continue
                
        if hedef.exists():
            for enc in (None, "latin1", "cp1252"):
                try:
                    df, _ = pyreadstat.read_xport(str(hedef), encoding=enc)
                    df.columns = [c.upper() for c in df.columns]
                    # WHD020: Current weight (lbs)
                    # WHD140: Greatest weight (lbs)
                    cols = ["SEQN"]
                    if "WHD020" in df.columns: cols.append("WHD020")
                    if "WHD140" in df.columns: cols.append("WHD140")
                    if len(cols) == 3:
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
    print("VA-06b: KİLO DÖNGÜSÜ VE İNFLAMASYON (CRP)")
    print("=" * 78)
    
    whq = whq_yukle()
    if whq.empty:
        print("WHQ anket verileri indirilemedi.")
        return
        
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    df = vt.merge(whq, on="SEQN", how="inner")
    
    # Kilo lbs -> kg (yaklaşık)
    # Temizleme: 7777, 9999 gibi reddedilen/bilinmeyen kodlar atılır
    df = df[(df.WHD020 < 1000) & (df.WHD140 < 1000)]
    df["KG_MEVCUT"] = df.WHD020 * 0.453592
    df["KG_ZIRVE"] = df.WHD140 * 0.453592
    
    # Delta (Zirveden ne kadar düşmüş = Hasar/Dalgalanma vekili)
    df["KILO_FARK"] = df.KG_ZIRVE - df.KG_MEVCUT
    df = df[df.KILO_FARK >= 0] # Zirve kilosu mevcut kilodan büyük/eşit olmalı
    
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.CRP_MGL.notna() & df.BMI.notna() & df.W_MEC.notna()]
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    sub = df[["CRP_MGL", "KILO_FARK", "BMI", "YAS", "KADIN", "W_MEC", "KUME"]].dropna()
    print(f"Örneklem büyüklüğü: {len(sub):,}")
    
    X_cols = ["KILO_FARK", "BMI", "YAS", "KADIN"]
    X = sm.add_constant(sub[X_cols])
    
    m = sm.WLS(sub["CRP_MGL"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nBİRİNCİL SONLANIM: CRP ~ (Zirve - Mevcut Kilo) + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m.summary().tables[1])

if __name__ == "__main__":
    main()
