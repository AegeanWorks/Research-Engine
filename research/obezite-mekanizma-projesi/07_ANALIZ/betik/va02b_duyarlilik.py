"""
VA-02b · DUYARLILIK VE GÜVEN ARALIKLARI
Birincil sonlanımın (R = Δp95/Δp50) sağlamlığı.

Önceden belirlenmiş duyarlılık soruları (veri görülmeden yazıldı):
  D1. R, bitiş döngüsü seçimine duyarlı mı?
      (2021-2023'ün muayene yanıt oranı %25.7 — Tur 01 B1 uyarısı)
  D2. R'nin tasarım-duyarlı güven aralığı 1'i içeriyor mu?
      1'i içermiyorsa rijit kayma reddedilir.
  D3. Dağılım orantısal olarak mı genişliyor (ölçek etkisi) yoksa
      göreli dağılım da mı artıyor? -> varyasyon katsayısı (CV) eğilimi.
  D4. Log-BMI ölçeğinde kayma rijit mi? (çarpımsal model testi)
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh
from va02_bmi_dagilim import veri_hazirla, YUZDELIKLER

N_BOOT = 600
TOHUM = 20260921


def _agirlikli_yuzdelik_tek(x, w, q):
    return float(nh.agirlikli_yuzdelik(x, w, q))


def R_bootstrap(df, ilk_dongu, son_dongu, cins, n_boot=N_BOOT):
    """R = Δp95/Δp50 için tabakalı bootstrap GA."""
    rng = np.random.default_rng(TOHUM)
    alt = df[(df.RIAGENDR == cins) & (df.DONGU.isin([ilk_dongu, son_dongu]))]
    Rs, dp50s, dp95s = [], [], []
    for _ in range(n_boot):
        parcalar = []
        for (_d, _s), g in alt.groupby(["DONGU", "SDMVSTRA"], observed=True):
            psu = g.SDMVPSU.unique()
            if len(psu) < 2:
                parcalar.append(g); continue
            sec = rng.choice(psu, size=len(psu), replace=True)
            parcalar.append(pd.concat([g[g.SDMVPSU == p] for p in sec]))
        o = pd.concat(parcalar)
        a = o[o.DONGU == ilk_dongu]; b = o[o.DONGU == son_dongu]
        if len(a) < 50 or len(b) < 50:
            continue
        d50 = (_agirlikli_yuzdelik_tek(b.BMXBMI, b.W, .50)
               - _agirlikli_yuzdelik_tek(a.BMXBMI, a.W, .50))
        d95 = (_agirlikli_yuzdelik_tek(b.BMXBMI, b.W, .95)
               - _agirlikli_yuzdelik_tek(a.BMXBMI, a.W, .95))
        dp50s.append(d50); dp95s.append(d95)
        if abs(d50) > 1e-9:
            Rs.append(d95 / d50)
    Rs = np.asarray(Rs); Rs = Rs[np.isfinite(Rs)]
    return {
        "R_ort": float(np.mean(Rs)) if Rs.size else np.nan,
        "R_alt": float(np.percentile(Rs, 2.5)) if Rs.size else np.nan,
        "R_ust": float(np.percentile(Rs, 97.5)) if Rs.size else np.nan,
        "P(R>1)": float(np.mean(Rs > 1)) if Rs.size else np.nan,
        "P(R>2)": float(np.mean(Rs > 2)) if Rs.size else np.nan,
        "n_boot": int(Rs.size),
    }


def main():
    df = veri_hazirla()
    ilk = "1999-2000"
    adaylar = ["2015-2016", "2017-2018", "2017-Mar2020", "2021-2023"]

    # ---- D1: bitiş döngüsü duyarlılığı --------------------------------- #
    print("\n" + "=" * 78)
    print("D1 · BİTİŞ DÖNGÜSÜ DUYARLILIĞI  (başlangıç: 1999-2000)")
    print("=" * 78)
    satirlar = []
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        for son in adaylar:
            a = df[(df.RIAGENDR == cins) & (df.DONGU == ilk)]
            b = df[(df.RIAGENDR == cins) & (df.DONGU == son)]
            if len(b) == 0:
                continue
            q = [.05, .50, .95]
            pa = nh.agirlikli_yuzdelik(a.BMXBMI, a.W, q)
            pb = nh.agirlikli_yuzdelik(b.BMXBMI, b.W, q)
            d = pb - pa
            satirlar.append({"cinsiyet": ad, "son_dongu": son,
                             "d_p5": d[0], "d_p50": d[1], "d_p95": d[2],
                             "R": d[2] / d[1] if d[1] else np.nan})
    d1 = pd.DataFrame(satirlar)
    print(d1.to_string(index=False, float_format=lambda v: f"{v:8.3f}"))
    d1.to_csv(nh.CIKTI / "va02b_D1_bitis_duyarliligi.csv", index=False, encoding="utf-8")

    # ---- D2: bootstrap GA ---------------------------------------------- #
    print("\n" + "=" * 78)
    print(f"D2 · R İÇİN TABAKALI BOOTSTRAP GA  ({N_BOOT} tekrar)")
    print("=" * 78)
    satirlar = []
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        for son in ("2017-Mar2020", "2021-2023"):
            r = R_bootstrap(df, ilk, son, cins)
            r.update({"cinsiyet": ad, "son_dongu": son})
            satirlar.append(r)
            print(f"{ad:6s} 1999-2000 -> {son:13s}  "
                  f"R = {r['R_ort']:5.2f}  [{r['R_alt']:5.2f}, {r['R_ust']:5.2f}]  "
                  f"P(R>1) = {r['P(R>1)']:.3f}  P(R>2) = {r['P(R>2)']:.3f}")
    pd.DataFrame(satirlar).to_csv(nh.CIKTI / "va02b_D2_bootstrap.csv",
                                  index=False, encoding="utf-8")

    # ---- D3: varyasyon katsayısı --------------------------------------- #
    print("\n" + "=" * 78)
    print("D3 · VARYASYON KATSAYISI (CV = SD/ortalama) EĞİLİMİ")
    print("=" * 78)
    import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py
    satirlar = []
    for (dongu, cins), g in df.groupby(["DONGU", "RIAGENDR"], observed=True):
        x, w = g.BMXBMI.values, g.W.values
        mu = nh.agirlikli_ortalama(x, w)
        sd = np.sqrt(nh.agirlikli_moment(x, w, 2))
        satirlar.append({"dongu": dongu, "orta_nokta": g.ORTA_NOKTA.iloc[0],
                         "cinsiyet": "Erkek" if cins == 1 else "Kadın",
                         "ortalama": mu, "sd": sd, "cv": sd / mu})
    cv = pd.DataFrame(satirlar).sort_values(["cinsiyet", "orta_nokta"])
    for ad, g in cv.groupby("cinsiyet", observed=True):
        X = sm.add_constant(g.orta_nokta.values.astype(float))
        m = sm.OLS(g.cv.values.astype(float), X).fit()
        print(f"{ad:6s}  CV {g.cv.iloc[0]:.4f} -> {g.cv.iloc[-1]:.4f}   "
              f"eğim/10yıl = {m.params[1]*10:+.4f}  p = {m.pvalues[1]:.4f}  "
              f"r² = {m.rsquared:.3f}")
    cv.to_csv(nh.CIKTI / "va02b_D3_cv.csv", index=False, encoding="utf-8")

    # ---- D4: log ölçeğinde rijit mi? ----------------------------------- #
    print("\n" + "=" * 78)
    print("D4 · LOG-BMI ÖLÇEĞİNDE KAYMA  (çarpımsal model testi)")
    print("   Rijit çarpımsal model doğruysa Δln(BMI) tüm yüzdeliklerde EŞİT olmalı")
    print("=" * 78)
    satirlar = []
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        a = df[(df.RIAGENDR == cins) & (df.DONGU == ilk)]
        b = df[(df.RIAGENDR == cins) & (df.DONGU == "2017-Mar2020")]
        q = [p / 100 for p in YUZDELIKLER]
        pa = nh.agirlikli_yuzdelik(a.BMXBMI, a.W, q)
        pb = nh.agirlikli_yuzdelik(b.BMXBMI, b.W, q)
        dln = np.log(pb) - np.log(pa)
        s = {"cinsiyet": ad}
        s.update({f"dln_p{p}": v for p, v in zip(YUZDELIKLER, dln)})
        s["oran_p95_p5"] = dln[-1] / dln[0] if dln[0] else np.nan
        satirlar.append(s)
    d4 = pd.DataFrame(satirlar)
    print(d4.to_string(index=False, float_format=lambda v: f"{v:8.4f}"))
    d4.to_csv(nh.CIKTI / "va02b_D4_log.csv", index=False, encoding="utf-8")

    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
