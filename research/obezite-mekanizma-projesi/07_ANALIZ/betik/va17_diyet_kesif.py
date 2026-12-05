"""
VA-17b ÖN KEŞİF — NHANES diyet dosyalarında niasin var mı, hangi adla?

Beklenen tuzak (GUIDELINE / INDEX §4.3 deseni):
  1999-2002 : DRXTOT  + DRXTNIAC / DRXTKCAL   (tek geri çağırma günü)
  2003+     : DR1TOT  + DR1TNIAC / DR1TKCAL   (1. gün)  — ayrıca DR2TOT (2. gün)
  Diyet ağırlığı MEC ağırlığından FARKLI: WTDRD1 (1. gün), WTDR2D (2 gün).
  Diyet ağırlığı kullanılmazsa varyans tahmini yanlış olur.

Bu betik yalnızca KEŞİF yapar; hiçbir sonuç üretmez.
"""
from __future__ import annotations

import nhanes as nh

ADAYLAR = ["DR1TOT", "DRXTOT", "DSQTOT", "DSQIDS"]
ARANAN = ("NIAC", "KCAL", "WTDR", "WTDRD", "FOLA", "FA", "VB1", "VB2", "THIA", "RIBO")


def main():
    print("=" * 78)
    print("VA-17b ÖN KEŞİF — diyet dosyaları ve niasin sütunları")
    print("=" * 78)

    for temel in ADAYLAR:
        print(f"\n### {temel}")
        for d in nh.DONGULER:
            try:
                df = nh.yukle(temel, d)
            except Exception as e:
                print(f"  {d.ad:14s} HATA: {type(e).__name__}")
                continue
            if df is None:
                print(f"  {d.ad:14s} —")
                continue
            ilgili = sorted({c for c in df.columns if any(a in c for a in ARANAN)})
            print(f"  {d.ad:14s} n={len(df):6d}  ilgili: {ilgili[:14]}")


if __name__ == "__main__":
    main()
