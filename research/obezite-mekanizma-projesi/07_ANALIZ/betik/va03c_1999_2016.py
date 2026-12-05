"""
VA-03c · 2017 ANALİZÖR DEĞİŞİMİ ÖNCESİ (1999-2016) — ne kalıyor?

Gerekçe: VA-03b döngü serisinde sodyum/klorür/bikarbonat/ozmolalitede 2017-2018'de
eş zamanlı, zıt yönlü basamak var (Na +1.5, Cl −3). NHANES biyokimya profilini
2017'de yeni analizöre taşıdı. Elektrolit sapması analizör değişiminin klasik
imzasıdır. Test: 1999-2016 (tek cihaz dönemi) ile aynı modeller.

Yorum kuralı (önceden): 1999-2016'da yıl etkisi kayboluyorsa, tam-dönem
"trend"i analizör artefaktıdır. Kalıyorsa biyolojik aday olarak yaşar.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh
from va03_biyobelirtec_sekuler import hazirla, model, BELIRTECLER


def main():
    print("=" * 78); print("VA-03c · YALNIZCA 1999-2016  (analizör değişimi öncesi)"); print("=" * 78)
    vt = hazirla()
    vt = vt[vt.ORTA_NOKTA <= 2016]
    vt["OZM_HESAP"] = 2 * vt.SODYUM + vt.GLUKOZ_RASTGELE / 18.0 + vt.BUN / 2.8
    print(f"1999-2016 alt küme: {len(vt)}")

    hedefler = list(BELIRTECLER.items()) + [("OZM_HESAP", ("W_MEC", False)), ("KLORUR", ("W_MEC", False)),
                                            ("BIKARBONAT", ("W_MEC", False)), ("BUN", ("W_MEC", False))]
    satirlar = []
    print("\nYıl etkisi (10 yıl), sabit BMI + yaş + cinsiyet — 1999-2016:")
    print("-" * 78)
    for y, (w, log) in hedefler:
        if y not in vt.columns:
            continue
        m, n = model(vt, y, w, log)
        b, se, p = m.params["YIL10"], m.bse["YIL10"], m.pvalues["YIL10"]
        txt = f"{(np.exp(b) - 1) * 100:+6.1f}%" if log else f"{b:+7.3f}"
        yildiz = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
        satirlar.append({"belirtec": y, "n": n, "yil10": b, "se": se, "p": p, "etki": txt})
        print(f"  {y:16s} n={n:6d}  {txt:>9s} ± {se:.3f}   p={p:.4f} {yildiz}")
    pd.DataFrame(satirlar).to_csv(nh.CIKTI / "va03c_1999_2016.csv", index=False, encoding="utf-8")

    # Karşılaştırma: tam dönem vs 1999-2016
    tam = pd.read_csv(nh.CIKTI / "va03_sekuler_sabit_bmi.csv")
    print("\nKARŞILAŞTIRMA — yıl katsayısı: tam dönem (1999-2023) vs 1999-2016")
    print("-" * 78)
    kisa = {s["belirtec"]: s for s in satirlar}
    for _, r in tam.iterrows():
        if r.belirtec in kisa:
            k = kisa[r.belirtec]
            oran = k["yil10"] / r.yil10_katsayi if abs(r.yil10_katsayi) > 1e-9 else np.nan
            print(f"  {r.belirtec:13s}  tam {r.yil10_katsayi:+8.4f}   1999-16 {k['yil10']:+8.4f}   "
                  f"oran {oran:5.2f}   p(1999-16)={k['p']:.4f}")


if __name__ == "__main__":
    main()
