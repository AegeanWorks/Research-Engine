"""
VA-02c · CAP (HEPATİK STEATOZ) × DXA YAĞ KÜTLESİ × DİYET
Birleşik NHANES 2017-2018 (DXA ve FibroScan Kesişimi)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  VA-24'te steatozun (CAP) asıl belirleyicisinin makrobesinler değil BMI
  olduğunu bulduk. Ancak BMI, kas kütlesi ile yağ kütlesini ayırmaz. Eğer BMI
  yerine doğrudan Android (Göbek) Yağ Kütlesini (DXXANFM) veya Visseral Yağ
  Kütlesini (DXXVFATM) kontrol edersek, şeker/karbonhidrat alımının steatoz 
  üzerindeki "bağımsız" etkisi görünür hale gelir mi?

MANTIK
  BMI kası da içerdiği için, adipozitenin tam vekil markerı değildir. Belki
  de aynı yağ kütlesine sahip iki kişiden şekeri fazla tüketenin karaciğeri
  daha yağlıdır. DXA ile yağ kütlesi (DXXANFM) sabitlendiğinde H02/H03 hipotezi
  geçerlilik kazanabilir.

BİRİNCİL SONLANIM (tek)
  - LUXCAPM (CAP) ~ Kcal + %Karb + %Şeker + DXXANFM (Android Yağ) + Yaş + Kadın
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - Karbonhidrat veya Şeker yüzdesi katsayısı pozitif ve anlamlı (p < 0.05) ise:
    Yağ kütlesinden bağımsız diyet komposizyonu karaciğeri yağlandırır.
  - Sadece DXA Yağ Kütlesi ve Toplam Kalori anlamlı, diyet yüzdeleri null ise: 
    Steatoz doğrudan merkezi adipozitenin sonucudur.
============================================================================
"""
from __future__ import annotations

import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

def hazirla() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "LUXCAPM", "DXXANFM", "DXXVFATM"]]
    diyet = pd.read_parquet(GENIS / "diyet.parquet")[["SEQN", "DR1TKCAL", "DR1TPROT", "DR1TCARB", "DR1TTFAT", "DR1TSUGR"]]
    
    df = vt.merge(vucut, on="SEQN", how="inner").merge(diyet, on="SEQN", how="inner")
    
    # Geçerli verisi olanlar (2017-2018)
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.LUXCAPM.notna() & df.DXXANFM.notna() & df.DR1TKCAL.notna() & (df.DR1TKCAL > 500)]
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    
    # Makrobesin yüzdeleri (1g karb/protein = 4 kcal, 1g yağ = 9 kcal)
    df["PCT_KARB"] = (df.DR1TCARB * 4) / df.DR1TKCAL * 100
    df["PCT_SEKER"] = (df.DR1TSUGR * 4) / df.DR1TKCAL * 100
    df["PCT_YAG"] = (df.DR1TTFAT * 9) / df.DR1TKCAL * 100
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # DXA Yağ gram cinsinden, kg'a çevirelim
    df["DXXANFM_KG"] = df.DXXANFM / 1000.0
    if df.DXXVFATM.notna().sum() > 0:
        df["DXXVFATM_KG"] = df.DXXVFATM / 1000.0
    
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
    print("VA-02c: CAP × DXA ANDROİD YAĞ KÜTLESİ × DİYET YÜZDELERİ")
    print("=" * 78)
    df = hazirla()
    
    if len(df) < 100:
        print("DXA (DXXANFM) ve FibroScan (LUXCAPM) aynı anda ölçülen yeterli kişi yok.")
        return
        
    print("\nBİRİNCİL SONLANIM: CAP ~ Android Yağ (kg) + Kcal + %Karb + %Şeker")
    m1, _ = model_wls(df, "LUXCAPM", ["DXXANFM_KG", "DR1TKCAL", "PCT_KARB", "PCT_SEKER", "YAS", "KADIN"])
    print("-" * 78)
    print(m1.summary().tables[1])

if __name__ == "__main__":
    main()
