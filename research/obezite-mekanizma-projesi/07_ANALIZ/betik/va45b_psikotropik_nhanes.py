"""
VA45B - PSIKOTROPIK-ENDIKASYONLU ILAC KULLANIMI VE DXA YAG YUZDESI / BMI,
NHANES 2017-18 + 2021-23
C-45b Component A (T788 tasarimindan) in-silico kosumu.

============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
============================================================================
MARUZIYET (vekil tanim - ONEMLI)
  RXQ_RX cok-urunlu kayitlarda RXDDRGID opak Multum kimlikleridir
  (or. 'd03827'; yerel sozluk/yasak dosya eslemesi yok) -> ilac SINIFI
  dogrudan siniflandirilamaz. Maruziyet bu yuzden ENDIKASYON vekiliyle
  tanimlandi: gecen ay kullanilan (RXDUSE==1) ilaclardan herhangi
  birinin bildirilen nedeni (RXDRSD1-3 metni) su anahtarlari iceriyorsa:
  depress / anxiet / bipolar / schizophren / panic / obsessive.
  Bu, "psikotropik endikasyonla ilac kullanan" kisiyi yakalar; ilacin
  gercekten psikotropik oldugu (orn. tricyclic'in agri icin) belirsizdir.

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Model 1: yag% ~ psikotropik + yas/cinsiyet/irk/INDFMPIR/dongu.
  Model 2: Model 1 + PHQ-9 skoru (DPQ010-090 toplami; endikasyon
  karistirmasina karsi ana duzeltme; tam-olcum alt-orneklemi).
  Ikincil: ayni modeller BMI (BMXBMI) ile. HC1 robust SE; agirliklar
  WTMEC2YR havuzda /2 (ilac dosyasi agirliksizdir).

SINIRLAMALAR (onceden yazildi)
  1. PREVALENT-kullanim: T788 tasarimi yeni-kullanici kohortu ister;
     bu kosum "kullanan vs kullanmayan" kesitseldir (dayaniklilik
     sapmasi / eriyen-hassaslar; politika-PAF siniri buradan CIKMAZ).
  2. Endikasyon vekili: maruziyet tanimi ilac sinifina gore hassas
     degil; yanlis siniflandirma yon belirsiz supheli.
  3. PHQ-9 yalniz 12+ yas (DPQ); Model 2 bu yas grubuna iner.
  4. Kesitsel: depresyon <-> adiposite iki-yonlu nedensellik ayrismaz.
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
ANAHTARLAR = ["depress", "anxiet", "bipolar", "schizophren", "panic", "obsessive"]
PHQ_MADDELER = [f"DPQ{i * 10:03d}" for i in range(1, 10)]


def phq9_skoru(df: pd.DataFrame) -> pd.Series:
    """PHQ-9 toplamı (9 madde, her biri 0-3; biri bile geçersizse NaN)."""
    maddeler = df[PHQ_MADDELER].apply(pd.to_numeric, errors="coerce")
    maddeler = maddeler.where((maddeler >= 0) & (maddeler <= 3))
    return maddeler.sum(axis=1, min_count=len(PHQ_MADDELER))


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


def psikotropik_bayrak(sonek: str) -> pd.Series:
    """SEQN bazinda psikotropik-endikasyon bayragi (1/0)."""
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
    bayrak.name = "psikotropik"
    return bayrak


def dongu_yukle(sonek: str) -> pd.DataFrame:
    demo = _oku(f"DEMO_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    bmx = _oku(f"BMX_{sonek}")
    dpq = _oku(f"DPQ_{sonek}")
    df = demo.merge(dxa, on="SEQN", how="inner").merge(bmx, on="SEQN", how="left").merge(dpq, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    bayrak = psikotropik_bayrak(sonek)
    df = df.set_index("SEQN")
    df["psikotropik"] = bayrak.reindex(df.index).fillna(0).astype(int)
    df["phq9"] = phq9_skoru(df.reset_index()).values
    df = df.reset_index()
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "WTMEC2YR"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100)]
    df["agirlik"] = df["WTMEC2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def model_kur(df: pd.DataFrame, sonlanim: str, ek_kovariyat: list[str]) -> dict:
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu", *ek_kovariyat]],
        columns=["RIDSEX", "RIDRETH3", "dongu"],
        drop_first=True,
        dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([df[["psikotropik"]].reset_index(drop=True), kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    est = float(sonuc.params[1])
    se = float(np.asarray(sonuc.cov_params())[1, 1] ** 0.5)
    return {"estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df)), "n_maruz": int(df["psikotropik"].sum())}


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    df["BMI"] = df["BMXBMI"]
    satirlar = []
    m1 = model_kur(df, "yag_yuzde", [])
    satirlar.append({"term": "psikotropik_m1_dxa", **m1})
    df2 = df.dropna(subset=["phq9"])
    m2 = model_kur(df2, "yag_yuzde", ["phq9"])
    satirlar.append({"term": "psikotropik_m2_dxa", **m2})
    dfb = df.dropna(subset=["BMI"])
    m1b = model_kur(dfb, "BMI", [])
    satirlar.append({"term": "psikotropik_m1_bmi", **m1b})
    dfb2 = dfb.dropna(subset=["phq9"])
    m2b = model_kur(dfb2, "BMI", ["phq9"])
    satirlar.append({"term": "psikotropik_m2_bmi", **m2b})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA45B-psikotropik.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
