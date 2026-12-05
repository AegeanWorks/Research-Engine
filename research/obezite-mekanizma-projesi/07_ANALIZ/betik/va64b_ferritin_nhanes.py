"""
VA64B - SERUM FERRITIN (CRP-DUZELTMELI) VE DXA TOPLAM YAG YUZDESI,
NHANES 2017-18 + 2021-23, YAS 20-59, CINSIYETE GORE AYRI
C-64b Component A (T807 tasarimindan) in-silico kosumu.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES FERTIN/HSCRP I/J + DXX + DEMO + BMX. Ferritin LBXFER (ng/mL),
  CRP LBXHSCRP (mg/L) - ikisi de dosya etiketlerinden dogrulandi.
  Agirlik: MEC (WTMEC2YR) havuzda /2 (ferritin dosyasi agirliksizdir;
  alt-orneklem tam-tanimli degilse agirlik tutarliligi sinirli - kayitli).

MARUZIYET (birincil tek)
  log-ferritin. Birincil modeller CINSIYETE GORE AYRI (demir
  fizyolojisi farkli). M1: logCRP duzeltmeli (tasarimin CRP-duzeltmesi
  talebinin kesitsel karsiligi); M0: CRP'siz duyarlilik.
  Kovaryatlar: yas/irt/INDFMPIR/dongu (+M1'de logCRP).

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100. Ikincil: BMI.
  HC1 robust SE.

SINIRLAMALAR (onceden yazildi)
  1. Tek ferritin olcumu: T807 tasarimi TEKRARLI ferritin + hepsidin
     ister; hepsidin NHANES halka dosyalarinda YOKTUR. Tek-olcum
     ic-olcu hatasi (regresyon sulmesi) beklenir.
  2. CRP duzeltmesi tek-olcum kovaryatiyla: kronik dusuk-duzey
     inflamasyonun artik karistirmasi kalabilir (adipozite CRP'yi
     yukseltir - asiri-duzeltme riski ters yonde).
  3. Kesitsel: demir-adipozite yonu ayrilamaz (ferritin akut-faz
     reaktandir; obezitede yukselen CRP ferritini de sisenebilir).
  4. Demir-azaltma RCT'si ve fortifikasyon-ayristirmasi kosulmadi -
     tasarim bilesenleri acik kalir.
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


def log_guvenli(x) -> float:
    """Pozitif degerin dogal logu; <=0/NaN ise NaN."""
    deger = float(x) if not pd.isna(x) else float("nan")
    return float(np.log(deger)) if deger > 0 else float("nan")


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
    fer = _oku(f"FERTIN_{sonek}")[["SEQN", "LBXFER"]]
    crp = _oku(f"HSCRP_{sonek}")[["SEQN", "LBXHSCRP"]]
    bmx = _oku(f"BMX_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner")
    df = df.merge(fer, on="SEQN", how="inner").merge(crp, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df["logfer"] = [log_guvenli(v) for v in df["LBXFER"]]
    df["logcrp"] = [log_guvenli(v) for v in df["LBXHSCRP"]]
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTMEC2YR", "logfer"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100) & df["RIDAGEYR"].between(20, 59)]
    df["agirlik"] = df["WTMEC2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_satirlari(df: pd.DataFrame, etiket: str) -> list[dict]:
    satirlar = []
    for sonlanim, son_ek in [("yag_yuzde", "dxa"), ("BMXBMI", "bmi")]:
        d = df.dropna(subset=[sonlanim]) if sonlanim == "BMXBMI" else df
        for ek, ad in [([], "m0"), (["logcrp"], "m1")]:
            dd = d.dropna(subset=ek) if ek else d
            kov = pd.get_dummies(
                dd[["RIDAGEYR", "INDFMPIR", "RIDRETH3", "dongu", *ek]],
                columns=["RIDRETH3", "dongu"], drop_first=True, dtype=float,
            ).reset_index(drop=True)
            X = sm.add_constant(pd.concat([dd[["logfer"]].reset_index(drop=True), kov], axis=1).astype(float))
            sonuc = sm.WLS(dd[sonlanim].astype(float).values, X.values, weights=dd["agirlik"].values).fit(cov_type="HC1")
            est = float(sonuc.params[1])
            se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
            satirlar.append({"term": f"fer_{etiket}_{ad}_{son_ek}", "estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(dd))})
    return satirlar


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    satirlar = []
    for kod, etiket in [(2, "kadin"), (1, "erkek")]:
        satirlar.extend(model_satirlari(df[df["RIDSEX"] == kod], etiket))
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA64B-ferritin.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
