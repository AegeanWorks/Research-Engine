"""
VA60B - DIYETSEL 18:2 POLIANSATURAMMIS (LINOLEAT) ALIMI VE DXA TOPLAM YAG YUZDESI,
NHANES 2017-18 + 2021-23
C-60b Component A (T803 tasarimindan) in-silico kosumu - ALIM vekili.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES DR1TOT I/J (1. gun guvenilir recall DR1DRSTZ==1) + DXX + DEMO +
  BMX. DR1TP182 (g) dosya etiketinden dogrulandi: 'PFA 18:2
  (Octadecadienoic)'. Agirliklar: WTDRD1 havuzda /2.

MARUZIYET (birincil tek)
  18:2 alimi, 10 g/gun biriminde (DR1TP182/10).
  ONEMLI SAPMA: T803 tasariminin cekirdegi TEKRARLI serum LA/oksilipin
  akimidir (AA/DGLA ayrimi + FADS tabakalasma + eslesmis adipoz-serum
  serisi). Bu kosum DIYETSEL ALIM vekilidir: alim, serum LA/oksilipin
  akisini (uzama/doymama + adipoz donusumu + oksidasyon) temsil ETMEZ.
BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  M1: yag% ~ linoleat10 + yas/cinsiyet/irt/PIR/dongu + DR1TKCAL (enerji).
  Ikincil: ayni model BMI ile. HC1 robust SE.

SINIRLAMALAR (onceden yazildi)
  1. Alim != serum akisi (yukari): tek 24-saat recall olcum hatasi
     (sonumleme); 18:2 toplami izomerleri ayirmaz (LA vs CLA).
  2. FADS tabakalasmasi ve AA/DGLA ayrim YOK (genotip/serum yok).
  3. Eslesmis adipoz-serum serisi ve tekrarli olcum kosulmadi -
     tasarim bilesenleri acik kalir. Kesitsel ters nedensellik.
=============================================================================
"""

from __future__ import annotations

from math import erf, sqrt

import numpy as np
import pandas as pd
import pyreadstat
import istatistik as sm

import nhanes as nh

DONGULER = ["I", "J"]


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
    demo = _oku(f"DEMO_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    bmx = _oku(f"BMX_{sonek}")
    dr = _oku(f"DR1TOT_{sonek}")[["SEQN", "DR1DRSTZ", "DR1TKCAL", "DR1TP182", "WTDRD1"]]
    df = demo.merge(dxa, on="SEQN", how="inner").merge(dr, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df[df["DR1DRSTZ"] == 1]
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTDRD1", "DR1TKCAL", "DR1TP182"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100) & (df["DR1TKCAL"] > 500)]
    df["linoleat10"] = df["DR1TP182"] / 10.0
    df["agirlik"] = df["WTDRD1"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_kur(df: pd.DataFrame, sonlanim: str) -> dict:
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu", "DR1TKCAL"]],
        columns=["RIDSEX", "RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([df[["linoleat10"]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df))}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    print(f"n={len(df)} linoleat10 medyan={df['linoleat10'].median():.2f} (medyan alim {df['linoleat10'].median()*10:.1f} g)")
    satirlar = [{"term": "linoleat_m1_dxa", **model_kur(df, "yag_yuzde")} ]
    dfb = df.dropna(subset=["BMXBMI"])
    satirlar.append({"term": "linoleat_m1_bmi", **model_kur(dfb, "BMXBMI")})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA60B-linoleat.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
