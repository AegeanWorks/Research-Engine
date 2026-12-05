"""
VA-24 ve VA-02c'yi çift sayım düzeltmesiyle yeniden hesaplar (düzeltme sırası, öncelik 2).

Gerekçe: `_mukerrer_denetim_tam.py` **LUXCAPM**'in HEM "2017-2018" (n=5.948) HEM
"2017-Mar2020" (n=9.698) döngüsünde dolu olduğunu gösterdi. İkisi de `KANONIK_SERI`
filtresi kullanmıyor (DUZELTME-2026-10-03 §B.2).

⚠ Bu, denetimde **beklentimin tersine çıktığı** iki değişkenden biriydi: elastografi
(CAP) 2017-Mar2020'de başladığı için LUXCAPM'in yalnızca P_'de olduğunu varsaymıştım.
Sayıya bakmak varsayımı çürüttü.

Niçin bu sıra: **H02/H03'ün steatoz kolu bu sonuçlarla ZAYIFLATILDI** ("şeker veya
karbonhidrat yüzdesi bağımsız yordayıcı değil"). Bir zayıflatma gerekçesi hatalı
örneklemdeyse, VA-17g'deki eleme mantığıyla aynı nedenden düzeltilmeli.

İki betiğin örneklem/model mantığı kendi kaynaklarından aynen alınmıştır; tek fark
KANONIK_SERI. Her iki betik de sonuçlarını yalnızca print ediyordu (§6h deseni) —
burada CSV'ye de yazılır.
"""
from __future__ import annotations

import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
DIYET = ["DR1TKCAL", "DR1TPROT", "DR1TCARB", "DR1TTFAT", "DR1TSUGR"]


def hazirla(kanonik: bool, dxa: bool) -> pd.DataFrame:
    """dxa=False -> VA-24 kurgusu (CAP + diyet); dxa=True -> VA-02c (CAP + DXA + diyet)."""
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    if kanonik:
        vt = vt[vt.KANONIK_SERI]
    kol = ["SEQN", "LUXCAPM"] + (["DXXANFM", "DXXVFATM"] if dxa else [])
    vucut = pd.read_parquet(GENIS / "vucut.parquet")[kol]
    diyet = pd.read_parquet(GENIS / "diyet.parquet")[["SEQN"] + DIYET]
    df = vt.merge(vucut, on="SEQN", how="inner").merge(diyet, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & (df.BMI > 0)]
    df = df[df.LUXCAPM.notna() & (df.LUXCAPM > 0)]
    if dxa:
        # VA-02c'nin GERÇEK kısıtı: DXXANFM.notna() — bu sütun TEK KOPYADA (P_'de 0)
        df = df[df.DXXANFM.notna()]
    df = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    df = df[(df.DR1TKCAL >= 500) & (df.DR1TKCAL <= 8000)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["PCT_PROT"] = df.DR1TPROT * 4 / df.DR1TKCAL * 100
    df["PCT_CARB"] = df.DR1TCARB * 4 / df.DR1TKCAL * 100
    df["PCT_FAT"] = df.DR1TTFAT * 9 / df.DR1TKCAL * 100
    df["PCT_SUGR"] = df.DR1TSUGR * 4 / df.DR1TKCAL * 100
    return df


def uydur(df: pd.DataFrame, y: str, xs: list[str]):
    sub = df[[y, "W_MEC", "KUME"] + xs].dropna()
    m = sm.WLS(sub[y].values, sm.add_constant(sub[xs]),
               weights=sub["W_MEC"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]})
    return m, len(sub)


MODELLER = [
    ("M1 gram makrobesin", ["BMI", "DR1TKCAL", "DR1TCARB", "DR1TPROT", "DR1TTFAT", "YAS", "KADIN"],
     ["BMI", "DR1TCARB", "DR1TPROT"]),
    ("M2 % makrobesin (izokalorik)", ["BMI", "DR1TKCAL", "PCT_CARB", "PCT_PROT", "YAS", "KADIN"],
     ["BMI", "PCT_CARB", "PCT_PROT"]),
    ("M3 şeker özel", ["BMI", "DR1TKCAL", "PCT_SUGR", "YAS", "KADIN"],
     ["BMI", "PCT_SUGR"]),
]


def main() -> None:
    satir = []
    for baslik, dxa in (("VA-24 (CAP × diyet)", False), ("VA-02c (CAP + DXA × diyet)", True)):
        print("\n" + "=" * 98)
        print(f"{baslik} — ÇİFT SAYIM DÜZELTMESİ")
        print("=" * 98)
        for etiket, kanonik in (("ESKİ (çift sayımlı)", False), ("YENİ (çift sayımsız)", True)):
            df = hazirla(kanonik, dxa)
            n_j = int((df.DONGU == "2017-2018").sum())
            n_p = int((df.DONGU == "2017-Mar2020").sum())
            print(f"\n--- {etiket} ---  örneklem={len(df):,}  "
                  f"2017-2018={n_j:,}  2017-Mar2020={n_p:,}  "
                  f"ÇİFT SAYIM: {'VAR' if (n_j and n_p) else 'YOK'}")
            for ad, xs, bildir in MODELLER:
                m, n = uydur(df, "LUXCAPM", xs)
                parcalar = "  ".join(
                    f"{t}: {m.params[t]:+.4f} (p={m.pvalues[t]:.3g})" for t in bildir)
                print(f"   {ad:30s} n={n:5,}   {parcalar}")
                for t in bildir:
                    satir.append({"analiz": baslik, "ornek": etiket, "model": ad,
                                  "terim": t, "beta": m.params[t], "p": m.pvalues[t],
                                  "ga_alt": m.conf_int()[0][t], "ga_ust": m.conf_int()[1][t],
                                  "n": n, "n_2017_2018": n_j, "n_2017_Mar2020": n_p})

    pd.DataFrame(satir).to_csv(nh.CIKTI / "va24_va02c_mukerrersiz.csv",
                               index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va24_va02c_mukerrersiz.csv'}")
    print("\nYORUM KURALI (orijinal planlardan): şeker/karbonhidrat yüzdesi BMI yanında")
    print("bağımsız ve anlamlı bir CAP yordayıcısı mı? Değilse H02/H03'ün steatoz kolu zayıf.")


if __name__ == "__main__":
    main()
