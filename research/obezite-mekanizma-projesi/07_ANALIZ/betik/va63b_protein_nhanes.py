"""
VA63B - PROTEIN KALDIRACI (PROTEIN LEVERAGE): PROTEIN %E VE ENERJI ALIMI,
NHANES 2017-18 + 2021-23
C-63b Component A (T806 tasarimindan) in-silico kosumu (recall vekili).

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES DR1TOT I/J (1. gun guvenilir recall DR1DRSTZ==1) + DXX + DEMO +
  BMX. Agirliklar: WTDRD1 havuzda /2. Nutrientler etiket-dogrulandi:
  DR1TPROT (g), DR1TKCAL (kcal).

BIRINCIL SONLANIM (mekanizma): toplam enerji alimi DR1TKCAL.
  Protein kaldirac ongurusu: protein %E azaldikca enerji alimi artar
  (egim negatif). Maruziyet: protein%E = 4*DR1TPROT/DR1TKCAL*100
  (medyan ~%15). M1: enerji ~ prot%E + yas/cinsiyet/irt/PIR/dongu;
  M2: M1 + BMXWT (vucut agirligi).
  ONEMLI SINIRLAMA: %E paydasi enerjinin kendisidir - mekanik negatif
  baglantı bileseni vardir (payda kurgusu). Mutlak-protein (g/gun)
  duyarliligi (protG_enerji_m1: enerji ~ DR1TPROT + kovaryatlar +
  agirlik) bu kurguyu ayirmak icindir; ikisi birlikte okunur.
IKINCIL: DXA yag% ~ prot%E + kovaryatlar + DR1TKCAL (protE_dxa_m1).
HC1 robust SE.

SINIRLAMALAR (onceden yazildi)
  1. Recall proteini != idrar-azotu biyobelirteci: T806 tasarimi
     biyobelirtecli PLH kohortu ister; tek 24-saat recall hem olcum
     hatasi hem gun-ici varyans tasir (sonumleme).
  2. UPF-duzeltmeli oran serisi YOK: gida-duzeyi veri (DR1IFF)
     erisilemedi (T815); islenmis-gida kaynagi ayrilamaz.
  3. Isokalorik protein-seyreltme RCT'si kosulmadi - tasarim bileseni
     acik kalir. Kesitsel: diyet-yapma davranisi ters nedensellik
     yaratabilir (sismanlar protein%ce... bkz tur notu).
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


def protein_yuzde(gram: float, kcal: float) -> float:
    """Protein gramini enerji yuzdesine cevirir (4 kcal/g)."""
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
    bmx = _oku(f"BMX_{sonek}")
    dr = _oku(f"DR1TOT_{sonek}")[["SEQN", "DR1DRSTZ", "DR1TKCAL", "DR1TPROT", "WTDRD1"]]
    df = demo.merge(dxa, on="SEQN", how="inner").merge(dr, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df[df["DR1DRSTZ"] == 1]
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTDRD1", "DR1TKCAL", "DR1TPROT", "BMXWT"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100) & (df["DR1TKCAL"] > 500)]
    df["protE"] = [protein_yuzde(g, k) for g, k in zip(df["DR1TPROT"], df["DR1TKCAL"])]
    df["agirlik"] = df["WTDRD1"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_kur(df: pd.DataFrame, maruz: str, sonlanim: str, ek: list[str]) -> dict:
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu", *ek]],
        columns=["RIDSEX", "RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([df[[maruz]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df))}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    print(f"n={len(df)} protE medyan=%{df['protE'].median():.1f}")
    satirlar = []
    satirlar.append({"term": "protE_enerji_m1", **model_kur(df, "protE", "DR1TKCAL", [])})
    satirlar.append({"term": "protE_enerji_m2", **model_kur(df, "protE", "DR1TKCAL", ["BMXWT"])})
    satirlar.append({"term": "protE_dxa_m1", **model_kur(df, "protE", "yag_yuzde", ["DR1TKCAL"])})
    satirlar.append({"term": "protG_enerji_m1", **model_kur(df, "DR1TPROT", "DR1TKCAL", ["BMXWT"])})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA63B-protein.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
