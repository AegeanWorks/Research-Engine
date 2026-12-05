"""
VA-04b · Q3 KURTARMA DENEMESİ — lognormal fit, ABD kontrolü

Normal varsayımı ABD kontrolünde çöktü (σ30 düz, NHANES ham σ yükseliyor).
Son deneme: BMI ~ LogNormal(m, s). Kısıtlar: ortalama = exp(m + s²/2),
P(≥25) = 1−Φ((ln25 − m)/s), P(≥30) = 1−Φ((ln30 − m)/s). Üç kısıt, iki parametre
-> en küçük kareler. Sonra ABD'de NHANES ham ile karşılaştır.

Yorum kuralı (önceden): lognormal-türetilmiş σ_BMI, ABD'de NHANES ham σ'nın
YÖNÜNÜ ve kabaca BÜYÜKLÜĞÜNÜ izliyorsa Q3 bu yöntemle yeniden çalıştırılır.
İzlemiyorsa: NCD-RisC modellenmiş prevalansları ülke içi dağılım şekli bilgisi
taşımıyor demektir; Q3 bu panelle CEVAPLANAMAZ ve öyle kaydedilir.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.stats import norm

import nhanes as nh

KURESEL = nh.KOK / "veri" / "kuresel"


def ln_fit(mu, p25, p30):
    """(m, s) döndürür; başarısızsa NaN."""
    def art(x):
        m, s = x
        return [np.exp(m + s * s / 2) - mu,
                (1 - norm.cdf((np.log(25) - m) / s)) - p25,
                (1 - norm.cdf((np.log(30) - m) / s)) - p30]
    try:
        r = least_squares(art, x0=[np.log(mu) - 0.02, 0.18], bounds=([2.5, 0.02], [4.0, 0.8]))
        m, s = r.x
        return m, s
    except Exception:
        return np.nan, np.nan


def main():
    who = pd.read_parquet(KURESEL / "who_bmi.parquet")
    w = who[(who.CINS == "T") & who.BMI_ORT.notna() & who.OBEZ_PCT.notna() & who.FAZLA_PCT.notna()].copy()
    fit = np.array([ln_fit(r.BMI_ORT, r.FAZLA_PCT / 100, r.OBEZ_PCT / 100) for r in w.itertuples()])
    w["LN_M"], w["LN_S"] = fit[:, 0], fit[:, 1]
    # lognormal'in BMI ölçeğindeki SD'si
    w["SIGMA_LN"] = np.sqrt((np.exp(w.LN_S ** 2) - 1) * np.exp(2 * w.LN_M + w.LN_S ** 2))
    w["MEDYAN_LN"] = np.exp(w.LN_M)
    w.to_parquet(KURESEL / "who_bmi_lognormal.parquet", index=False)

    print("ABD KONTROLÜ — lognormal türetilmiş σ vs NHANES ham")
    print(f"{'yıl':>5s} {'μ':>6s} {'P25':>6s} {'P30':>6s} | {'σ_LN':>6s} {'med_LN':>7s} | {'NHANES ham σ (E+K)':>20s}")
    ham = {1980: "≈4.9 (1976-80)", 1990: "≈5.7 (1988-94)", 2000: "≈6.4 (1999-00)", 2010: "≈6.8 (2009-10)", 2016: "≈7.1 (2015-16)"}
    for y in (1980, 1985, 1990, 1995, 2000, 2005, 2010, 2016):
        r = w[(w.ISO3 == "USA") & (w.YIL == y)]
        if len(r):
            r = r.iloc[0]
            print(f"{y:5d} {r.BMI_ORT:6.1f} {r.FAZLA_PCT:6.1f} {r.OBEZ_PCT:6.1f} | {r.SIGMA_LN:6.2f} {r.MEDYAN_LN:7.2f} | {ham.get(y, ''):>20s}")

    # Karar
    usa = w[w.ISO3 == "USA"].sort_values("YIL")
    s80 = usa[usa.YIL == 1980].SIGMA_LN.iloc[0]; s16 = usa[usa.YIL == 2016].SIGMA_LN.iloc[0]
    print(f"\nABD Δσ_LN 1980→2016 = {s16 - s80:+.2f}   (NHANES ham: ≈ +2.2)")
    if (s16 - s80) > 1.0:
        print("KARAR: yön ve büyüklük kabaca izliyor -> Q3 lognormal ile yeniden çalıştırılabilir")
        artan = []
        for iso, g in w.groupby("ISO3"):
            a = g[g.YIL == 1980]; b = g[g.YIL == 2016]
            if len(a) and len(b) and (b.BMI_ORT.iloc[0] - a.BMI_ORT.iloc[0]) > 0.5:
                artan.append(b.SIGMA_LN.iloc[0] - a.SIGMA_LN.iloc[0])
        artan = np.array(artan)
        print(f"  σ_LN artan ülke oranı: {(artan > 0).mean() * 100:.1f}%  (n={len(artan)}), Δσ medyan {np.median(artan):+.2f}")
    else:
        print("KARAR: İZLEMİYOR -> NCD-RisC modellenmiş prevalansları ülke içi dağılım ŞEKLİ bilgisi taşımıyor.")
        print("       Q3 bu panelle CEVAPLANAMAZ. Yöntem başarısızlığı olarak kaydedilir.")


if __name__ == "__main__":
    main()
