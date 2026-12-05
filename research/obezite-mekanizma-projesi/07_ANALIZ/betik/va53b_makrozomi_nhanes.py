"""
VA53B - MAKROZOMI (9 LB+ DOGUM) GECMISI PREVALANS SERISI, NHANES 2015-2023
C-53b Component A (T796 tasarimindan: makrozomi serisi bileseni) in-silico kosumu.

=============================================================================
ONCEDEN YAZILMIS PLAN (GUIDELINE S8)
=============================================================================
VERI
  NHANES RHQ H/I/J donguleri + DEMO. Evren: 20+ yas, RHQ131==1 kadinlar
  (bir kez hamile kalmis; kodlama dosya ici dogrulandi: RHQ131=1 <=>
  RHQ160>0, uyum %100/%0). Agirlik: WTMEC2YR (dongu ici); havuz
  standart dagilimi icin /3.

SONLANIM (tek)
  Makrozomi gecmisi: RHD173 ('Age when delivered baby 9 lbs or more?')
  gecerli yas degeri (10-60) ile mevcutsa 1. 999=kabul-reddi sayilir.
  Bilesen yalniz 'hic 9 lb+ dogum' bilgisini tasir (sayi yok).

ANALIZ
  Dongu basina agirlikli prevalans (ham) + dogrudan yas-standartli
  prevalans (bantlar: 20-29/30-39/40-49/50-59/60+; standart: uc
  dongunun agirlikli yas dagilimi). SE: etkin-n orani tabanli (tasarim
  SE degildir; sinirlama kayitli). Trend: standartli J - H farki.

SINIRLAMALAR (onceden yazildi)
  1. Oz-bildirim hatasi: 9 lb esigi geri-cagrima duyarli; dogum tartisi
     sayisal degil esik-temelli. Prevalans dusuk/ yuksek tahmin
     yon suzdegidir (tahmin edilemez).
  2. T796 tasarimi fetal/maternal ayrisik MR +
     gebelik-araliklari (IPI) prospektif kohort ister; bu kosumda MR
     ve IPI YOK - yalniz sergi bileseni kosuldu.
  3. Gunumuz BMI ile gebelik BMI ayrilamaz (nedensellik yok).
=============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pyreadstat

import nhanes as nh

DONGULER = ["H", "I", "J"]
BANTLAR = ["y20_29", "y30_39", "y40_49", "y50_59", "y60plus"]


def yas_grubu(yas: float) -> str:
    """10'ar yillik yas bandi etiketi."""
    if yas < 30:
        return "y20_29"
    if yas < 40:
        return "y30_39"
    if yas < 50:
        return "y40_49"
    if yas < 60:
        return "y50_59"
    return "y60plus"


def _oku(dosya: str) -> pd.DataFrame:
    hedef = nh.HAM / f"{dosya}.xpt"
    try:
        df, _ = pyreadstat.read_xport(str(hedef), encoding="latin1")
    except Exception:
        df, _ = pyreadstat.read_xport(str(hedef))
    return df


def dongu_yukle(sonek: str) -> pd.DataFrame:
    demo = _oku(f"DEMO_{sonek}")
    rhq = _oku(f"RHQ_{sonek}")
    df = demo.merge(rhq, on="SEQN", how="inner")
    if "RIDSEX" not in df.columns and "RIAGENDR" in df.columns:
        df = df.rename(columns={"RIAGENDR": "RIDSEX"})
    df = df[(df["RIDSEX"] == 2) & (df["RIDAGEYR"] >= 20) & (df["RHQ131"] == 1)]
    df = df.dropna(subset=["WTMEC2YR"]).copy()
    df["makrozomi"] = df["RHD173"].between(10, 60).fillna(False).astype(int)
    df["bant"] = df["RIDAGEYR"].apply(yas_grubu)
    df["dongu"] = sonek
    return df


def agirlikli_oran(df: pd.DataFrame) -> tuple[float, float]:
    """Agirlikli oran (%) ve etkin-n tabanli SE (% puan)."""
    w = df["WTMEC2YR"].astype(float)
    p = float((w * df["makrozomi"]).sum() / w.sum())
    n_eff = float(w.sum() ** 2 / (w ** 2).sum())
    se = float(np.sqrt(p * (1 - p) / n_eff))
    return p * 100, se * 100


def main() -> None:
    parcalar = {s: dongu_yukle(s) for s in DONGULER}
    havuz = pd.concat(parcalar.values(), ignore_index=True)
    havuz_w = havuz.assign(w3=havuz["WTMEC2YR"] / len(DONGULER))
    standart = havuz_w.groupby("bant")["w3"].sum()
    standart = (standart / standart.sum()).to_dict()
    satirlar = []
    for sonek in DONGULER:
        df = parcalar[sonek]
        p_ham, se_ham = agirlikli_oran(df)
        satirlar.append({"term": f"seri_ham_{sonek}", "estimate": p_ham, "se": se_ham, "n": int(len(df)), "n_grup": int(df["makrozomi"].sum())})
        p_std = 0.0
        var_std = 0.0
        for bant, w_std in standart.items():
            alt = df[df["bant"] == bant]
            if len(alt) == 0:
                continue
            p_b, _ = agirlikli_oran(alt)
            p_std += w_std * p_b
            var_std += (w_std ** 2) * (p_b / 100) * (1 - p_b / 100) / max(len(alt), 1)
        satirlar.append({"term": f"seri_std_{sonek}", "estimate": p_std, "se": float(np.sqrt(var_std) * 100), "n": int(len(df)), "n_grup": int(df["makrozomi"].sum())})
    tablo = {r["term"]: r for r in satirlar}
    fark = tablo["seri_std_J"]["estimate"] - tablo["seri_std_H"]["estimate"]
    fark_se = float(np.sqrt(tablo["seri_std_J"]["se"] ** 2 + tablo["seri_std_H"]["se"] ** 2))
    satirlar.append({"term": "trend_std_J_eksi_H", "estimate": fark, "se": fark_se, "n": int(len(havuz)), "n_grup": int(havuz["makrozomi"].sum())})
    cikti = pd.DataFrame(satirlar)
    hedef = nh.CIKTI / "VA53B-makrozomi.csv"
    cikti.to_csv(hedef, index=False)
    print(cikti.to_string(index=False))
    print(f"\nÇıktı: {hedef}")


if __name__ == "__main__":
    main()
