"""
VA-22b · DXA ÇAĞ KONTROLÜ — android/gynoid seküler düşüşü gerçek mi, cihaz mı?

GEREKÇE ([INDEX](../../INDEX.md) kural 6: her seküler trend önce artefakttır):
  VA-22'nin ikincil sonucu "sabit BMI'de android yağ % düşüyor" (-1.01/10 yıl,
  p=0.0007) dedi. Ama döngü serisi MONOTON DEĞİL:
      2003-04: 36.99 | 2005-06: 32.83 | 2011-12: 35.00 | 2013-14: 35.18
      2015-16: 35.25 | 2017-18: 34.87
  Ve arada 2007-2010'da DXA YOK. Bu desen, iki DXA çağı arasında bir BASAMAK
  olduğunu düşündürüyor (tarayıcı/yazılım sürümü, bölge yeniden türetimi).

TEST: eğilimi ÇAĞ İÇİNDE tekrar hesapla.
  Çağ A: 2003-2006 (2 döngü)   Çağ B: 2011-2018 (4 döngü)
  Çağ içi eğilimler düz ise, VA-22'deki düşüş ÇAĞLAR ARASI BASAMAKTAN gelir
  ve seküler iddia GERİ ÇEKİLİR.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"


def veri() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "ORTA_NOKTA", "W_MEC", "BMI", "YAS",
                                  "CINSIYET", "GEBE", "ETNIK", "TABAKA", "PSU"])
    vu = pd.read_parquet(GENIS / "vucut.parquet",
                         columns=["SEQN", "DXXAGRAT", "DXXAPFAT", "DXXGPFAT",
                                  "DXXANFM", "DXXGYFM"])
    df = vt.merge(vu, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)
            & df.BMI.notna() & df.W_MEC.notna() & (df.W_MEC > 0) & df.DXXAGRAT.notna()]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["CAG"] = np.where(df.ORTA_NOKTA < 2010, "A (2003-2006)", "B (2011-2018)")
    return df


def egilim(d: pd.DataFrame, y: str) -> tuple | None:
    d = d[[y, "W_MEC", "KUME", "ETNIK", "ORTA_NOKTA", "BMI", "YAS", "KADIN"]].dropna()
    if len(d) < 800 or d.ORTA_NOKTA.nunique() < 2:
        return None
    X = d[["ORTA_NOKTA", "BMI", "YAS", "KADIN"]].copy()
    X["ORTA_NOKTA"] = (X.ORTA_NOKTA - 2010) / 10
    X["BMI"] -= 30; X["YAS"] -= 45
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E",
                                     drop_first=True).astype(float)], axis=1)
    m = sm.WLS(d[y], sm.add_constant(X), weights=d.W_MEC).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    lo, hi = m.conf_int().loc["ORTA_NOKTA"]
    return m.params["ORTA_NOKTA"], lo, hi, m.pvalues["ORTA_NOKTA"], len(d)


def main():
    print("=" * 96); print("VA-22b · DXA ÇAĞ KONTROLÜ"); print("=" * 96)
    df = veri()
    print(f"n={len(df):,}  döngüler: {sorted(df.DONGU.unique())}")

    print("\nÇağ başına ağırlıklı ortalama (BMI düzeltmesiz, ham):")
    for cag, g in df.groupby("CAG"):
        print(f"  {cag:16s} n={len(g):>6,}  "
              f"AG={nh.agirlikli_ortalama(g.DXXAGRAT.values, g.W_MEC.values):.4f}  "
              f"android%={nh.agirlikli_ortalama(g.DXXAPFAT.values, g.W_MEC.values):.2f}  "
              f"gynoid%={nh.agirlikli_ortalama(g.DXXGPFAT.values, g.W_MEC.values):.2f}  "
              f"BMI={nh.agirlikli_ortalama(g.BMI.values, g.W_MEC.values):.2f}")

    print("\n" + "=" * 96)
    print("EĞİLİM: tüm dönem vs ÇAĞ İÇİ (sabit BMI, yaş, cinsiyet, etnik)")
    print("=" * 96)
    print(f"  {'sonlanım':22s} {'kapsam':16s} {'n':>7s} {'/10 yıl':>10s} {'%95 GA':>22s} {'p':>9s}")
    satir = []
    for y, ad in (("DXXAGRAT", "android/gynoid oranı"),
                  ("DXXAPFAT", "android yağ %"),
                  ("DXXGPFAT", "gynoid yağ %")):
        for kapsam, d in (("TÜM DÖNEM", df),
                          ("Çağ A 2003-06", df[df.CAG.str.startswith("A")]),
                          ("Çağ B 2011-18", df[df.CAG.str.startswith("B")])):
            r = egilim(d, y)
            if r is None:
                print(f"  {ad:22s} {kapsam:16s} — yetersiz"); continue
            b, lo, hi, p, n = r
            bayrak = "  ⚠" if (kapsam == "TÜM DÖNEM" and p < 0.05) else ""
            print(f"  {ad:22s} {kapsam:16s} {n:>7,} {b:>+10.4f} "
                  f"[{lo:>+8.4f}, {hi:>+8.4f}] {p:>9.4f}{bayrak}")
            satir.append({"sonlanim": y, "ad": ad, "kapsam": kapsam, "n": n,
                          "katsayi_10yil": b, "alt": lo, "ust": hi, "p": p})
        print()

    out = pd.DataFrame(satir)
    out.to_csv(nh.CIKTI / "va22b_dxa_cag.csv", index=False, encoding="utf-8")

    print("=" * 96); print("KARAR"); print("=" * 96)
    for y, ad in (("DXXAGRAT", "android/gynoid oranı"), ("DXXAPFAT", "android yağ %")):
        s = out[out.sonlanim == y].set_index("kapsam")
        if not {"TÜM DÖNEM", "Çağ A 2003-06", "Çağ B 2011-18"} <= set(s.index):
            continue
        tum, a, b = s.loc["TÜM DÖNEM"], s.loc["Çağ A 2003-06"], s.loc["Çağ B 2011-18"]
        cag_ici_anlamli = (a.p < 0.05 and np.sign(a.katsayi_10yil) == np.sign(tum.katsayi_10yil)) or \
                          (b.p < 0.05 and np.sign(b.katsayi_10yil) == np.sign(tum.katsayi_10yil))
        print(f"\n  {ad}")
        print(f"    tüm dönem : {tum.katsayi_10yil:+.4f} (p={tum.p:.4f})")
        print(f"    çağ A     : {a.katsayi_10yil:+.4f} (p={a.p:.4f})")
        print(f"    çağ B     : {b.katsayi_10yil:+.4f} (p={b.p:.4f})")
        print(f"    -> {'ÇAĞ İÇİNDE DE VAR — eğilim gerçek olabilir' if cag_ici_anlamli else 'ÇAĞ İÇİNDE YOK — düşüş ÇAĞLAR ARASI BASAMAKTAN geliyor, SEKÜLER İDDİA GERİ ÇEKİLİR'}")

    print(f"\nÇıktı: {nh.CIKTI / 'va22b_dxa_cag.csv'}")


if __name__ == "__main__":
    main()
