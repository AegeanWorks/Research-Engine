"""
VA68B - SON 1 YIL KILO DEGISIMI (OZ-BILDIRIM) VE DXA TOPLAM YAG YUZDESI,
NHANES 2017-18 + 2021-23, GECEN YIL DIYET YAPANLARDA
C-68b Component A (T762 tasarimindan) in-silico kosumu ( retrospektif vekil).

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES WHQ I/J + DEMO + DXX + BMX; yas 20-59. Agirlik: MEC /2.
  Degiskenler etiket-dogrulandi: WHD020 (simdiki oz-bildirim kg/lb),
  WHD050 (1 yil onceki oz-bildirim), WHQ070 (gecen yil kilo verme denemesi;
  kodlama dosya-ici dogrulandi: WHD080A yalniz WHQ070=1'de dolu).

MARUZIYET (birincil tek)
  delta5 = (WHD020-WHD050) lb -> kg, 5 kg birimi. |delta|>60 kg
  olanlar olasi-olmayan rapor sayilip DISLANDI (onceden kayitli).
BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Birincil evren: gecen yil kilo vermeyi deneyenler (WHQ070=1) -
  tasarimin plato penceresi populasyonu vekili.
  Model: yag% ~ delta5 + yas/cinsiyet/irt/PIR/dongu (+tum-evren modelinde
  diyetci gostergesi). Ikincil: BMI. HC1 robust SE.

SINIRLAMALAR (onceden yazildi)
  1. TASARIM CEKIRDEGI YOK: T762 haftalik Flint-VAS + uyku kalitesi +
     ozellik EI + bireysel-k plato-penceresi olcumu ister; hicbiri
     NHANES'te yoktur. Bu kosum 1-yillik retrospektif degisimin
     kesitsel vekilidir; plato mekanizmasi sinanmaz.
  2. Oz-bildirim agirliklari: 1-yil-onceki hatirama + sosyal-begenirlik
     hatasi; delta sistematik kucultulebilir (ozellikle kaybedenlerde).
  3. Kesitsel: degisim ile bilesim ayni ankette; yonde belirsizlik.
  4. VA-06 (kilo dongusu sayisi x bilesim) ile aile komsulugu vardir;
     estimand farklidir (son-1-yil degisim x diyetci durumu).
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
LB_KG = 0.4536
MAKS_DELTA_KG = 60.0


def delta_kg(simdiki_lb: float, onceki_lb: float) -> float:
    """1-yillik kilo degisimi (kg): (simdiki - 1yil onceki) x 0.4536."""
    return (float(simdiki_lb) - float(onceki_lb)) * LB_KG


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
    whq = _oku(f"WHQ_{sonek}")[["SEQN", "WHD020", "WHD050", "WHQ070"]]
    df = demo.merge(dxa, on="SEQN", how="inner").merge(whq, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df["delta_kg"] = [delta_kg(a, b) if pd.notna(a) and pd.notna(b) else float("nan") for a, b in zip(df["WHD020"], df["WHD050"])]
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTMEC2YR", "delta_kg", "WHQ070"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100) & df["RIDAGEYR"].between(20, 59) & (df["delta_kg"].abs() <= MAKS_DELTA_KG)]
    df["delta5"] = df["delta_kg"] / 5.0
    df["diyetci"] = (df["WHQ070"] == 1).astype(int)
    df["agirlik"] = df["WTMEC2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_kur(df: pd.DataFrame, sonlanim: str, ek: list[str]) -> dict:
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu", *ek]],
        columns=["RIDSEX", "RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([df[["delta5"]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df))}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    diyetci = df[df["diyetci"] == 1]
    print(f"tum n={len(df)} diyetci n={len(diyetci)} delta5 medyan={diyetci['delta5'].median():.2f}")
    satirlar = []
    satirlar.append({"term": "delta_diyetci_m1_dxa", **model_kur(diyetci, "yag_yuzde", [])})
    satirlar.append({"term": "delta_tumu_m1_dxa", **model_kur(df, "yag_yuzde", ["diyetci"])})
    dfb = diyetci.dropna(subset=["BMXBMI"])
    satirlar.append({"term": "delta_diyetci_m1_bmi", **model_kur(dfb, "BMXBMI", [])})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA68B-plato.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
