"""
VA44B - PFAS KARISIMI (QGCOMP) VE DXA TOPLAM YAG YUZDESI, NHANES 2017-18 + 2021-23
C-44b Component A (T787 tasarimindan) in-silico kosumu.

============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
============================================================================
VERI
  NHANES PFAS I/J donguleri (serum ng/mL) + DXX I/J (DXA) + DEMO I/J.
  PFAS alt-orneklem agirliklari (WTSB2YR) havuzda /2.

MARUZIYET (6 analit, log ng/mL)
  PFDA LBXPFDE; PFHxS LBXPFHS; PFNA LBXPFNA; PFUnA LBXPFUA;
  PFOA = n-PFOA (LBXNFOA) + b-PFOA (LBXBFOA);
  PFOS = n-PFOS (LBXNFOS) + Sm-PFOS (LBXMFOS).

BIRINCIL SONLANIM (tek)
  DXA toplam yag yuzdesi = DXDTOFAT/DXDTOTOT*100.
  Birincil model: ondalik (decile) skorlariyla qgcomp-benzeri ortak etki
  (joint psi = katsayilar toplami) + yas/cinsiyet/irt/INDFMPIR/dongu.
  Yorum kurali: joint psi > 0 ve p<0.05 -> karisim yuksek kantilde daha
  yuksek yag yuzdesiyle iliskili; psi ~ 0 -> ortak etki yok.
  Bilesik katsayilari ikincil (yon degiskenligi kayda gecer).

SINIRLAMALAR (onceden yazildi)
  1. Kesitsel: serum tek olcum (PFAS yari-omru uzun; stok vekili olarak
     kabul edilebilir ama prospektif degildir).
  2. PFAS alt-orneklemi + DXA yas araligi (8-59) genellenebilirligi sinirlar.
  3. qgcomp dogrusal-on varsayar; yon-karisik bileşenler joint psi'da sönümlenir.
  4. SE: WLS+cluster(PSU) bu veride inanilmaz kucuk SE uretti (tekil PFDA
     t=-40; naive SE 0.22'ye karsi cluster 0.03) -> HC1 robust SE kullanildi;
     tam tasarim-tabanli (strata+PSU+weight) Taylor SE bu sarmalayla yok.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pyreadstat
import istatistik as sm

import nhanes as nh

DONGULER = ["I", "J"]
ANALITLER = {
    "PFDA": ["LBXPFDE"],
    "PFHxS": ["LBXPFHS"],
    "PFNA": ["LBXPFNA"],
    "PFUnA": ["LBXPFUA"],
    "PFOA": ["LBXNFOA", "LBXBFOA"],
    "PFOS": ["LBXNFOS", "LBXMFOS"],
}
KOVARIATLER = ["RIDAGEYR", "RIDSEX", "INDFMPIR"]


def ondalik_skoru(s: pd.Series) -> pd.Series:
    """Sürekli diziyi 0-9 ondalık skoruna çevirir (sıra yüzdesi tabanlı)."""
    skor = np.floor(s.rank(pct=True) * 10).astype(int)
    return skor.clip(upper=9)


def _oku(dosya: str) -> pd.DataFrame:
    hedef = nh.HAM / f"{dosya}.xpt"
    try:
        df, _ = pyreadstat.read_xport(str(hedef), encoding="latin1")
    except Exception:
        df, _ = pyreadstat.read_xport(str(hedef))
    return df


def dongu_yukle(sonek: str) -> pd.DataFrame:
    pfas = _oku(f"PFAS_{sonek}")
    dxa = _oku(f"DXX_{sonek}")
    demo = _oku(f"DEMO_{sonek}")
    df = pfas.merge(dxa, on="SEQN", how="inner").merge(demo, on="SEQN", how="inner")
    for ad, sutunlar in ANALITLER.items():
        df[ad] = df[sutunlar].sum(axis=1, min_count=1)
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df["yag_yuzde"] = df["DXDTOFAT"] / df["DXDTOTOT"] * 100
    df = df.dropna(subset=["yag_yuzde", "DXDTOFAT", *ANALITLER.keys(), *KOVARIATLER, "WTSB2YR"])
    df = df[(df["yag_yuzde"] > 0) & (df["yag_yuzde"] < 100)]
    df["agirlik"] = df["WTSB2YR"] / len(DONGULER)
    df["dongu"] = sonek
    return df


def main() -> None:
    df = pd.concat([dongu_yukle(s) for s in DONGULER], ignore_index=True)
    n = len(df)
    kov = pd.get_dummies(
        df[["RIDAGEYR", "RIDSEX", "INDFMPIR", "RIDRETH3", "dongu"]],
        columns=["RIDSEX", "RIDRETH3", "dongu"],
        drop_first=True,
        dtype=float,
    )
    loglar = {ad: np.log(df[ad].astype(float)) for ad in ANALITLER}
    skorlar = pd.DataFrame({ad: ondalik_skoru(s) for ad, s in loglar.items()})
    X = pd.concat([skorlar, kov.reset_index(drop=True)], axis=1)
    X = sm.add_constant(X.astype(float))
    sonuc = sm.WLS(df["yag_yuzde"].astype(float).values, X.values, weights=df["agirlik"].values).fit(
        cov_type="HC1"
    )
    adlar = list(X.columns)
    kats = sonuc.params
    kovmat = sonuc.cov_params()
    satirlar = []
    q_idx = [adlar.index(ad) for ad in ANALITLER]
    psi = float(kats[q_idx].sum())
    psi_se = float(np.sqrt(np.asarray(kovmat[np.ix_(q_idx, q_idx)]).sum()))
    from math import erf, sqrt

    def p_degeri(est: float, se: float) -> float:
        z = abs(est / se) if se > 0 else 0.0
        return float(2 * (1 - 0.5 * (1 + erf(z / sqrt(2)))))

    satirlar.append({"term": "joint_psi", "estimate": psi, "se": psi_se, "p": p_degeri(psi, psi_se), "n": n})
    for ad, ix in zip(ANALITLER, q_idx):
        satirlar.append(
            {"term": ad, "estimate": float(kats[ix]), "se": float(kovmat[ix, ix] ** 0.5),
             "p": p_degeri(float(kats[ix]), float(kovmat[ix, ix] ** 0.5)), "n": n}
        )
    for ad, s in loglar.items():
        Xt = sm.add_constant(pd.concat([s.rename(ad).reset_index(drop=True), kov.reset_index(drop=True)], axis=1).astype(float))
        st = sm.WLS(df["yag_yuzde"].astype(float).values, Xt.values, weights=df["agirlik"].values).fit(
            cov_type="HC1"
        )
        c = float(st.params[1])
        se = float(st.cov_params()[1, 1] ** 0.5)
        satirlar.append({"term": f"tek:{ad}", "estimate": c, "se": se, "p": p_degeri(c, se), "n": n})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA44B-pfas-karisim.csv"
    cikti.to_csv(hedef, index=False)
    print(f"n={n} joint_psi={psi:.3f} (SE {psi_se:.3f}, p={satirlar[0]['p']:.3g})")
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
