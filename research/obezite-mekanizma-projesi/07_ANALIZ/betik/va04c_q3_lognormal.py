"""
VA-04c · Q3 (lognormal) — DAĞILIM GENİŞLEMESİ KÜRESEL Mİ?
ABD kontrolünü geçen yöntemle (va04b) tam analiz. Yorum kuralları va04'ten değişmedi.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

KURESEL = nh.KOK / "veri" / "kuresel"


def main():
    w = pd.read_parquet(KURESEL / "who_bmi_lognormal.parquet")
    w = w[w.SIGMA_LN.notna()]
    fao = pd.read_parquet(KURESEL / "fao_arz.parquet")

    print("=" * 78); print("Q3 (lognormal) — 1980 → 2016"); print("=" * 78)
    sat = []
    for iso, g in w.groupby("ISO3"):
        a = g[g.YIL == 1980]; b = g[g.YIL == 2016]
        if not (len(a) and len(b)):
            continue
        a, b = a.iloc[0], b.iloc[0]
        dmu = b.BMI_ORT - a.BMI_ORT; ds = b.SIGMA_LN - a.SIGMA_LN
        # göreli dispersiyon: CV
        cv_a = a.SIGMA_LN / a.BMI_ORT; cv_b = b.SIGMA_LN / b.BMI_ORT
        sat.append({"ISO3": iso, "mu_1980": a.BMI_ORT, "mu_2016": b.BMI_ORT, "d_mu": dmu,
                    "s_1980": a.SIGMA_LN, "s_2016": b.SIGMA_LN, "d_s": ds,
                    "cv_1980": cv_a, "cv_2016": cv_b, "d_cv": cv_b - cv_a,
                    "oran": ds / dmu if abs(dmu) > 0.3 else np.nan,
                    "p30_1980": a.OBEZ_PCT, "p30_2016": b.OBEZ_PCT,
                    "med_1980": a.MEDYAN_LN, "med_2016": b.MEDYAN_LN})
    q3 = pd.DataFrame(sat)
    q3.to_csv(nh.CIKTI / "va04c_q3_lognormal_ulke.csv", index=False, encoding="utf-8")

    art = q3[q3.d_mu > 0.5].copy()
    print(f"μ'sü >0.5 artan ülke: {len(art)} / {len(q3)}")
    print(f"  σ artan          : {(art.d_s > 0).mean() * 100:5.1f}%")
    print(f"  CV artan         : {(art.d_cv > 0).mean() * 100:5.1f}%   (göreli dispersiyon — sadece ölçek değil)")
    print(f"  Δσ medyan        : {art.d_s.median():+.2f}  [IQR {art.d_s.quantile(.25):+.2f}, {art.d_s.quantile(.75):+.2f}]")
    print(f"  Δσ/Δμ medyan     : {art.oran.median():.2f}  [IQR {art.oran.quantile(.25):.2f}, {art.oran.quantile(.75):.2f}]   ABD: {q3[q3.ISO3 == 'USA'].oran.iloc[0]:.2f}")
    print(f"  Δσ ~ Δμ  r = {art[['d_s', 'd_mu']].corr().iloc[0, 1]:.3f}")

    art["u3"] = pd.qcut(art.mu_1980, 3, labels=["düşük μ1980", "orta", "yüksek μ1980"])
    print("\n  Başlangıç BMI üçlüsü:")
    for k, g in art.groupby("u3", observed=True):
        print(f"    {k:13s} n={len(g):3d}  σ↑ %{(g.d_s > 0).mean() * 100:3.0f}  CV↑ %{(g.d_cv > 0).mean() * 100:3.0f}  "
              f"Δσ med {g.d_s.median():+.2f}  Δμ med {g.d_mu.median():+.2f}  oran med {g.oran.median():.2f}")

    # Ortalama ile medyan arasındaki fark (çarpıklık göstergesi) büyüdü mü?
    art["skew_1980"] = art.mu_1980 - art.med_1980; art["skew_2016"] = art.mu_2016 - art.med_2016
    print(f"\n  (ortalama − medyan) artan ülke: %{((art.skew_2016 - art.skew_1980) > 0).mean() * 100:.0f}  "
          f"medyan Δ {(art.skew_2016 - art.skew_1980).median():+.2f}")

    # En büyük / en küçük Δσ
    print("\n  Δσ en yüksek 8:"); print(art.nlargest(8, "d_s")[["ISO3", "mu_1980", "d_mu", "d_s", "oran"]].to_string(index=False, float_format=lambda v: f"{v:6.2f}"))
    print("\n  Δσ en düşük 8:"); print(art.nsmallest(8, "d_s")[["ISO3", "mu_1980", "d_mu", "d_s", "oran"]].to_string(index=False, float_format=lambda v: f"{v:6.2f}"))

    # ---- Q2 yeniden: Δσ_LN sonlanımıyla ---------------------------------- #
    print("\n" + "=" * 78); print("Q2 (tekrar) — Δ(1980→2013) arz ile Δσ_LN ve ΔBMI"); print("=" * 78)
    f80 = fao[fao.YIL == 1980].set_index("ISO3"); f13 = fao[fao.YIL == 2013].set_index("ISO3")
    w80 = w[w.YIL == 1980].set_index("ISO3"); w13 = w[w.YIL == 2013].set_index("ISO3")
    ortak = f80.index.intersection(f13.index).intersection(w80.index).intersection(w13.index)
    kalem = ["SEKER_TATLANDIRICI_KCAL", "BITKISEL_YAG_KCAL", "HAYVANSAL_YAG_KCAL", "TOPLAM_KCAL", "TOPLAM_PROTEIN_G", "ALKOL_KCAL"]
    d = pd.DataFrame(index=ortak)
    for k in kalem:
        d["d_" + k] = f13.loc[ortak, k] - f80.loc[ortak, k]
    d["d_BMI"] = w13.loc[ortak, "BMI_ORT"] - w80.loc[ortak, "BMI_ORT"]
    d["d_S"] = w13.loc[ortak, "SIGMA_LN"] - w80.loc[ortak, "SIGMA_LN"]
    d["BMI_1980"] = w80.loc[ortak, "BMI_ORT"]
    d = d.dropna()
    print(f"Ülke: {len(d)}")
    for hedef, ad in (("d_BMI", "ΔBMI"), ("d_S", "Δσ")):
        print(f"\n  Tek değişkenli r ile {ad}:")
        for k in kalem:
            print(f"    Δ{k:26s} r = {d[[hedef, 'd_' + k]].corr().iloc[0, 1]:+.3f}")
        X = ["d_" + k for k in kalem] + ["BMI_1980"]
        Z = (d[X] - d[X].mean()) / d[X].std(); yz = (d[hedef] - d[hedef].mean()) / d[hedef].std()
        m = sm.OLS(yz, sm.add_constant(Z)).fit(cov_type="HC1")
        print(f"  Çok değişkenli (β*, p), R²={m.rsquared:.3f}:")
        for k in X:
            print(f"    {k:28s} {m.params[k]:+.3f}  p={m.pvalues[k]:.3f}")
    d.to_csv(nh.CIKTI / "va04c_q2_ulke.csv", encoding="utf-8")
    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
