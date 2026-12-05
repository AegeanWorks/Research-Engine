"""
VA-02b · BMI DAĞILIM ANALİZİNİN 1988-1994'E GERİ GENİŞLETİLMESİ
NHANES III (Faz 1: 1988-91, Faz 2: 1991-94) + sürekli NHANES 1999-2023

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8 — veri işlenmeden yazıldı)
Tarih: 2026-09-21
============================================================================

SORU
  VA-02'de 1999-2023 için bulunan "orantısaldan fazla genişleme" imzası,
  kırılmaya daha yakın dönemde (1988-94 -> 1999-2000) de var mıydı?
  Yoksa erken dönem rijit kayma, geç dönem genişleme miydi?

BİRİNCİL SONLANIM (VA-02 ile aynı)
  R = Δp95 / Δp50, 1988-1994 -> 1999-2000 ve 1988-1994 -> 2021-2023

İKİNCİL
  - NHANES III fazlarını (1988-91, 1991-94) ayrı döngü olarak kullanarak
    zaman eğilimini 14 noktaya çıkarmak
  - Faz 1 -> Faz 2 içi R (kırılmanın hemen sonrasındaki 3 yıllık pencere)

YORUM KURALI (önceden)
  1988-94 -> 1999-2000 R > 1  -> genişleme imzası kırılmadan hemen sonra da var
  R ≈ 1                        -> genişleme geç dönem fenomeni; erken dönem rijit
  Faz1 -> Faz2 R değeri 3 yıllık pencerede gürültülü olacak; yalnızca yön okunur

POPÜLASYON VE FİLTRELER (VA-02 ile aynı)
  20-74 yaş, gebe hariç (PEPPREG==1 dışlanır), BMI geçerli.
  NHANES III sentinel: BMPBMI 8888/88888 -> dışla (BMI >= 100 fiziksel imkânsız)

AĞIRLIK
  NHANES III: WTPFEX6 (6 yıllık MEC ağırlığı). Faz ayrımında aynı ağırlık
  kullanılır — NHANES III faz-spesifik ağırlık yayımlamamıştır; faz düzeyi
  tahminler bu nedenle YAKLAŞIKTIR ve rapor böyle işaretlenir.

DURDURMA KURALI
  Mevcut tüm döngüler; sonuca göre ekleme/çıkarma yok.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh
from va02_bmi_dagilim import (veri_hazirla, dongu_ozeti, zaman_egilimi,
                              YUZDELIKLER, YAS_ALT, YAS_UST)


def nhanes3_hazirla(faz_ayir: bool) -> pd.DataFrame:
    df = nh.nhanes3_yukle()
    n0 = len(df)
    df = df[(df.RIDAGEYR >= YAS_ALT) & (df.RIDAGEYR <= YAS_UST)]
    n1 = len(df)
    df = df[df.RIDEXPRG != 1]
    n2 = len(df)
    df = df[df.BMXBMI.notna() & (df.BMXBMI < 100) & df.W.notna() & (df.W > 0)]
    n3 = len(df)
    print(f"NHANES III filtre: {n0} -> yaş: {n1} -> gebe hariç: {n2} "
          f"-> BMI(<100)+ağırlık: {n3}")
    if faz_ayir:
        df = df.assign(DONGU=df.DONGU_FAZ, ORTA_NOKTA=df.ORTA_NOKTA_FAZ)
    return df[["SEQN", "BMXBMI", "RIAGENDR", "RIDAGEYR", "W",
               "SDMVSTRA", "SDMVPSU", "DONGU", "ORTA_NOKTA"]]


def R_hesapla(ozet: pd.DataFrame, ilk: str, son: str) -> pd.DataFrame:
    satirlar = []
    for cins, g in ozet.groupby("cinsiyet", observed=True):
        a = g[g.dongu == ilk].iloc[0]; b = g[g.dongu == son].iloc[0]
        d50 = b.p50 - a.p50; d95 = b.p95 - a.p95; d5 = b.p5 - a.p5
        satirlar.append({"cinsiyet": cins, "ilk": ilk, "son": son,
                         "d_p5": d5, "d_p50": d50, "d_p95": d95,
                         "R_95_50": d95 / d50 if d50 else np.nan,
                         "R_5_50": d5 / d50 if d50 else np.nan,
                         "sd_ilk": a.sd, "sd_son": b.sd,
                         "cv_ilk": a.sd / a.ortalama, "cv_son": b.sd / b.ortalama})
    return pd.DataFrame(satirlar)


def R_bootstrap(df, ilk, son, cins, n_boot=500, tohum=20260921):
    rng = np.random.default_rng(tohum)
    alt = df[(df.RIAGENDR == cins) & (df.DONGU.isin([ilk, son]))]
    Rs = []
    for _ in range(n_boot):
        parcalar = []
        for (_d, _s), g in alt.groupby(["DONGU", "SDMVSTRA"], observed=True):
            psu = g.SDMVPSU.unique()
            if len(psu) < 2:
                parcalar.append(g); continue
            sec = rng.choice(psu, size=len(psu), replace=True)
            parcalar.append(pd.concat([g[g.SDMVPSU == p] for p in sec]))
        o = pd.concat(parcalar)
        a = o[o.DONGU == ilk]; b = o[o.DONGU == son]
        d50 = float(nh.agirlikli_yuzdelik(b.BMXBMI, b.W, .5) - nh.agirlikli_yuzdelik(a.BMXBMI, a.W, .5))
        d95 = float(nh.agirlikli_yuzdelik(b.BMXBMI, b.W, .95) - nh.agirlikli_yuzdelik(a.BMXBMI, a.W, .95))
        if abs(d50) > 1e-9:
            Rs.append(d95 / d50)
    Rs = np.asarray(Rs); Rs = Rs[np.isfinite(Rs)]
    return (float(np.mean(Rs)), float(np.percentile(Rs, 2.5)),
            float(np.percentile(Rs, 97.5)), float(np.mean(Rs > 1)))


def main():
    print("=" * 78); print("VA-02b · 1988-1994'E GERİ GENİŞLETME"); print("=" * 78)

    surekli = veri_hazirla()[["SEQN", "BMXBMI", "RIAGENDR", "RIDAGEYR", "W",
                              "SDMVSTRA", "SDMVPSU", "DONGU", "ORTA_NOKTA"]]

    # ---- A. NHANES III tek döngü olarak ------------------------------- #
    n3 = nhanes3_hazirla(faz_ayir=False)
    hepsi = pd.concat([n3, surekli], ignore_index=True)
    ozet = dongu_ozeti(hepsi)
    ozet.to_csv(nh.CIKTI / "va02c_ozet_1988_2023.csv", index=False, encoding="utf-8")

    print("\nYÜZDELİKLER — 1988-94 dahil (ilk 3 ve son döngü):")
    g = ozet[ozet.dongu.isin(["1988-1994", "1999-2000", "2001-2002", "2021-2023"])]
    print(g[["cinsiyet", "dongu", "n", "p5", "p50", "p95", "sd"]]
          .to_string(index=False, float_format=lambda v: f"{v:7.2f}"))

    print("\n" + "=" * 78)
    print("BİRİNCİL SONLANIM  R = Δp95/Δp50")
    print("=" * 78)
    R1 = R_hesapla(ozet, "1988-1994", "1999-2000")
    R2 = R_hesapla(ozet, "1988-1994", "2021-2023")
    R3 = R_hesapla(ozet, "1999-2000", "2021-2023")   # VA-02 tekrarı, kontrol
    for etiket, R in (("1988-94 -> 1999-2000  (kırılma sonrası ilk 10 yıl)", R1),
                      ("1988-94 -> 2021-2023  (tam aralık)", R2),
                      ("1999-00 -> 2021-2023  (VA-02 kontrolü)", R3)):
        print(f"\n{etiket}")
        for _, r in R.iterrows():
            print(f"  {r.cinsiyet:6s} Δp5 {r.d_p5:+5.2f}  Δp50 {r.d_p50:+5.2f}  "
                  f"Δp95 {r.d_p95:+5.2f}  R = {r.R_95_50:5.2f}   "
                  f"CV {r.cv_ilk:.3f} -> {r.cv_son:.3f}")
    pd.concat([R1, R2, R3]).to_csv(nh.CIKTI / "va02c_R.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 78)
    print("BOOTSTRAP GA  (1988-94 -> 1999-2000, 500 tekrar)")
    print("=" * 78)
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        m, lo, hi, p = R_bootstrap(hepsi, "1988-1994", "1999-2000", cins)
        print(f"  {ad:6s}  R = {m:5.2f}  [{lo:5.2f}, {hi:5.2f}]  P(R>1) = {p:.3f}")

    # ---- B. Fazlar ayrı (14 nokta) ------------------------------------- #
    print("\n" + "=" * 78)
    print("FAZ AYRIMLI ZAMAN EĞİLİMİ  (1988-91, 1991-94, 1999-2000, ..., 14 nokta)")
    print("  UYARI: faz-düzeyi tahminler 6-yıllık ağırlıkla, YAKLAŞIK")
    print("=" * 78)
    n3f = nhanes3_hazirla(faz_ayir=True)
    hepsi_f = pd.concat([n3f, surekli], ignore_index=True)
    ozet_f = dongu_ozeti(hepsi_f)
    ozet_f.to_csv(nh.CIKTI / "va02c_ozet_faz.csv", index=False, encoding="utf-8")
    egilim = zaman_egilimi(ozet_f)
    egilim.to_csv(nh.CIKTI / "va02c_egilim_faz.csv", index=False, encoding="utf-8")
    sec = egilim[egilim.olcu.isin(["p5", "p50", "p95", "sd"])]
    print(sec.to_string(index=False, float_format=lambda v: f"{v:9.4f}"))

    print("\nFaz 1 -> Faz 2 (3 yıllık pencere, yalnızca yön):")
    Rf = R_hesapla(ozet_f, "1988-1991", "1991-1994")
    for _, r in Rf.iterrows():
        print(f"  {r.cinsiyet:6s} Δp5 {r.d_p5:+5.2f}  Δp50 {r.d_p50:+5.2f}  "
              f"Δp95 {r.d_p95:+5.2f}  R = {r.R_95_50:5.2f}")

    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
