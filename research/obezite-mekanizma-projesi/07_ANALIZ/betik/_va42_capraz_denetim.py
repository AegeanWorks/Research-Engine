"""
VA-42'nin ÇAPRAZ DENETİMİ (paralel oturumun analizi) — iki ayrı metodolojik sorun test edilir.

Gerekçe: VA-42 (iddia 101) "DXA yağ% için vigorous p<10^-57 vs moderate p=0.118 (null)"
bildiriyor. Kesitsel bir NHANES ilişkisinde p<10^-57 olağandışı; iki neden olabilir:

  SORUN 1 — ÇİFT SAYIM: betik `KANONIK_SERI` filtresi kullanmıyor ve kullandığı
    PAQ650/PAQ665 değişkenleri `_mukerrer_denetim_tam.csv`'de **RISK** (her iki 2017
    kopyasında dolu: 5.856 / 9.693). → aynı kişiler iki kez.

  SORUN 2 — ANKET TASARIMI YOK SAYILMIŞ: betik `smf.ols` kullanıyor; yani
    **örneklem ağırlığı (W_MEC) yok** ve **PSU kümelemesi yok** (iid SE varsayımı).
    Projenin VA-02…VA-38 boyunca kullandığı standart ise WLS + W_MEC +
    cov_type="cluster". Ağırlıksız OLS nokta tahminini yanlı yapar; kümelemesiz SE
    ise NHANES gibi kümelenmiş bir tasarımda SE'yi **çok küçük** gösterir → p değerleri
    aşırı şişer. Bu, p<10^-57'nin tek başına açıklaması olabilir.

TASARIM — aynı örneklem/model üç kez kurulur, her adımda TEK bir şey değişir:
  A) Onların spesifikasyonu: ağırlıksız OLS, çift sayımlı   (replikasyon)
  B) + KANONIK_SERI (çift sayım giderilmiş), hâlâ ağırlıksız OLS
  C) + W_MEC ağırlıkları + TABAKA_PSU küme-robust SE  (projenin standardı)

Böylece her sorunun katkısı ayrı ayrı görülür.
Çıktı: cikti/va42_capraz_denetim.csv
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"

D_KOL = ["SEQN", "DR1TKCAL", "DR1TCARB", "DR1TSUGR", "DR1TFIBE"]
XS = ["VIGOROUS", "MODERATE", "KARB_PCT", "BMI", "YAS", "KADIN", "DR1TKCAL"]


def hazirla(kanonik: bool) -> pd.DataFrame:
    b = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    if kanonik:
        b = b[b.KANONIK_SERI]
    d = pd.read_parquet(GENIS / "diyet.parquet")[D_KOL]
    a = pd.read_parquet(GENIS / "anket.parquet")[["SEQN", "PAQ650", "PAQ665"]]
    m = b.merge(d, on="SEQN", how="inner").merge(a, on="SEQN", how="inner")
    m = m[(m.YAS >= 18) & (m.GEBE != 1) & (m.DR1TKCAL >= 500) & (m.DR1TKCAL <= 5000)].copy()
    m["VIGOROUS"] = (m.PAQ650 == 1).astype(float)
    m["MODERATE"] = (m.PAQ665 == 1).astype(float)
    m["KARB_PCT"] = m.DR1TCARB * 4.0 / m.DR1TKCAL * 100.0
    m["KADIN"] = (m.CINSIYET == 2).astype(float)
    m["FFMI"] = (m.DXA_YAGSIZ_G / 1000.0) / ((m.BOY / 100.0) ** 2)
    m["KUME"] = m.TABAKA.astype(str) + "_" + m.PSU.astype(str)
    # Onların alt örneklem kuralı: PAQ650 ve PAQ665 ikisi de 1/2 (evet/hayır) olmalı
    m = m[m.PAQ650.isin([1, 2]) & m.PAQ665.isin([1, 2])]
    return m


def uydur(df: pd.DataFrame, y: str, agirlikli: bool):
    kol = [y, "W_MEC", "KUME"] + XS
    sub = df[kol].dropna()
    sub = sub[sub.W_MEC > 0] if agirlikli else sub
    X = sm.add_constant(sub[XS])
    if agirlikli:
        m = sm.WLS(sub[y].values, X, weights=sub.W_MEC.values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]})
    else:
        m = sm.OLS(sub[y].values, X).fit()          # onların yöntemi: iid SE, ağırlıksız
    return m, len(sub)


def main() -> None:
    print("=" * 104)
    print("VA-42 ÇAPRAZ DENETİMİ — çift sayım VE anket tasarımı ayrı ayrı test edilir")
    print("=" * 104)

    senaryolar = [
        ("A) onların spec: ağırlıksız OLS, çift sayımlı", False, False),
        ("B) + çift sayım giderilmiş (hâlâ ağırlıksız OLS)", True, False),
        ("C) + W_MEC ağırlık + PSU küme SE (proje standardı)", True, True),
    ]
    satir = []
    for y in ("DXA_YAG_PCT", "FFMI"):
        print(f"\n{'=' * 104}\nSONLANIM: {y}\n{'=' * 104}")
        for etiket, kanonik, agirlikli in senaryolar:
            df = hazirla(kanonik)
            m, n = uydur(df, y, agirlikli)
            nj = int((df.DONGU == "2017-2018").sum())
            npp = int((df.DONGU == "2017-Mar2020").sum())
            print(f"\n--- {etiket} ---   n={n:,}  (2017-2018={nj:,}, 2017-Mar2020={npp:,})")
            for t in ("VIGOROUS", "MODERATE"):
                b, p = m.params[t], m.pvalues[t]
                lo, hi = m.conf_int()[0][t], m.conf_int()[1][t]
                print(f"    {t:9s} β={b:+.4f}  [{lo:+.4f}, {hi:+.4f}]  p={p:.3g}")
                satir.append({"sonlanim": y, "senaryo": etiket, "terim": t,
                              "beta": b, "p": p, "ga_alt": lo, "ga_ust": hi, "n": n,
                              "n_2017_2018": nj, "n_2017_Mar2020": npp})

    pd.DataFrame(satir).to_csv(nh.CIKTI / "va42_capraz_denetim.csv",
                               index=False, encoding="utf-8")
    print(f"\n{'=' * 104}\nÇıktı: {nh.CIKTI / 'va42_capraz_denetim.csv'}")


if __name__ == "__main__":
    main()
