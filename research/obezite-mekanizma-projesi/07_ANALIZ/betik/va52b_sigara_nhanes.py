"""
VA52B - SIGARA DURUMU VE BIRAKMA SURESI ILE DXA TOPLAM YAG YUZDESI,
NHANES 2015-16 + 2021-23, YAS 20-59
C-52b Component A (T795 tasarimindan) in-silico kosumu.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES DEMO + DXX (DXA) + SMQ (sigara) + DR1TOT (enerji) + ALQ
  (alkol), donguler H (2015-16) + J (2021-23); yas 20-59
  (DXA araligi + yetiskin sigara sorulari). NOT: ALQ_I yerel veride
  yok ve CDC dogrudan denemesi HTTP 404 (erisilemedi); bu yuzden
  alkol donguleri H/J ile eslesecek sekilde secildi.
  sorulari). Agirliklar: MEC (WTMEC2YR) havuzda /2.

DURUM (dosya etiketlerinden dogrulandi)
  hic:     SMQ020==2 (yasam boyu >=100 sigara yok)
  siradan: SMQ020==1 ve SMQ040 in {1,2} (her gun/bazi gunler)
  eski:    SMQ020==1 ve SMQ040==3 (simdi icmiyor)
  Birakma suresi: SMQ050Q (miktar) x SMQ050U (birim: 1=gun, 2=hafta,
  3=ay, 4=yil; birim kodlari dagilim saglamasiyla dogrulandi:
  gun<=71, hafta<=14, ay<=36, yil<=49). 66666/99999 gecersiz sayilir.
  Gruplar: <1 yil, 1-4,9 yil, 5-9,9 yil, >=10 yil, sure-bilinmiyor.

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100 (referans: hic).
  M1: yas/cinsiyet/irk/PIR/egitim/dongu (SES duzeltmeli).
  M2: M1 + DR1TKCAL (1. gun enerji) + ALQ130 (alkol; icmeyenlerde
  NaN->0) - T795 tasariminin tam duzeltme seti. HC1 robust SE.
  Yorum: birakma-suresi gradyani (kesitsel) - kohort degil.

SINIRLAMALAR (onceden yazildi)
  1. Kesitsel: T795 prospektif birakma-tarihli DXA kohortu + CHRNA5-MR
     + PAF ister. Genotip yerel veride yok -> MR kosulmadi; PAF bu
     kosumdan CIKMAZ. Sure-grubu farklari betimsel gradyan olarak
     raporlanir.
  2. Birakma suresi yalniz yillik/miktar-birim kodlarindan turev;
     recall hatasi + >=10 yil sinifi heterojendir.
  3. Enerji tek 24-saat recall (DR1TKCAL); olcum hatasi buyuk.
  4. SE: HC1 (T810 sonrasi tutarlic seçim).
=============================================================================
"""

from __future__ import annotations

from math import erf, sqrt

import numpy as np
import pandas as pd
import pyreadstat
import istatistik as sm

import nhanes as nh

DONGULER = ["H", "J"]
BIRIM_CARPAN = {1: 1 / 365, 2: 1 / 52, 3: 1 / 12, 4: 1.0}
GECERSIZ_MIKTAR = {66666.0, 99999.0}


def birakma_suresi_yil(miktar: float, birim: float) -> float:
    """SMQ050Q x SMQ050U -> yil cinsinden birakma süresi (NaN: bilinmiyor)."""
    if pd.isna(miktar) or pd.isna(birim):
        return float("nan")
    if float(miktar) in GECERSIZ_MIKTAR or int(birim) not in BIRIM_CARPAN:
        return float("nan")
    if miktar <= 0:
        return float("nan")
    return float(miktar) * BIRIM_CARPAN[int(birim)]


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
    smq = _oku(f"SMQ_{sonek}")
    dr = _oku(f"DR1TOT_{sonek}")[["SEQN", "DR1TKCAL"]]
    alq = _oku(f"ALQ_{sonek}")[["SEQN", "ALQ130"]]
    df = demo.merge(dxa, on="SEQN", how="inner")
    df = df.merge(smq, on="SEQN", how="left").merge(dr, on="SEQN", how="left").merge(alq, on="SEQN", how="left")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df["sure_yil"] = [birakma_suresi_yil(q, u) for q, u in zip(df["SMQ050Q"], df["SMQ050U"])]
    df["alkol"] = df["ALQ130"].fillna(0)
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", "RIDAGEYR", "RIDSEX", "RIDRETH3", "INDFMPIR", "DMDEDUC2", "SMQ020", "WTMEC2YR"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100) & df["RIDAGEYR"].between(20, 59)]
    df["agirlik"] = df["WTMEC2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def grup_etiketi(row) -> str:
    if row["SMQ020"] == 2:
        return "hic"
    if row["SMQ040"] in (1, 2):
        return "suanki"
    if row["SMQ040"] != 3:
        return "diger"
    yil = row["sure_yil"]
    if pd.isna(yil):
        return "eski_sureYok"
    if yil < 1:
        return "eski_ve1y"
    if yil < 5:
        return "eski_1_4y"
    if yil < 10:
        return "eski_5_9y"
    return "eski_10plusy"


GRUPLAR = ["suanki", "eski_ve1y", "eski_1_4y", "eski_5_9y", "eski_10plusy", "eski_sureYok", "diger"]


def model_kur(df: pd.DataFrame, sonlanim: str, ek: list[str], etiket: str, gruplar: list[str]) -> list[dict]:
    kukla = pd.get_dummies(df["grup"], dtype=float)
    for g in gruplar:
        if g not in kukla.columns:
            kukla[g] = 0.0
    kukla = kukla[gruplar].reset_index(drop=True)
    kov = pd.get_dummies(
        df[["RIDAGEYR", "INDFMPIR", "DMDEDUC2", "RIDRETH3", "dongu", *ek]],
        columns=["RIDRETH3", "dongu"], drop_first=True, dtype=float,
    ).reset_index(drop=True)
    X = sm.add_constant(pd.concat([kukla, kov], axis=1).astype(float))
    sonuc = sm.WLS(df[sonlanim].astype(float).values, X.values, weights=df["agirlik"].values).fit(cov_type="HC1")
    adlar = list(X.columns)
    kovmat = np.asarray(sonuc.cov_params())
    satirlar = []
    for ix, g in enumerate(gruplar, start=1):
        est = float(sonuc.params[ix])
        se = float(kovmat[ix, ix] ** 0.5)
        satirlar.append({"term": f"{g}_{etiket}", "estimate": est, "se": se, "p": p_degeri(est, se), "n": int(len(df)), "n_grup": int((df["grup"] == g).sum())})
    return satirlar


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    df["grup"] = df.apply(grup_etiketi, axis=1)
    print(df["grup"].value_counts().to_string())
    satirlar = []
    aktif = [g for g in GRUPLAR if (df["grup"] == g).sum() >= 10]
    satirlar.extend(model_kur(df, "yag_yuzde", [], "m1_dxa", aktif))
    df2 = df.dropna(subset=["DR1TKCAL"]).copy()
    aktif2 = [g for g in aktif if (df2["grup"] == g).sum() >= 10]
    satirlar.extend(model_kur(df2, "yag_yuzde", ["DR1TKCAL", "alkol"], "m2_dxa", aktif2))
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA52B-sigara-birakma.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
