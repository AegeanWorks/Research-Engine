"""
VA34B - ASIT-BASTIRICI ENDIKASYONLU ILAC KULLANIMI VE DXA YAG YUZDESI / BMI,
NHANES 2017-18 + 2021-23
C-34b Component A (T777 tasarimindan) in-silico kosumu.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
MARUZIYET (vekil tanim - ONEMLI)
  RXDDRGID opak Multum kimlikleridir (yerel sozluk yok; bkz. T813) ->
  H2RA/PPI ayrimi YAPILAMAZ. Maruziyet ENDIKASYON vekiliyle tanimlandi:
  gecen ay kullanilan (RXDUSE==1) ilaclardan herhangi birinin nedeni
  (RXDRSD1-3) su acid-ifrazat anahtarlarindan birini iceriyorsa:
  gastro-esophageal reflux / gastroesophageal reflux / dyspepsia /
  heartburn / gastric ulcer / duodenal ulcer / peptic ulcer / gastritis.
  (Bare 'ulcer' yerine ifadeler kullanildi; 'ulcerative colitis' disari
  birakilir - asit baskilama endikasyonu degildir.)

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Model: yag% ~ asitEndikasyonu + yas/cinsiyet/irt/PIR/dongu.
  Ikincil: ayni model BMI (BMXBMI) ile. HC1 robust SE.
  Agirliklar: MEC (WTMEC2YR) havuzda /2.
  YORUM UYARISI: ters nedensellik baskindir - adiposite GERD'yi
  dogurur; bu kesitsel fark ilac etkisini DEGIL endikasyon
  karistirmasini olcer. H2RA-vs-PPI karsilastirmasi YOKTUR.

SINIRLAMALAR (onceden yazildi)
  1. Prevalent gecen-ay penceresi: T777 tasarimi endikasyon-eslesmis
     yeni-kullanici hedef-denemesi (H2RA vs PPI) ister; burada
     sinif ayrimi ve yikanma (washout) YOK.
  2. Endikasyon vekili: her ilac asit-bastirici degildir (orn. prokinetik,
     sukralfat); tersi de gecerli (endikasyonu bos birakilan PP).
  3. Kesitsel: yon belirsiz (bkz. YORUM UYARISI).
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
ANAHTARLAR = [
    "gastro-esophageal reflux", "gastroesophageal reflux", "dyspepsia",
    "heartburn", "gastric ulcer", "duodenal ulcer", "peptic ulcer", "gastritis",
]


def neden_eslesiyor(metin) -> bool:
    """Neden metni asit anahtarlarindan birini iceriyor mu?"""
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


def asit_bayrak(sonek: str) -> pd.Series:
    """SEQN bazinda asit-endikasyon bayragi (1/0)."""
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
    bayrak.name = "asitbastirici"
    return bayrak


def dongu_yukle(sonek: str) -> pd.DataFrame:
    demo = _oku(f"DEMO_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    bmx = _oku(f"BMX_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    bayrak = asit_bayrak(sonek)
    df = df.set_index("SEQN")
    df["asitbastirici"] = bayrak.reindex(df.index).fillna(0).astype(int)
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
    X = sm.add_constant(pd.concat([df[["asitbastirici"]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df)), "n_maruz": int(df["asitbastirici"].sum())}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    satirlar = [{"term": "asitbastirici_m1_dxa", **model_kur(df, "yag_yuzde")} ]
    dfb = df.dropna(subset=["BMXBMI"])
    satirlar.append({"term": "asitbastirici_m1_bmi", **model_kur(dfb, "BMXBMI")})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA34B-asit.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
