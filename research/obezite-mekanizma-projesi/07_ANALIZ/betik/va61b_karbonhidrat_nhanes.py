"""
VA61B - KARBONHIDRAT MIKTARI (%E) VE DXA TOPLAM YAG YUZDESI, NHANES 2017-18 + 2021-23
C-61b Component A (T804 tasarimindan) in-silico kosumu - MIKTAR vekili.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES DR1TOT I/J (1. gun, guvenilir recall DR1DRSTZ==1) + DXX + DEMO.
  Agirliklar: WTDRD1 (diyet 1. gun) havuzda /2. Nutrientler dosya
  etiketlerinden dogrulandi: DR1TCARB (g), DR1TSUGR (g), DR1TFIBE (g),
  DR1TKCAL (kcal).

MARUZIYET (birincil tek)
  karb%E = 4*DR1TCARB/DR1TKCAL*100 (enerji yuzdesi).
  Ikincil: seker%E = 4*DR1TSUGR/DR1TKCAL*100.
  ONEMLI SAPMA: T804 tasarimi GLISEMIK INDEKS ister; NHANES DR1TOT'ta
  GI degiskeni YOKTUR. Bu kosum MIKTAR karsiligidir, GI karsiligi degil.

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  M1: yag% ~ karb%E + yas/cinsiyet/irt/PIR/dongu + DR1TKCAL (enerji).
  M2: M1 + DR1TFIBE (lif; GI'nin kismen vekili kalite duzeltmesi).
  Ikincil ayni modeller seker%E ve BMI ile. HC1 robust SE.

SINIRLAMALAR (onceden yazildi)
  1. Miktar != GI: dusuk-GI etkisinin miktar vekiliyle sinanmasi
     tasarimin kendisinden farklidir; yorumda GI iddiasi TASINMAZ.
  2. UPF duzeltmesi YOK: gida-kodu duzeyi veri (DR1IFF) erisilemedi
     (T815); islenmis-gida karistirmasi acik kalir.
  3. Tek 24-saat recall: gun-ici varyans genis; sönümleme beklenir.
     Diyet yapma davranisi (formasyon) ters nedensellik yaratabilir.
  4. Insulin-kelepce alt-calismasi, dusuk-GI RCT ve net-GL ulke serisi
     (VA-187) bu kosumda YOK - tasarim bileşenleri acik kalir.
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


def karb_yuzde(gram: float, kcal: float) -> float:
    """Gram -> enerji yuzdesi (karbonhidrat/şeker 4 kcal/g)."""
    return float(gram) * 4.0 / float(kcal) * 100.0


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
    dr = _oku(f"DR1TOT_{sonek}")[["SEQN", "DR1DRSTZ", "DR1TKCAL", "DR1TCARB", "DR1TSUGR", "DR1TFIBE", "WTDRD1"]]
    bmx = _oku(f"BMX_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner").merge(dr, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df[df["DR1DRSTZ"] == 1]
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTDRD1", "DR1TKCAL", "DR1TCARB", "DR1TSUGR", "DR1TFIBE"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100) & (df["DR1TKCAL"] > 500)]
    df["karbE"] = [karb_yuzde(g, k) for g, k in zip(df["DR1TCARB"], df["DR1TKCAL"])]
    df["sekerE"] = [karb_yuzde(g, k) for g, k in zip(df["DR1TSUGR"], df["DR1TKCAL"])]
    df["agirlik"] = df["WTDRD1"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_kur(df: pd.DataFrame, maruz: str, sonlanim: str, ek: list[str]) -> dict:
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu", "DR1TKCAL", *ek]],
        columns=["RIDSEX", "RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([df[[maruz]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df))}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    print(f"n={len(df)} karbE medyan=%{df['karbE'].median():.1f} sekerE medyan=%{df['sekerE'].median():.1f}")
    satirlar = []
    satirlar.append({"term": "karb_m1_dxa", **model_kur(df, "karbE", "yag_yuzde", [])})
    satirlar.append({"term": "karb_m2_dxa", **model_kur(df, "karbE", "yag_yuzde", ["DR1TFIBE"])})
    satirlar.append({"term": "seker_m2_dxa", **model_kur(df, "sekerE", "yag_yuzde", ["DR1TFIBE"])})
    dfb = df.dropna(subset=["BMXBMI"])
    satirlar.append({"term": "karb_m2_bmi", **model_kur(dfb, "karbE", "BMXBMI", ["DR1TFIBE"])})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA61B-karbonhidrat.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
