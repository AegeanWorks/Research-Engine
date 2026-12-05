"""
VA-16b'yi çift sayım düzeltmesiyle yeniden hesaplar.

Gerekçe: `_mukerrer_denetim_tam.py` DXXNKBMD'nin HEM "2017-2018" (n=2.286) HEM
"2017-Mar2020" (n=3.545) döngüsünde dolu olduğunu gösterdi; va16b `KANONIK_SERI`
filtresi kullanmıyor, dolayısıyla VA-23 ile aynı hatayı taşıyor
(bkz. DUZELTME-2026-10-03 §B).

Betiğin örneklem/model mantığı va16b_gravitostat_doygunluk.py'den aynen alınmıştır;
tek fark KANONIK_SERI filtresidir. Eski ve yeni sonuç yan yana basılır.
"""
from __future__ import annotations

import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"


def ornek(kanonik: bool) -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    if kanonik:
        vt = vt[vt.KANONIK_SERI]
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[["SEQN", "DXXNKBMD"]]
    df = vt.merge(vucut, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["BMI_KARE"] = df["BMI"] ** 2
    return df[["DXXNKBMD", "BMI", "BMI_KARE", "YAS", "KADIN",
               "W_MEC", "KUME", "DONGU"]].dropna()


def uydur(sub: pd.DataFrame, xs: list[str]):
    X = sm.add_constant(sub[xs])
    return sm.WLS(sub["DXXNKBMD"].values, X, weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]})


def main() -> None:
    print("=" * 92)
    print("VA-16b ÇİFT SAYIM DÜZELTMESİ — gravitostat doygunluğu (femur boynu KMY)")
    print("=" * 92)

    satir = []
    for etiket, kanonik in (("ESKİ (çift sayımlı)", False), ("YENİ (çift sayımsız)", True)):
        sub = ornek(kanonik)
        n_j = int((sub.DONGU == "2017-2018").sum())
        n_p = int((sub.DONGU == "2017-Mar2020").sum())
        m_lin, m_quad = uydur(sub, ["BMI", "YAS", "KADIN"]), uydur(
            sub, ["BMI", "BMI_KARE", "YAS", "KADIN"])
        b1, b2 = m_quad.params["BMI"], m_quad.params["BMI_KARE"]
        tepe = (-b1 / (2 * b2)) if b2 < 0 else float("nan")
        p995 = sub.BMI.quantile(0.995)
        pencere = int(((sub.BMI >= tepe - 3) & (sub.BMI <= tepe + 3)).sum()) \
            if b2 < 0 else 0

        print(f"\n--- {etiket} ---")
        print(f"n={len(sub):,}   2017-2018={n_j:,}  2017-Mar2020={n_p:,}   "
              f"ÇİFT SAYIM: {'VAR' if (n_j and n_p) else 'YOK'}")
        print(f"  Doğrusal BMI : {m_lin.params['BMI']:+.6f}  p={m_lin.pvalues['BMI']:.3g}")
        print(f"  Kuadratik BMI: {b1:+.6f}  p={m_quad.pvalues['BMI']:.3g}")
        print(f"  BMI²         : {b2:+.8f}  p={m_quad.pvalues['BMI_KARE']:.3g}")
        print(f"  Tepe (doygunluk) BMI = {tepe:.1f}   örneklemin %99.5'i = {p995:.1f}   "
              f"±3 birim penceresinde n={pencere} ({100 * pencere / len(sub):.2f}%)")
        print(f"  KMY ortalaması = {sub.DXXNKBMD.mean():.4f}")

        satir.append({"model": etiket, "n": len(sub), "n_2017_2018": n_j,
                      "n_2017_Mar2020": n_p,
                      "lin_BMI": m_lin.params["BMI"], "lin_p": m_lin.pvalues["BMI"],
                      "quad_BMI": b1, "quad_BMI_p": m_quad.pvalues["BMI"],
                      "quad_BMI2": b2, "quad_BMI2_p": m_quad.pvalues["BMI_KARE"],
                      "tepe_BMI": tepe, "bmi_p995": p995, "tepe_pencere_n": pencere,
                      "kmy_ort": sub.DXXNKBMD.mean()})

    pd.DataFrame(satir).to_csv(nh.CIKTI / "va16b_mukerrersiz.csv",
                               index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va16b_mukerrersiz.csv'}")


if __name__ == "__main__":
    main()
