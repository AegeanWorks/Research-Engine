"""
VA36B - ANTI BIYOTIK-ENDIKASYONLU ILAC KULLANIMI VE DXA YAG YUZDESI / BMI,
NHANES 2017-18 + 2021-23
C-36b Component A (T779 tasarimindan) in-silico kosumu.

NOT (bu turun olasi yolu): T813'te onerilen C-46b NNS bileseni once
denendi ancak yerel olarak dogrulanabilir bicimde UYGULANAMADI:
yerel DR1IFF dosyalari CDC 404 HTML yer-tutucularidir (20905 bayt,
XPT degil), CDC dogrudan dosya desenlerinin tamami 404/soft-404
dondu (erisilemedi) ve DR1TOT'ta tatlandirici degiskeni yok.
Uydurma gida-kodu listesi kullanilmadi; bunun yerine metin-temelli
dogrulanabilir C-36b vekili kosuldu.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
MARUZIYET (vekil tanim - ONEMLI)
  RXDDRGID opak Multum kimlikleridir (yerel sozluk yok; bkz. T813) ->
  ilac SINIFI dogrulanamaz. Maruziyet ENDIKASYON vekiliyle tanimlandi:
  gecen ay kullanilan (RXDUSE==1) ilaclardan herhangi birinin nedeni
  (RXDRSD1-3) enfeksiyon anahtarlarindan birini iceriyorsa: pneumonia,
  urinary tract, sinusitis, bronchitis, cellulitis, streptococcal,
  pharyngitis, otitis, abscess, infection.

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Model: yag% ~ antibiyotikEndikasyon + yas/cinsiyet/irt/PIR/dongu.
  Ikincil: ayni model BMI (BMXBMI) ile. HC1 robust SE.
  Agirliklar: MEC (WTMEC2YR) havuzda /2.

SINIRLAMALAR (onceden yazildi)
  1. Vekil maruziyet: bu endikasyonlardaki her ilac antibiyotik
     degildir (orn. viral bronsit); sinif/pencere ayrimi YOK.
     T779 tasarimi endikasyon/sinif/pencere yeni-kullanici kohortu +
     mikrobiyom araciligini ister; bu kosumda mikrobiyom YOK.
  2. Gecen-ay prevalent pencere: akut hastalik donemi kilo olcumu
     (istah kaybi/sivi) kesitsel karistirma yaratabilir.
  3. Kesitsel: nedensellik kurulamaz.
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
    "pneumonia", "urinary tract", "sinusitis", "bronchitis", "cellulitis",
    "streptococcal", "pharyngitis", "otitis", "abscess", "infection",
]


def neden_eslesiyor(metin) -> bool:
    """Neden metni enfeksiyon anahtarlarindan birini iceriyor mu?"""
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


def antibiyotik_bayrak(sonek: str) -> pd.Series:
    """SEQN bazinda antibiyotik-endikasyon bayragi (1/0)."""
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
    bayrak.name = "antibiyotik"
    return bayrak


def dongu_yukle(sonek: str) -> pd.DataFrame:
    demo = _oku(f"DEMO_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    bmx = _oku(f"BMX_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    bayrak = antibiyotik_bayrak(sonek)
    df = df.set_index("SEQN")
    df["antibiyotik"] = bayrak.reindex(df.index).fillna(0).astype(int)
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
    X = sm.add_constant(pd.concat([df[["antibiyotik"]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df)), "n_maruz": int(df["antibiyotik"].sum())}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    satirlar = [{"term": "antibiyotik_m1_dxa", **model_kur(df, "yag_yuzde")} ]
    dfb = df.dropna(subset=["BMXBMI"])
    satirlar.append({"term": "antibiyotik_m1_bmi", **model_kur(dfb, "BMXBMI")})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA36B-antibiyotik.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
