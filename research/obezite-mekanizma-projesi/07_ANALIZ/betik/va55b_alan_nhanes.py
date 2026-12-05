"""
VA55B - ALAN-AYRISIKLI FIZIKSEL AKTIVITE (GPAQ) VE DXA TOPLAM YAG YUZDESI,
NHANES 2017-18 + 2021-23
C-55b Component A (T798 tasarimindan) in-silico kosumu (anket vekili).

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES PAQ I/J (GPAQ alan dakikalari, etiket-dogrulandi) + DXX + DEMO +
  BMX. Agirlik: MEC (WTMEC2YR) havuzda /2. Evren: DXA olculenler.

MARUZIYET (alanlar, GPAQ standart skorlama):
  is        = gun*gorkemli? -> PAQ610xPAD615x8 + PAQ625xPAD630x4 (MET-dk/hf)
  ulasim    = PAQ640xPAD645x4
  rekreasyon= PAQ655xPAD660x8 + PAQ670xPAD675x4
  sedaneter = PAD680 (tipik gun oturma dakikasi; NEAT'in ters vekili)
  Birimler: alanlar 1000 MET-dk/hf, sedaneter 60 dk/gun.

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  M1: yag% ~ is+ulasim+rekreasyon (ayni modelde) + yas/cinsiyet/irt/PIR/dongu.
  M2: M1 + sedaneter. Ikincil: ayni modeller BMI ile. HC1 robust SE.

SINIRLAMALAR (onceden yazildi)
  1. GPAQ oz-bildirim != DLW alan-enerjisi: T798 tasarimi DLW-alan
     serisi ister; anket alanlari enerji harcamasi degil raporlanmis
     sure-siddet carpimidir (sosyal begenirlik + recall hatasi).
  2. NEAT ancak kismen: is dakikalari ve sedanter sure NEAT'i tam
     temsil etmez (arka-plan kas aktivitesi olculemez). BEE mekanizmasi
     (VA-181) bu kosumda TEST EDILMEDI.
  3. Kesitsel ters nedensellik: ozellikle rekreasyon alani (adiposite ->
     daha az rekreasyonel aktivite) ile karisir.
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
ALANLAR = ["is1000", "ulasim1000", "rekreasyon1000"]


def met_dakika(gun, dakika, met):
    """GPAQ alan skoru: gun x dakika x MET (MET-dk/hafta); eksikse 0."""
    g = np.asarray(gun, dtype=float)
    d = np.asarray(dakika, dtype=float)
    sonuc = np.where(np.isnan(g) | np.isnan(d), 0.0, g * d * float(met))
    return float(sonuc) if np.ndim(sonuc) == 0 else sonuc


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
    paq = _oku(f"PAQ_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner").merge(paq, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df["is1000"] = (met_dakika(df["PAQ610"], df["PAD615"], 8) + met_dakika(df["PAQ625"], df["PAD630"], 4)) / 1000.0
    df["ulasim1000"] = met_dakika(df["PAQ640"], df["PAD645"], 4) / 1000.0
    df["rekreasyon1000"] = (met_dakika(df["PAQ655"], df["PAD660"], 8) + met_dakika(df["PAQ670"], df["PAD675"], 4)) / 1000.0
    df["sedanter60"] = df["PAD680"] / 60.0
    gerek = ["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTMEC2YR", *ALANLAR]
    df = df.dropna(subset=gerek)
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100)]
    df["agirlik"] = df["WTMEC2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_satirlari(df: pd.DataFrame, sonlanim: str, ek: list[str], etiket: str) -> list[dict]:
    d = df.dropna(subset=ek) if ek else df
    kov = pd.get_dummies(
        d[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu"]],
        columns=["RIDSEX", "RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    maruz = d[[*ALANLAR, *ek]].reset_index(drop=True)
    X = sm.add_constant(pd.concat([maruz, kov], axis=1).astype(float))
    sonuc = sm.WLS(d[sonlanim].astype(float).values, X.values, weights=d["agirlik"].values).fit(cov_type="HC1")
    adlar = list(X.columns)
    kovmat = np.asarray(sonuc.cov_params())
    satirlar = []
    for ad in [*ALANLAR, *ek]:
        ix = adlar.index(ad)
        est = float(sonuc.params[ix])
        se = float(kovmat[ix, ix] ** 0.5)
        onad = "sedanter" if ad == "sedanter60" else f"alan_{ad.replace('1000','')}"
        satirlar.append({"term": f"{onad}_{etiket}", "estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(d))})
    return satirlar


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    print(f"n={len(df)} is medyan={df['is1000'].median():.2f} ulasim={df['ulasim1000'].median():.2f} rekreasyon={df['rekreasyon1000'].median():.2f} (1000 MET-dk/hf)")
    satirlar = []
    satirlar.extend(model_satirlari(df, "yag_yuzde", [], "m1_dxa"))
    satirlar.extend(model_satirlari(df, "yag_yuzde", ["sedanter60"], "m2_dxa"))
    dfb = df.dropna(subset=["BMXBMI"]).copy()
    satirlar.extend(model_satirlari(dfb, "BMXBMI", ["sedanter60"], "m2_bmi"))
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA55B-alan.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
