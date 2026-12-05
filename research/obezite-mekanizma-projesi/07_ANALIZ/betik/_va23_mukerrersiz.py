"""
VA-23 yeniden hesaplama: KANONIK_SERI filtresiyle (2017-2018 J satırları çıkarılır,
çünkü aynı katılımcılar 2017-Mar2020 P_ içinde ikinci bir SEQN ile zaten var).
Önceki (filtresiz) sonuç: YIL10 = -0.0187 (KILO modeli), eGFR ile -0.0173, ikisi p<0.0001.
Öngörü (K13): Seküler eğilim eğimi biraz değişir (en son zaman noktası artık çift
ağırlıklı değil), ama yön ve anlamlılık korunur.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"


def egfr_ckdepi2021(scr, yas, kadin):
    k = np.where(kadin == 1, 0.7, 0.9)
    a = np.where(kadin == 1, -0.241, -0.302)
    return 142 * np.minimum(scr / k, 1) ** a * np.maximum(scr / k, 1) ** -1.200 \
        * 0.9938 ** yas * np.where(kadin == 1, 1.012, 1.0)


def kur(kanonik: bool) -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "DXXNKBMD"]]
    df = vt.merge(vucut, on="SEQN", how="inner")
    if kanonik:
        df = df[df.KANONIK_SERI]
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.KILO.notna() & (df.KILO > 0) & df.BMI.notna() & (df.BMI > 0)]
    df = df[df.DXXNKBMD.notna() & (df.DXXNKBMD > 0) & df.W_MEC.notna() & (df.W_MEC > 0)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 2005.5) / 10.0
    df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
    return df


def fit(df, xs, etiket):
    d = df[["DXXNKBMD", "W_MEC", "KUME"] + xs].dropna()
    X = sm.add_constant(d[xs])
    m = sm.WLS(d.DXXNKBMD.values, X, weights=d.W_MEC.values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    ort = np.average(d.DXXNKBMD, weights=d.W_MEC)
    b = m.params["YIL10"]
    lo, hi = m.conf_int().loc["YIL10"]
    print(f"  {etiket:44s} n={len(d):6,d}  YIL10={b:+.4f} [{lo:+.4f},{hi:+.4f}] p={m.pvalues['YIL10']:.2e}  "
          f"= {b/ort*100:+.2f}%/10y (ort KMY {ort:.3f})")


for kan in (False, True):
    df = kur(kan)
    lab = "KANONIK (çift sayımsız)" if kan else "ESKİ (çift sayım dahil)"
    print(f"\n{lab}: DONGU dağılımı: " + ", ".join(f"{k}={v}" for k, v in df.DONGU.value_counts().sort_index().items()))
    fit(df, ["KILO", "YAS", "KADIN", "YIL10"], f"{lab} | KILO modeli")
    fit(df, ["KILO", "EGFR", "YAS", "KADIN", "YIL10"], f"{lab} | KILO + eGFR")
