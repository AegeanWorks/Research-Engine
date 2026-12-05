"""
VA56B - URINER FTALAT METABOLITLERI VE DXA TOPLAM YAG YUZDESI, NHANES 2017-18 + 2021-23
C-56b Component A (T799 tasarimindan) in-silico kosumu.

============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
============================================================================
VERI
  NHANES PHTHTE I/J donguleri (spot idrar metabolitleri, ug/L) + DXX I/J
  (DXA) + DEMO I/J. Uriner alt-orneklem agirliklari (WTSB2YR) havuzda /2.

MARUZIYET (log ug/L; DEHP molar toplam)
  DEHPmolar = MEHP(URXMHP, 278.34) + MEHHP(URXMHH, 292.33) +
              MEOHP(URXMOH, 290.31) + MECPP(URXECP, 308.33)  [umol/L]
  MEP  = URXMEP   (DEP)
  MBP  = URXMBP   (DnBP)
  MiBP = URXMIB   (DiBP)
  MCOH = URXMCOH  (DINCH oksidasyon metaboliti - yedek malzeme)
  MCOP = URXCOP   (DiNP)

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Birincil model: ondalik (decile) skorlariyla qgcomp-benzeri ortak etki
  (joint psi) + yas/cinsiyet/irt/INDFMPIR/dongu. HC1 robust SE
  (T810/T811'deki cluster-SE anomalisi nedeniyle).
  Yorum kurali: psi yonu + bilesik agirliklari; ozellikle MCOH (DINCH)
  isareti "yedek malzeme" sorusuna kesisel yanit verir (nedensel degil).

SINIRLAMALAR (onceden yazildi)
  1. Kesitsel + TEK spot idrar: ftalat metabolitleri cok kisa yari-omurlu;
     tek olcum sönümleme yaratir (T799 tasarimi tekrarli olcum + ICC
     duzeltmesi ister; bu kosumda YOK).
  2. Kreatinin duzeltmesi yok: dosyadaki *LC degiskenleri T811'de
     tanilandigi gibi kullanilamaz (medyan 0/maks 1); I/J uriner
     kreatinini yerelde yok. Duzeltilmemis ug/L; seyreltme olcu hatasi.
  3. qgcomp dogrusal-on varsayar.
============================================================================
"""

from __future__ import annotations

from math import erf, sqrt

import numpy as np
import pandas as pd
import pyreadstat
import istatistik as sm

import nhanes as nh

DONGULER = ["I", "J"]
DEHP_AGIRLIKLARI = {"URXMHP": 278.34, "URXMHH": 292.33, "URXMOH": 290.31, "URXECP": 308.33}
TEKIL = {"MEP": "URXMEP", "MBP": "URXMBP", "MiBP": "URXMIB", "MCOH": "URXMCOH", "MCOP": "URXCOP"}
ANALITLER = ["DEHPmolar", *TEKIL.keys()]
KOVARIATLER = ["RIDAGEYR", "RIDSEX", "INDFMPIR"]


def ondalik_skoru(s: pd.Series) -> pd.Series:
    """Sürekli diziyi 0-9 ondalık skoruna çevirir (sıra yüzdesi tabanlı)."""
    skor = np.floor(s.rank(pct=True) * 10).astype(int)
    return skor.clip(upper=9)


def p_degeri(est: float, se: float) -> float:
    z = abs(est / se) if se > 0 else 0.0
    return float(2 * (1 - 0.5 * (1 + erf(z / sqrt(2)))))


def _oku(dosya: str) -> pd.DataFrame:
    hedef = nh.HAM / f"{dosya}.xpt"
    try:
        df, _ = pyreadstat.read_xport(str(hedef), encoding="latin1")
    except Exception:
        df, _ = pyreadstat.read_xport(str(hedef))
    return df


def dongu_yukle(sonek: str) -> pd.DataFrame:
    ftalat = _oku(f"PHTHTE_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    demo = _oku(f"DEMO_{sonek}")
    df = ftalat.merge(dxa, on="SEQN", how="inner").merge(demo, on="SEQN", how="inner")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    molar = sum(df[sutun] / mw for sutun, mw in DEHP_AGIRLIKLARI.items())
    df["DEHPmolar"] = molar
    for ad, sutun in TEKIL.items():
        df[ad] = df[sutun]
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    gerek = ["yag_yuzde", "DXDTOFAT", *ANALITLER, *KOVARIATLER, "RIDRETH3", "WTSB2YR"]
    df = df.dropna(subset=gerek)
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100)]
    for ad in ANALITLER:
        df = df[df[ad] > 0]
    df["agirlik"] = df["WTSB2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    n = len(df)
    y = df["yag_yuzde"].astype(float).values
    w = df["agirlik"].values
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu"]],
        columns=["RIDSEX", "RIDRETH3", "dongu"],
        drop_first=True,
        dtype=float,
    ).reset_index(drop=True)
    loglar = {ad: np.log(df[ad].astype(float)) for ad in ANALITLER}
    skorlar = pd.DataFrame({ad: ondalik_skoru(s) for ad, s in loglar.items()}).reset_index(drop=True)
    X = sm.add_constant(pd.concat([skorlar, kov], axis=1).astype(float))
    sonuc = sm.WLS(y, X.values, weights=w).fit(cov_type="HC1")
    adlar = list(X.columns)
    kats = sonuc.params
    kovmat = np.asarray(sonuc.cov_params())
    satirlar = []
    q_idx = [adlar.index(ad) for ad in ANALITLER]
    psi = float(kats[q_idx].sum())
    psi_se = float(np.sqrt(kovmat[np.ix_(q_idx, q_idx)].sum()))
    satirlar.append(
        {"term": "joint_psi", "estimate": psi, "se": psi_se, "p": p_degeri(psi, psi_se), "n": n}
    )
    for ad, ix in zip(ANALITLER, q_idx):
        se = float(kovmat[ix, ix] ** 0.5)
        satirlar.append(
            {"term": ad, "estimate": float(kats[ix]), "se": se,
             "p": p_degeri(float(kats[ix]), se), "n": n}
        )
    for ad, s in loglar.items():
        Xt = sm.add_constant(
            pd.concat([s.rename(ad).reset_index(drop=True), kov], axis=1).astype(float)
        )
        st = sm.WLS(y, Xt.values, weights=w).fit(cov_type="HC1")
        c = float(st.params[1])
        se = float(np.asarray(st.cov_params())[1, 1] ** 0.5)
        satirlar.append(
            {"term": f"tek:{ad}", "estimate": c, "se": se, "p": p_degeri(c, se), "n": n}
        )
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA56B-ftalat-karisim.csv"
    cikti.to_csv(hedef, index=False)
    print(f"n={n} joint_psi={psi:.3f} (SE {psi_se:.3f}, p={satirlar[0]['p']:.3g})")
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
