"""
VA-04 · KÜRESEL PANEL: DAĞILIM GENİŞLEMESİ EVRENSEL Mİ? + MARUZİYET × BMI

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)  Tarih: 2026-09-21
============================================================================

VERİ  WHO GHO (NCD-RisC) ortalama BMI + prevalans (≥25, ≥30, <18.5), ülke×yıl 1975-2016
      FAOSTAT gıda arzı kcal/kişi/gün, ülke×yıl 1961-2023.  Kanıt: D9/E1 (ekolojik).

BİRİNCİL SORU (Q3) — VA-02 genelleşiyor mu?
  Her ülke-yıl için BMI dağılımının SD'sini ortalama μ ve P(BMI≥30) = P30'dan türet:
      normal varsayımı ->  σ = (30 − μ) / Φ⁻¹(1 − P30)
  Sonlanım: 1980→2016 arasında σ'nın ARTTIĞI ülke oranı (μ da artan ülkeler arasında).
  Yorum kuralı (önceden):
      >%80  -> genişleme küresel epideminin biçimi; VA-02 genelleşir
      %50-80 -> yaygın ama evrensel değil
      <%50  -> ABD'ye özgü olabilir
  Ek: Δσ/Δμ oranının ülkeler arası dağılımı. ABD referansı (VA-02, NHANES ham):
      σ 3.97→6.56 (Δ+2.6), μ 25.5→29.4 (Δ+3.9)  =>  Δσ/Δμ ≈ 0.67

  UYARI (önceden): normal varsayımı BMI'nin sağ çarpıklığını göz ardı eder; σ MUTLAK
  değeri yanlı olur ama ÜLKE İÇİ DEĞİŞİM için yanlılık yaklaşık sabittir. Ayrıca
  NCD-RisC tahminleri MODELLENMİŞTİR (ham ölçüm değil) — düzgünleştirme ülke içi
  σ değişimini küçültebilir. Kontrol: P25'ten türetilen σ' ile tutarlılık.

İKİNCİL SORU (Q2) — Hangi arz değişimi BMI değişimini öngörüyor? (Z2/Z3)
  Ülke düzeyinde Δ(1980→2013): ΔBMI ~ Δşeker + Δbitkisel_yağ + Δhayvansal_yağ + Δtoplam_kcal + Δprotein
  Standardize katsayılar; tek değişkenli korelasyonlar. Ekolojik — nedensellik DEĞİL.

ÜÇÜNCÜL (Q1) — kırılma tarihi ülkeye göre
  Her ülke için μ(yıl) serisinde en büyük eğim artışı (2 parçalı kırık çizgi) → kırılma yılı dağılımı.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import norm
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

KURESEL = nh.KOK / "veri" / "kuresel"


def sigma_turet(mu, p, esik):
    """Normal varsayımıyla σ = (esik − μ) / Φ⁻¹(1 − p). p 0-1 arası."""
    p = np.clip(np.asarray(p, dtype=float), 1e-4, 1 - 1e-4)
    z = norm.ppf(1 - p)
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (esik - np.asarray(mu, dtype=float)) / z
    s[(z <= 0) | ~np.isfinite(s)] = np.nan       # μ ≥ eşik ise tanımsız
    return s


def main():
    print("=" * 78); print("VA-04 · KÜRESEL DİSPERSİYON + MARUZİYET"); print("=" * 78)
    who = pd.read_parquet(KURESEL / "who_bmi.parquet")
    fao = pd.read_parquet(KURESEL / "fao_arz.parquet")

    # ---- Q3 ----------------------------------------------------------------- #
    w = who[(who.CINS == "T") & who.BMI_ORT.notna() & who.OBEZ_PCT.notna()].copy()
    w["SIGMA30"] = sigma_turet(w.BMI_ORT, w.OBEZ_PCT / 100, 30)
    w["SIGMA25"] = sigma_turet(w.BMI_ORT, w.FAZLA_PCT / 100, 25)
    w = w[w.SIGMA30.notna()]
    print(f"\nQ3 verisi: {len(w)} ülke-yıl, {w.ISO3.nunique()} ülke, {w.YIL.min()}-{w.YIL.max()}")

    # ABD kontrolü
    usa = w[w.ISO3 == "USA"].sort_values("YIL")
    print("\nABD kontrolü (WHO/NCD-RisC'den türetilen σ vs VA-02 NHANES ham σ):")
    for y in (1980, 1990, 2000, 2010, 2016):
        r = usa[usa.YIL == y]
        if len(r):
            print(f"  {y}: μ={r.BMI_ORT.iloc[0]:.1f}  P30={r.OBEZ_PCT.iloc[0]:.1f}%  σ30={r.SIGMA30.iloc[0]:.2f}  σ25={r.SIGMA25.iloc[0]:.2f}")
    print("  VA-02 NHANES ham (E+K birleşik yaklaşık): 1976-80 σ≈4.9, 1999-2000 σ≈6.4, 2015-16 σ≈7.1")

    satirlar = []
    for iso, g in w.groupby("ISO3"):
        g = g.sort_values("YIL")
        a = g[g.YIL == 1980]; b = g[g.YIL == 2016]
        if len(a) == 0 or len(b) == 0:
            continue
        a, b = a.iloc[0], b.iloc[0]
        dmu = b.BMI_ORT - a.BMI_ORT; ds30 = b.SIGMA30 - a.SIGMA30; ds25 = b.SIGMA25 - a.SIGMA25
        satirlar.append({"ISO3": iso, "mu_1980": a.BMI_ORT, "mu_2016": b.BMI_ORT, "d_mu": dmu,
                         "s30_1980": a.SIGMA30, "s30_2016": b.SIGMA30, "d_s30": ds30, "d_s25": ds25,
                         "oran_s30_mu": ds30 / dmu if abs(dmu) > 0.3 else np.nan,
                         "p30_1980": a.OBEZ_PCT, "p30_2016": b.OBEZ_PCT})
    q3 = pd.DataFrame(satirlar)
    q3.to_csv(nh.CIKTI / "va04_q3_ulke.csv", index=False, encoding="utf-8")

    artan_mu = q3[q3.d_mu > 0.5]
    print(f"\nQ3 — 1980→2016, μ'sü >0.5 artan ülke: {len(artan_mu)} / {len(q3)}")
    print(f"  σ30 artan oran   : {(artan_mu.d_s30 > 0).mean() * 100:5.1f}%   (n={len(artan_mu)})")
    print(f"  σ25 artan oran   : {(artan_mu.d_s25 > 0).mean() * 100:5.1f}%")
    print(f"  Δσ30 medyan      : {artan_mu.d_s30.median():+.2f}   [IQR {artan_mu.d_s30.quantile(.25):+.2f}, {artan_mu.d_s30.quantile(.75):+.2f}]")
    print(f"  Δσ30/Δμ medyan   : {artan_mu.oran_s30_mu.median():.2f}   [IQR {artan_mu.oran_s30_mu.quantile(.25):.2f}, {artan_mu.oran_s30_mu.quantile(.75):.2f}]")
    print(f"  ABD referansı    : Δσ/Δμ ≈ 0.67 (NHANES ham)")
    print(f"  Δσ30 ile Δμ korelasyonu: r = {artan_mu[['d_s30', 'd_mu']].corr().iloc[0, 1]:.3f}")

    # Bölgesel özet (OWID bölgesi yok; μ_1980'e göre üçlü)
    artan_mu = artan_mu.assign(baslangic=pd.qcut(artan_mu.mu_1980, 3, labels=["düşük μ1980", "orta", "yüksek μ1980"]))
    print("\n  Başlangıç BMI üçlüsüne göre:")
    for k, g in artan_mu.groupby("baslangic", observed=True):
        print(f"    {k:14s} n={len(g):3d}  σ↑ %{(g.d_s30 > 0).mean() * 100:4.0f}  Δσ med {g.d_s30.median():+.2f}  Δμ med {g.d_mu.median():+.2f}  oran med {g.oran_s30_mu.median():.2f}")

    # ---- Q2 ----------------------------------------------------------------- #
    print("\n" + "=" * 78); print("Q2 — Δ(1980→2013) arz vs ΔBMI, ülke düzeyi"); print("=" * 78)
    f80 = fao[fao.YIL == 1980].set_index("ISO3"); f13 = fao[fao.YIL == 2013].set_index("ISO3")
    w80 = w[w.YIL == 1980].set_index("ISO3"); w13 = w[w.YIL == 2013].set_index("ISO3")
    ortak = f80.index.intersection(f13.index).intersection(w80.index).intersection(w13.index)
    kalem = ["SEKER_TATLANDIRICI_KCAL", "BITKISEL_YAG_KCAL", "HAYVANSAL_YAG_KCAL", "TOPLAM_KCAL",
             "TOPLAM_PROTEIN_G", "ET_KCAL", "TAHIL_KCAL", "SUT_KCAL", "MEYVE_KCAL", "ALKOL_KCAL"]
    d = pd.DataFrame(index=ortak)
    for k in kalem:
        d["d_" + k] = f13.loc[ortak, k] - f80.loc[ortak, k]
    d["d_BMI"] = w13.loc[ortak, "BMI_ORT"] - w80.loc[ortak, "BMI_ORT"]
    d["d_SIGMA"] = w13.loc[ortak, "SIGMA30"] - w80.loc[ortak, "SIGMA30"]
    d["BMI_1980"] = w80.loc[ortak, "BMI_ORT"]
    d["KCAL_1980"] = f80.loc[ortak, "TOPLAM_KCAL"]
    d = d.dropna(subset=["d_BMI", "d_TOPLAM_KCAL"])
    d.to_csv(nh.CIKTI / "va04_q2_ulke.csv", encoding="utf-8")
    print(f"Ülke: {len(d)}")

    print("\nTek değişkenli korelasyon (Pearson r) ile ΔBMI:")
    kor = []
    for k in kalem:
        c = d[["d_BMI", "d_" + k]].dropna()
        r = c.corr().iloc[0, 1]
        kor.append((k, r, len(c)))
    for k, r, n in sorted(kor, key=lambda x: -abs(x[1])):
        print(f"  Δ{k:26s} r = {r:+.3f}  (n={n})")

    print("\nÇok değişkenli OLS (standardize katsayılar), ΔBMI ~ Δşeker + Δbitkisel yağ + Δhayvansal yağ + Δtoplam kcal + Δprotein + BMI_1980:")
    X_kol = ["d_SEKER_TATLANDIRICI_KCAL", "d_BITKISEL_YAG_KCAL", "d_HAYVANSAL_YAG_KCAL", "d_TOPLAM_KCAL", "d_TOPLAM_PROTEIN_G", "BMI_1980"]
    dd = d.dropna(subset=X_kol + ["d_BMI"])
    Z = (dd[X_kol] - dd[X_kol].mean()) / dd[X_kol].std()
    yz = (dd.d_BMI - dd.d_BMI.mean()) / dd.d_BMI.std()
    m = sm.OLS(yz, sm.add_constant(Z)).fit(cov_type="HC1")
    for k in X_kol:
        print(f"  {k:28s} β* = {m.params[k]:+.3f}  p = {m.pvalues[k]:.4f}")
    print(f"  R² = {m.rsquared:.3f}, n = {len(dd)}")

    print("\nAynı model, sonlanım Δσ30 (dispersiyon):")
    yz2 = (dd.d_SIGMA - dd.d_SIGMA.mean()) / dd.d_SIGMA.std()
    m2 = sm.OLS(yz2, sm.add_constant(Z)).fit(cov_type="HC1")
    for k in X_kol:
        print(f"  {k:28s} β* = {m2.params[k]:+.3f}  p = {m2.pvalues[k]:.4f}")
    print(f"  R² = {m2.rsquared:.3f}")

    # ---- Q1 ----------------------------------------------------------------- #
    print("\n" + "=" * 78); print("Q1 — kırılma yılı dağılımı (2 parçalı kırık çizgi, μ serisi)"); print("=" * 78)
    kirilma = []
    for iso, g in w.groupby("ISO3"):
        g = g.sort_values("YIL")
        if len(g) < 30:
            continue
        y = g.BMI_ORT.values; t = g.YIL.values.astype(float)
        en_iyi = (None, np.inf)
        for kk in range(1982, 2010):
            X = np.column_stack([np.ones_like(t), t, np.clip(t - kk, 0, None)])
            b, res, *_ = np.linalg.lstsq(X, y, rcond=None)
            sse = float(((X @ b - y) ** 2).sum())
            if sse < en_iyi[1]:
                en_iyi = (kk, sse, b[1], b[1] + b[2])
        if en_iyi[0] is not None:
            kirilma.append({"ISO3": iso, "kirilma_yili": en_iyi[0], "egim_once": en_iyi[2], "egim_sonra": en_iyi[3],
                            "hizlanma": en_iyi[3] / en_iyi[2] if abs(en_iyi[2]) > 0.005 else np.nan, "mu_1980": g[g.YIL == 1980].BMI_ORT.iloc[0] if (g.YIL == 1980).any() else np.nan})
    q1 = pd.DataFrame(kirilma)
    q1.to_csv(nh.CIKTI / "va04_q1_kirilma.csv", index=False, encoding="utf-8")
    print(f"Ülke: {len(q1)}")
    print("Kırılma yılı dağılımı:")
    print(q1.kirilma_yili.describe()[["min", "25%", "50%", "75%", "max"]].to_string())
    print("\nOn yıla göre:")
    print(q1.kirilma_yili.pipe(lambda s: (s // 5 * 5)).value_counts().sort_index().to_string())
    print(f"\nHızlanma (eğim sonra/önce) medyanı: {q1.hizlanma.median():.2f}")
    print("ABD:", q1[q1.ISO3 == "USA"].to_dict("records"))
    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
