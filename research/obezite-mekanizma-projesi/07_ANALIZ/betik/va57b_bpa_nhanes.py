"""
VA57B - URINER BPA/BPS/BPF (KREATININ DUZELTILMIS) VE DXA TOPLAM YAG YUZDESI,
NHANES 2017-18 + 2021-23, CINSIYETE GORE AYRI
C-57b Component A (T800 tasarimindan) in-silico kosumu.

============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
============================================================================
VERI
  NHANES EPHPP I/J donguleri (urin BPA/BPS/BPF, ug/L: URXBPH, URXBPS,
  URXBPF) + DXX I/J (DXA) + DEMO I/J.
  Uriner alt-orneklem agirliklari (WTSB2YR) havuzda /2.
  NOT (kosum sirasinda tanilandI): dosyadaki kreatinin-duzeltmeli LC
  degiskenleri (URDBPHLC vb.) kullanilamaz (medyan 0, maks 1; yuvarlanmis);
  I/J icin uriner kreatinin yerel dosyalarda yok, CDC dogrudan denemeleri
  (UCR_I/UCR_J/P_UCR_J) HTTP 404 -> erisilemedi. Bu yuzden maruziyet
  duzeltilmemis ug/L olarak alindi; seyreltme olcu hatasi (sonumleme)
  sinirlama 1'de kayitli.

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Birincil modeller CINSIYETE GORE AYRI (T800 tasarimi): her cinsiyette
  tek-bilesik log modelleri + ondalik skorlariyla qgcomp-benzeri ortak
  etki (joint psi). Kovaryatlar: yas/irk/INDFMPIR/dongu. HC1 robust SE.
  Yorum kurali: psi yonune gore; BPA'ya karsi BPS/BPF yon farki
  "yer degistirme" sorusuna kesisel yanit verir (nedensel degil).

SINIRLAMALAR (onceden yazildi)
  1. Kesitsel + TEK spot idrar: BPA/BPS/BPF kisa yari-omurlu; tek olcum
     maruziyeti buyuk olcu hatasiyla olcer (tasarim tekrarli olcum ister).
  2. Kreatinin duzeltmesi yok (yukarida NOT): idrar seyreltmesi buyuk
     olcu hatasidir; etki buyuklukleri sonumlenmeye meyilli, yonler olcu
     hatasinin yonune gore daha guvenilir.
  3. SE: T810'da tanilanan WLS+cluster anomalisi nedeniyle HC1; tam
     tasarim-tabanli Taylor SE bu sarmalayla yok.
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
ANALITLER = {"BPA": "URXBPH", "BPS": "URXBPS", "BPF": "URXBPF"}
KOVARIATLER = ["RIDAGEYR", "INDFMPIR"]


def ondalik_skoru(s: pd.Series) -> pd.Series:
    """Sürekli diziyi 0-9 ondalık skoruna çevirir (sıra yüzdesi tabanlı)."""
    skor = np.floor(s.rank(pct=True) * 10).astype(int)
    return skor.clip(upper=9)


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
    bisfenol = _oku(f"EPHPP_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    demo = _oku(f"DEMO_{sonek}")
    df = bisfenol.merge(dxa, on="SEQN", how="inner").merge(demo, on="SEQN", how="inner")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    for ad, sutun in ANALITLER.items():
        df[ad] = df[sutun]
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df.dropna(
        subset=["yag_yuzde", "DXDTOFAT", *ANALITLER.keys(), *KOVARIATLER, "RIDSEX", "RIDRETH3", "WTSB2YR"]
    )
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100)]
    for ad in ANALITLER:
        df = df[df[ad] > 0]
    df["agirlik"] = df["WTSB2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def kovariyat_matris(df: pd.DataFrame) -> pd.DataFrame:
    return pd.get_dummies(
        df[["RIDAGEYR", "INDFMPIR", "RIDRETH3", "dongu"]],
        columns=["RIDRETH3", "dongu"],
        drop_first=True,
        dtype=float,
    ).reset_index(drop=True)


def model_satirlari(df: pd.DataFrame, etiket: str) -> list[dict]:
    """Tek cinsiyet alt-ornekleminde joint psi + tek-bilesik modeller."""
    n = len(df)
    y = df["yag_yuzde"].astype(float).values
    w = df["agirlik"].values
    kov = kovariyat_matris(df)
    loglar = {ad: np.log(df[ad].astype(float)) for ad in ANALITLER}
    skorlar = pd.DataFrame({ad: ondalik_skoru(s) for ad, s in loglar.items()}).reset_index(drop=True)
    X = sm.add_constant(pd.concat([skorlar, kov], axis=1).astype(float))
    sonuc = sm.WLS(y, X.values, weights=w).fit(cov_type="HC1")
    adlar = list(X.columns)
    kats = sonuc.params
    kovmat = np.asarray(sonuc.cov_params())
    satirlar = []
    q_idx = [adlar.index(ad) for ad in ANALITLER]
    psi = float(kats[q_idx].sum())
    psi_se = float(np.sqrt(kovmat[np.ix_(q_idx, q_idx)].sum()))
    satirlar.append(
        {"term": f"joint_psi_{etiket}", "estimate": psi, "se": psi_se,
         "p": p_degeri(psi, psi_se), "n": n}
    )
    for ad, ix in zip(ANALITLER, q_idx):
        se = float(kovmat[ix, ix] ** 0.5)
        satirlar.append(
            {"term": f"{ad}_{etiket}", "estimate": float(kats[ix]), "se": se,
             "p": p_degeri(float(kats[ix]), se), "n": n}
        )
    for ad, s in loglar.items():
        Xt = sm.add_constant(
            pd.concat([s.rename(ad).reset_index(drop=True), kov], axis=1).astype(float)
        )
        st = sm.WLS(y, Xt.values, weights=w).fit(cov_type="HC1")
        c = float(st.params[1])
        se = float(np.asarray(st.cov_params())[1, 1] ** 0.5)
        satirlar.append(
            {"term": f"tek_{ad}_{etiket}", "estimate": c, "se": se,
             "p": p_degeri(c, se), "n": n}
        )
    return satirlar


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    satirlar = []
    for kod, etiket in [(2, "kadin"), (1, "erkek")]:
        alt = df[df["RIDSEX"] == kod]
        satirlar.extend(model_satirlari(alt, etiket))
        j = [s for s in satirlar if s["term"] == f"joint_psi_{etiket}"][0]
        print(f"{etiket}: n={j['n']} joint_psi={j['estimate']:.3f} (SE {j['se']:.3f}, p={j['p']:.3g})")
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA57B-bpa-karisim.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
