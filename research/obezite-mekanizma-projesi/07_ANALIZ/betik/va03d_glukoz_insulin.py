"""
VA-03d · GLUKOZ-İNSÜLİN ÇAPRAZ GEÇİŞİ (INTERACTION)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  İnsülin direncinin erken safhalarında (normoglisemi ama hiperinsülinemi)
  adipozite (yağlanma) artarken, geç safhalarında (hiperglisemi ve beta-hücre
  tükenişi/hipoinsülinemi) kilo kaybı görülebilir. Glukoz ve İnsülin'in BMI
  üzerindeki etkisi birbirine bağımlı mıdır (çapraz geçiş / interaction)?

MANTIK
  Eğer insülin yağ depolayan ana hormonsa, insülin arttıkça BMI artmalıdır.
  Ancak glukoz da artarsa (diyabetik aşama), insülinin yağ depolayıcı etkisi
  "bozulmuş glukoz toleransı" veya doku direnci nedeniyle zayıflayabilir mi?
  Interaction (Glukoz x İnsülin) teriminin katsayısı test edilecektir.

BİRİNCİL SONLANIM
  - BMI ~ GLUKOZ_AC * INSULIN + Yaş + Kadın
  - WLS (Weights: W_MEC), cluster robust SE.

YORUM KURALI
  - Etkileşim terimi (GLUKOZ_AC:INSULIN) negatif ve anlamlı ise:
    Glukoz yükseldikçe insülinin obezojenik etkisi zayıflar (Çapraz geçiş).
============================================================================
"""
from __future__ import annotations
import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"

def main():
    print("=" * 78)
    print("VA-03d: GLUKOZ-İNSÜLİN ÇAPRAZ GEÇİŞİ (INTERACTION)")
    print("=" * 78)
    
    df = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & df.GLUKOZ_ACLIK.notna() & df.INSULIN.notna() & df.W_MEC.notna()]
    
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    
    # Çapraz geçiş terimi
    df["GLU_INS"] = df.GLUKOZ_ACLIK * df.INSULIN
    
    sub = df[["BMI", "GLUKOZ_ACLIK", "INSULIN", "GLU_INS", "YAS", "KADIN", "W_MEC", "KUME"]].dropna()
    print(f"Örneklem büyüklüğü: {len(sub):,}")
    
    X_cols = ["GLUKOZ_ACLIK", "INSULIN", "GLU_INS", "YAS", "KADIN"]
    X = sm.add_constant(sub[X_cols])
    
    m = sm.WLS(sub["BMI"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("-" * 78)
    print(m.summary().tables[1])

if __name__ == "__main__":
    main()
