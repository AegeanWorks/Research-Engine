"""
VA-17g'yi çift sayım düzeltmesiyle yeniden hesaplar — ÖNCELİK 1.

Gerekçe: `_mukerrer_denetim_tam.py` LBXFER'in HEM "2017-2018" (n=6.589) HEM
"2017-Mar2020" (n=10.557) döngüsünde dolu olduğunu gösterdi; va17g_ferritin.py
`KANONIK_SERI` filtresi kullanmıyor (DUZELTME-2026-10-03 §B.2).

Bu betik neden ilk sırada: **H35 (demir yükü hipotezi) bu analizin Z4 kapısında
ELENDİ.** Bir hipotezin eleme gerekçesi hatalı örneklemdeyse, düzeltme önceliği
pozitif bir bulgunun düzeltilmesinden yüksektir — yanlış elenmiş bir hipotez
sessizce kaybolur, yanlış kabul edilmiş bir hipotez en azından test edilmeye
devam eder.

Model mantığı va17g_ferritin.py'den aynen alınmıştır; tek fark KANONIK_SERI.
Ayrıca orijinal betik sonuçları yalnızca print ediyordu (§6h'de saptanan desen) —
burada CSV'ye de yazılır.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"


def hazirla(kanonik: bool) -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    if kanonik:
        vt = vt[vt.KANONIK_SERI]
    endo = pd.read_parquet(GENIS / "endokrin.parquet")[["SEQN", "LBXFER"]]
    df = vt.merge(endo, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & (df.BMI < 100)]
    df = df[df.LBXFER.notna() & (df.LBXFER > 0)]
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    df["LOG_FER"] = np.log(df.LBXFER)
    df["YIL10"] = (df.ORTA_NOKTA - 1999.5) / 10.0
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    gecerli = df.CRP_MGL.notna() & (df.CRP_MGL > 0)
    df["LOG_CRP"] = np.nan
    df.loc[gecerli, "LOG_CRP"] = np.log(df.loc[gecerli, "CRP_MGL"])
    return df


def uydur(df: pd.DataFrame, y: str, xs: list[str]):
    sub = df[[y, "W_MEC", "KUME"] + xs].dropna()
    m = sm.WLS(sub[y].values, sm.add_constant(sub[xs]),
               weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]})
    return m, len(sub)


def main() -> None:
    print("=" * 96)
    print("VA-17g ÇİFT SAYIM DÜZELTMESİ — ferritin × BMI (H35'in eleme gerekçesi)")
    print("=" * 96)

    satir = []
    for etiket, kanonik in (("ESKİ (çift sayımlı)", False), ("YENİ (çift sayımsız)", True)):
        df = hazirla(kanonik)
        n_j = int((df.DONGU == "2017-2018").sum())
        n_p = int((df.DONGU == "2017-Mar2020").sum())
        print(f"\n{'=' * 96}\n--- {etiket} ---")
        print(f"Örneklem: {len(df):,}   2017-2018={n_j:,}  2017-Mar2020={n_p:,}   "
              f"ÇİFT SAYIM: {'VAR' if (n_j and n_p) else 'YOK'}")

        m1, n1 = uydur(df, "BMI", ["LOG_FER", "YAS", "KADIN", "YIL10"])
        m2, n2 = uydur(df, "BMI", ["LOG_FER", "LOG_CRP", "YAS", "KADIN", "YIL10"])
        m3, n3 = uydur(df, "LOG_FER", ["BMI", "YAS", "KADIN", "YIL10"])

        print(f"\n  M1 BİRİNCİL  BMI ~ log(Ferritin)                (n={n1:,})")
        print(f"     log(Fer): {m1.params['LOG_FER']:+.4f}  p={m1.pvalues['LOG_FER']:.4g}"
              f"  GA[{m1.conf_int()[0]['LOG_FER']:+.4f}, {m1.conf_int()[1]['LOG_FER']:+.4f}]")
        print(f"  M2 + CRP     BMI ~ log(Fer) + log(CRP)           (n={n2:,})")
        print(f"     log(Fer): {m2.params['LOG_FER']:+.4f}  p={m2.pvalues['LOG_FER']:.4g}"
              f"  GA[{m2.conf_int()[0]['LOG_FER']:+.4f}, {m2.conf_int()[1]['LOG_FER']:+.4f}]")
        print(f"     log(CRP): {m2.params['LOG_CRP']:+.4f}  p={m2.pvalues['LOG_CRP']:.4g}")
        print(f"  M3 SEKÜLER   log(Ferritin) ~ YIL10 (sabit BMI)   (n={n3:,})")
        egim = m3.params["YIL10"]
        print(f"     YIL10: {egim:+.4f}  p={m3.pvalues['YIL10']:.4g}"
              f"  -> {(np.exp(egim) - 1) * 100:+.1f}% / 10 yıl")

        for ad, m, n, terim in (("M1_birincil", m1, n1, "LOG_FER"),
                                ("M2_CRP_ayarli", m2, n2, "LOG_FER"),
                                ("M3_sekuler", m3, n3, "YIL10")):
            satir.append({"ornek": etiket, "model": ad, "terim": terim,
                          "beta": m.params[terim], "p": m.pvalues[terim],
                          "ga_alt": m.conf_int()[0][terim],
                          "ga_ust": m.conf_int()[1][terim], "n": n,
                          "n_2017_2018": n_j, "n_2017_Mar2020": n_p})

    pd.DataFrame(satir).to_csv(nh.CIKTI / "va17g_mukerrersiz.csv",
                               index=False, encoding="utf-8")
    print(f"\n{'=' * 96}\nÇıktı: {nh.CIKTI / 'va17g_mukerrersiz.csv'}")
    print("YORUM KURALI (orijinal plandan, değiştirilmedi): M2'de log(Ferritin)")
    print("pozitif ve p<0.01 ise H35 Z4 kapısını GEÇER; değilse ELENİR.")


if __name__ == "__main__":
    main()
