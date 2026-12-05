"""
VA33B - ALERJI-ENDIKASYONLU ILAC KULLANIMI VE DXA TOPLAM YAG YUZDESI / BMI,
NHANES 2017-18 + 2021-23
C-33b Component A (T776 tasarimindan) in-silico kosumu - vekil tanim.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
MARUZIYET (vekil tanim - ONEMLI)
  RXDDRGID opak Multum kimlikleridir (yerel sozluk yok; bkz. T813) ->
  H1/H3 sinifi, sedatif kusak ve doz AYRILAMAZ. Maruziyet ENDIKASYON
  vekiliyle tanimlandi: gecen ay kullanilan (RXDUSE==1) ilaclardan
  herhangi birinin nedeni (RXDRSD1-3) su ifadeleri iceriyorsa:
  'allergic rhinitis', 'allergy', 'hay fever', 'urticaria'.
  (Dermatit/dokuntu ifadeleri bilerek DISARIDA: topikal/glukokortikoid
  sulandirmasini onlemek icin ifade-ozgullugu secildi.)

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Model: yag% ~ alerjiEndikasyonu + yas/cinsiyet/irt/PIR/dongu.
  Ikincil: ayni model BMI ile. HC1 robust SE; agirliklar MEC /2.

SINIRLAMALAR (onceden yazildi)
  1. SINIF VEJETASYONU YOK: T776 tasarimi H3 agirlik-cikarma + ayni
     modelde uc-ligand doz-yanit/H1-ters-cevirme ister; bu vekil
     H3/H1 hicbirini AYIRAMAZ. Kosum 'alerji ilaci kullanan' farkini
     olcer, farmakolojik mekanizmayi DEGIL.
  2. OTC eksik yakalama: recetesiz antihistaminikler RXQ listesinde
     kotu temsil edilir; maruziyet yanlis-siniflandirmasi (yonu
     belirsiz, buyuk olasilikla referans grubuna sizinti).
  3. Kesitsel: atopi-adipozite karistirmasi (etik, astim komorbitesi)
     ve ters nedensellik ayrilamaz.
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
ANAHTARLAR = ["allergic rhinitis", "allergy", "hay fever", "urticaria"]


def neden_eslesiyor(metin) -> bool:
    """Neden metni alerji anahtarlarindan birini iceriyor mu?"""
    govde = str(metin).lower()
    return any(a in govde for a in ANAHTARLAR)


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


def alerji_bayrak(sonek: str) -> pd.Series:
    """SEQN bazinda alerji-endikasyon bayragi (1/0)."""
    rx = _oku(f"RXQ_RX_{sonek}")
    rx = rx[rx["RXDUSE"] == 1]
    metin = (
        rx["RXDRSD1"].astype(str).str.lower()
        + " | "
        + rx["RXDRSD2"].astype(str).str.lower()
        + " | "
        + rx["RXDRSD3"].astype(str).str.lower()
    )
    eslesme = metin.str.contains("|".join(ANAHTARLAR), regex=True)
    bayrak = eslesme.groupby(rx["SEQN"]).max().astype(int)
    bayrak.name = "antihistaminik"
    return bayrak


def dongu_yukle(sonek: str) -> pd.DataFrame:
    demo = _oku(f"DEMO_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    bmx = _oku(f"BMX_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    bayrak = alerji_bayrak(sonek)
    df = df.set_index("SEQN")
    df["antihistaminik"] = bayrak.reindex(df.index).fillna(0).astype(int)
    df = df.reset_index()
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTMEC2YR"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100)]
    df["agirlik"] = df["WTMEC2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_kur(df: pd.DataFrame, sonlanim: str) -> dict:
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu"]],
        columns=["RIDSEX", "RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([df[["antihistaminik"]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df)), "n_maruz": int(df["antihistaminik"].sum())}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    satirlar = [{"term": "antihistaminik_m1_dxa", **model_kur(df, "yag_yuzde")} ]
    dfb = df.dropna(subset=["BMXBMI"])
    satirlar.append({"term": "antihistaminik_m1_bmi", **model_kur(dfb, "BMXBMI")})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA33B-antihistaminik.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
