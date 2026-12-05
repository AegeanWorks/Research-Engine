"""
VA-03b · OZMOLALİTE İÇ TUTARLILIK TESTİ — assay kayması mı, biyoloji mi?

Önceden yazılan mantık (veri görülmeden):
  Ölçülen ozmolalite (ozmometre, donma noktası) ile hesaplanan ozmolalite
  (2·Na + glukoz/18 + BUN/2.8; üç ayrı assay) BAĞIMSIZ yöntemlerdir.
  - İkisi de sabit BMI'de aynı yönde ve benzer büyüklükte kayıyorsa
    -> tek bir assay'in kayması olamaz; biyolojik sinyal güçlenir
  - Yalnızca biri kayıyorsa -> o yöntemin kayması muhtemel
  Ayrıca: ozmolal boşluk (ölçülen − hesaplanan) sabit BMI'de değişiyor mu?
  Değişiyorsa ölçülmeyen bir ozmol (ör. laktat, keton, alkol) veya ozmometre
  kayması var demektir.

Ek: Sodyum artışı BMI dilimlerinin HEPSİNDE mi? (etkileşim p=0.91 idi; dilim
düzeyinde doğrulama)
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh
from va03_biyobelirtec_sekuler import hazirla, model


def main():
    print("=" * 78); print("VA-03b · OZMOLALİTE İÇ TUTARLILIK"); print("=" * 78)
    vt = hazirla()
    vt["OZM_HESAP"] = 2 * vt.SODYUM + vt.GLUKOZ_RASTGELE / 18.0 + vt.BUN / 2.8
    vt["OZM_BOSLUK"] = vt.OZMOLALITE - vt.OZM_HESAP

    print("\nSabit BMI + yaş + cinsiyet, yıl etkisi (10 yıl başına):")
    for y in ("OZMOLALITE", "OZM_HESAP", "OZM_BOSLUK", "SODYUM", "GLUKOZ_RASTGELE", "BUN", "KLORUR", "POTASYUM", "BIKARBONAT"):
        m, n = model(vt, y, "W_MEC", False)
        b, se, p = m.params["YIL10"], m.bse["YIL10"], m.pvalues["YIL10"]
        print(f"  {y:16s} n={n:6d}  {b:+7.3f} ± {se:.3f}   p={p:.4f}")

    print("\nDöngü başına ağırlıklı ortalama (yaş 20-74):")
    satirlar = []
    for dongu, g in vt.groupby("DONGU", observed=True):
        g = g[g.OZMOLALITE.notna() & g.OZM_HESAP.notna() & (g.W_MEC > 0)]
        satirlar.append({"dongu": dongu, "orta": g.ORTA_NOKTA.iloc[0], "n": len(g),
                         "ozm_olcum": nh.agirlikli_ortalama(g.OZMOLALITE, g.W_MEC),
                         "ozm_hesap": nh.agirlikli_ortalama(g.OZM_HESAP, g.W_MEC),
                         "bosluk": nh.agirlikli_ortalama(g.OZM_BOSLUK, g.W_MEC),
                         "sodyum": nh.agirlikli_ortalama(g.SODYUM, g.W_MEC),
                         "klorur": nh.agirlikli_ortalama(g.KLORUR, g.W_MEC)})
    t = pd.DataFrame(satirlar).sort_values("orta")
    print(t.to_string(index=False, float_format=lambda v: f"{v:8.2f}"))
    t.to_csv(nh.CIKTI / "va03b_ozmolalite_dongu.csv", index=False, encoding="utf-8")

    print("\nSodyum: BMI dilimine göre yıl etkisi (10 yıl), yaş + cinsiyet sabit")
    for dilim, (lo, hi) in {"<25": (0, 25), "25-30": (25, 30), "30-35": (30, 35), "≥35": (35, 100)}.items():
        sub = vt[(vt.BMI >= lo) & (vt.BMI < hi)]
        m, n = model(sub, "SODYUM", "W_MEC", False)
        print(f"  BMI {dilim:6s} n={n:6d}  {m.params['YIL10']:+.3f} ± {m.bse['YIL10']:.3f}  p={m.pvalues['YIL10']:.4f}")

    print("\nÜrik asit: BMI dilimine göre yıl etkisi (10 yıl)")
    for dilim, (lo, hi) in {"<25": (0, 25), "25-30": (25, 30), "30-35": (30, 35), "≥35": (35, 100)}.items():
        sub = vt[(vt.BMI >= lo) & (vt.BMI < hi)]
        m, n = model(sub, "URIK_ASIT", "W_MEC", False)
        print(f"  BMI {dilim:6s} n={n:6d}  {m.params['YIL10']:+.3f} ± {m.bse['YIL10']:.3f}  p={m.pvalues['YIL10']:.4f}")


if __name__ == "__main__":
    main()
