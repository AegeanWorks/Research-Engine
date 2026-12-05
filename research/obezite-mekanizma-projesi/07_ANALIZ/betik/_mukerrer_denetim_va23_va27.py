"""
Teşhis: VA-23 ve VA-27'nin analitik örnekleminde 2017-2018 (J) ve 2017-Mar2020 (P_)
satırları birlikte var mı? (İkisi birlikte varsa aynı kişiler iki SEQN ile çift sayılıyor.)
Her betiğin örneklem kurma mantığı burada aynen tekrarlanır ve DONGU dağılımı sayılır.
"""
from __future__ import annotations
import pandas as pd
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
vucut = pd.read_parquet(GENIS / "vucut.parquet")
print("vucut.parquet DONGU sütunu var mı:", "DONGU" in vucut.columns)
if "DONGU" in vucut.columns:
    print(vucut[vucut.DXXNKBMD.notna()].DONGU.value_counts().sort_index())

# VA-23/VA-27 tipik kurgusu: vt ⨝ vucut (SEQN), 20-74, gebe değil, femur boynu KMY dolu
m = vt.merge(vucut[["SEQN", "DXXNKBMD"]], on="SEQN", how="inner")
m = m[(m.YAS >= 20) & (m.YAS <= 74) & (m.GEBE != 1) & m.DXXNKBMD.notna()]
print("\nFemur boynu KMY'li analitik örneklem, DONGU dağılımı:")
print(m.DONGU.value_counts().sort_index())
iki = m.DONGU.isin(["2017-2018", "2017-Mar2020"])
print(f"\n2017-2018 satırı: {(m.DONGU=='2017-2018').sum():,}  |  2017-Mar2020 satırı: {(m.DONGU=='2017-Mar2020').sum():,}")
print("ÇİFT SAYIM RİSKİ:", "VAR" if ((m.DONGU == '2017-2018').sum() > 0 and (m.DONGU == '2017-Mar2020').sum() > 0) else "YOK")
