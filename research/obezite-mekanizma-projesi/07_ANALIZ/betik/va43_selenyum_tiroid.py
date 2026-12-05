"""
VA-43 · SELENYUM × TİROİD ORANI × ADİPOZİTE (iddia 199'un İNSAN KOLU)
=====================================================================
ÖNCEDEN KAYDEDİLMİŞ PLAN (K13) — öngörü [ne-duzeltilebilir-haritasi.md §3]'te
2026-10-07'de, VERİ GÖRÜLMEDEN yazıldı. Bu betik o öngörüyü çalıştırır.

GEREKÇE (iddia 199)
  Deiodinazların üçü de selenosistein enzimi; selenyum ORTAK KOFAKTÖR, seçici kol değil.
  İnsan kanıtı tek bir çalışmadan geliyor: KiSel-10 (n=414, selenyum mayası 200 µg/gün
  + CoQ10, 48 ay) → fT3 ↑, fT4 ↓, TSH artışı köreltilmiş, AMA rT3 da ↑ (= D3 de arttı).
  ⚠ O çalışma SELENYUM-DÜŞÜK İsveç yaşlı popülasyonunda ve CoQ10 İLE BİRLİKTE yapıldı —
  kollar ayrışmıyor, ve etki eksiklik-özgül olabilir.

SORU
  Selenyum-YETERLİ bir popülasyonda (ABD), serum selenyumu FT3/FT4 oranını hiç oynatıyor mu?

ÖN-KAYITLI ÖNGÖRÜ: **NULL.**
  Gerekçe: (a) KiSel-10'un etkisi eksiklik-özgül olmalı; (b) ABD popülasyonu selenyum-yeterli;
  (c) projenin kendi emsali — VA-07'de α-klotho ilişkisi eGFR kontrolünde KAYBOLDU; bu tür
  "besin → belirteç" ilişkileri karıştırıcı kontrolünde çökmeye yatkın.

YORUM KURALI (önceden yazıldı)
  - FT3/FT4 ~ Se anlamsız (p ≥ 0.05) → öngörü doğrulanır; iddia 199'un insan kolu
    "selenyum-yeterli popülasyonda ölçülebilir etki YOK" olarak daraltılır.
  - FT3/FT4 ~ Se POZİTİF ve anlamlı → KiSel-10 yönü yeterli popülasyonda da geçerli;
    ama D3 kolu GÖRÜLEMEZ (rT3 NHANES'te YOK — doğrulandı 2026-10-07).
  - Herhangi bir yönde anlamlı çıkarsa eGFR/kreatinin kontrolü ZORUNLU (VA-07 dersi).

VERİ VE YÖNTEM
  Döngü: 2011-2012 (G) — THYROD_G ile CUSEZN_G'nin TEK kesişim döngüsü.
  ★ DOĞRULANDI (2026-10-07): THYROD_G (n=2177) CUSEZN_G'nin (n=2594) TAM ALT KÜMESİ ve
    WTSA2YR İKİSİNDE AYNI (max|fark|=0.000000) → aynı alt-örneklem, TEK geçerli ağırlık.
  Ağırlık: **WTSA2YR** (alt-örneklem ağırlığı) — W_MEC DEĞİL (assay alt-örneklemi).
  SE: TABAKA/PSU kümeli robust (DUZELTME-2026-10-03 kural 0).
  KANONIK_SERI: tek döngü (2011-2012), 2017-2018/P_ çift sayım riski YOK → filtre
    UYGULANMAZ (VA-02c dersi: koşulsuz uygulamak n=0 verir).
  Filtre: 20-74 yaş, GEBE != 1, tiroid ilacı/öyküsü için duyarlılık analizi (M5).

Çıktı: cikti/va43_selenyum_tiroid.csv
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

HAM = nh.KOK / "veri" / "ham"
BIRLESIK = nh.KOK / "veri" / "birlesik"


def hazirla() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    vt = vt[vt.DONGU.astype(str) == "2011-2012"].copy()

    se = pd.read_sas(HAM / "CUSEZN_G.xpt")[["SEQN", "WTSA2YR", "LBXSSE", "LBXSZN", "LBXSCU"]]
    th = pd.read_sas(HAM / "THYROD_G.xpt")[
        ["SEQN", "LBXT3F", "LBXT4F", "LBXTSH1", "LBXTT3", "LBXTT4", "LBXTPO", "LBXATG"]
    ]
    bse = pd.read_sas(HAM / "PBCD_G.xpt")[["SEQN", "LBXBSE"]]

    df = vt.merge(se, on="SEQN", how="inner").merge(th, on="SEQN", how="inner")
    df = df.merge(bse, on="SEQN", how="left")

    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)

    # sonlanımlar
    df["FT3"] = df.LBXT3F
    df["FT4"] = df.LBXT4F
    df["ORAN"] = df.LBXT3F / df.LBXT4F          # periferik deiodinaz aktivite vekili
    df["LOG_TSH"] = np.log(df.LBXTSH1.where(df.LBXTSH1 > 0))
    df["TT3_TT4"] = df.LBXTT3 / df.LBXTT4

    # maruziyet: z-skorlanmış serum selenyum (yorumu std etki yapar)
    df["SE_Z"] = (df.LBXSSE - df.LBXSSE.mean()) / df.LBXSSE.std()
    df["BSE_Z"] = (df.LBXBSE - df.LBXBSE.mean()) / df.LBXBSE.std()

    # otoimmün tiroid belirteci pozitifliği (duyarlılık analizi için)
    df["OTOIMMUN"] = ((df.LBXTPO > 9) | (df.LBXATG > 4)).astype(float)
    return df


def uydur(df: pd.DataFrame, y: str, xs: list[str], agirlik: str = "WTSA2YR"):
    sub = df[[y, agirlik, "KUME"] + xs].dropna()
    sub = sub[sub[agirlik] > 0]
    if len(sub) < 150:
        return None, len(sub)
    m = sm.WLS(sub[y].values, sm.add_constant(sub[xs]),
               weights=sub[agirlik].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]})
    return m, len(sub)


def bildir(etiket: str, y: str, x: str, m, n: int, satir: list) -> None:
    if m is None:
        print(f"  {etiket:52s} n={n:6,}  — yetersiz örneklem")
        return
    b, p = m.params[x], m.pvalues[x]
    lo, hi = m.conf_int()[0][x], m.conf_int()[1][x]
    yil = "  *" if p < 0.05 else ""
    print(f"  {etiket:52s} n={n:6,}  β={b:+.5f} [{lo:+.5f},{hi:+.5f}] p={p:.4g}{yil}")
    satir.append({"model": etiket, "sonlanim": y, "maruziyet": x, "beta": b,
                  "p": p, "ga_alt": lo, "ga_ust": hi, "n": n})


def main() -> None:
    df = hazirla()
    satir: list = []
    print("=" * 112)
    print("VA-43 · SELENYUM × TİROİD ORANI (iddia 199'un insan kolu) — 2011-2012, WTSA2YR ağırlıklı")
    print("ÖN-KAYITLI ÖNGÖRÜ: NULL")
    print("=" * 112)

    g = df[df.LBXSSE.notna() & (df.WTSA2YR > 0)]
    print(f"\nTanımlayıcı (ağırlıklı, n={len(g):,}):")
    for k, ad in (("LBXSSE", "serum Se (µg/L)"), ("FT3", "FT3 (pg/mL)"),
                  ("FT4", "FT4 (ng/dL)"), ("ORAN", "FT3/FT4"), ("BMI", "BMI")):
        gg = g[g[k].notna()]
        ort = np.average(gg[k], weights=gg.WTSA2YR)
        print(f"    {ad:22s} ağırlıklı ort={ort:8.3f}   n={len(gg):,}")
    # selenyum yeterlilik kontrolü: eksiklik eşiği ~ <70-80 µg/L
    dusuk = (g.LBXSSE < 80).sum()
    print(f"\n    ★ Selenyum YETERLİLİK kontrolü: serum Se < 80 µg/L olan n={dusuk} "
          f"({100*dusuk/len(g.LBXSSE.dropna()):.2f}%) → popülasyon selenyum-YETERLİ mi?")

    TEMEL = ["YAS", "KADIN", "BMI"]

    print("\nM1 — BİRİNCİL: FT3/FT4 oranı ~ serum Se (z), yaş+cinsiyet+BMI ayarlı")
    m, n = uydur(df, "ORAN", ["SE_Z"] + TEMEL)
    bildir("M1 FT3/FT4 ~ SE_Z", "ORAN", "SE_Z", m, n, satir)

    print("\nM2 — İKİNCİL sonlanımlar (aynı ayar)")
    for y, ad in (("FT3", "FT3"), ("FT4", "FT4"), ("LOG_TSH", "log(TSH)"),
                  ("TT3_TT4", "TT3/TT4")):
        m, n = uydur(df, y, ["SE_Z"] + TEMEL)
        bildir(f"M2 {ad} ~ SE_Z", y, "SE_Z", m, n, satir)

    print("\nM3 — KAN selenyumu (bağımsız maruziyet ölçümü, farklı kompartman)")
    for y, ad in (("ORAN", "FT3/FT4"), ("FT3", "FT3"), ("LOG_TSH", "log(TSH)")):
        m, n = uydur(df, y, ["BSE_Z"] + TEMEL)
        bildir(f"M3 {ad} ~ BSE_Z (kan Se)", y, "BSE_Z", m, n, satir)

    print("\nM4 — KARIŞTIRICI KONTROLÜ (VA-07 dersi): + kreatinin")
    m, n = uydur(df, "ORAN", ["SE_Z"] + TEMEL + ["KREATININ"])
    bildir("M4 FT3/FT4 ~ SE_Z + kreatinin", "ORAN", "SE_Z", m, n, satir)

    print("\nM5 — DUYARLILIK: otoimmün tiroid belirteci negatif olanlar")
    alt = df[df.OTOIMMUN == 0]
    m, n = uydur(alt, "ORAN", ["SE_Z"] + TEMEL)
    bildir("M5 FT3/FT4 ~ SE_Z (otoimmün neg.)", "ORAN", "SE_Z", m, n, satir)

    print("\nM6 — TERS YÖN: selenyum adipozite ile ilişkili mi? (Se bir obezite belirteci mi)")
    for y, ad in (("BMI", "BMI"), ("KILO", "KİLO")):
        m, n = uydur(df, y, ["SE_Z", "YAS", "KADIN"])
        bildir(f"M6 {ad} ~ SE_Z", y, "SE_Z", m, n, satir)

    print("\nM7 — TABAKA: ilişki BMI tabakalarında farklı mı?")
    for ad, a in (("BMI<30", df[df.BMI < 30]), ("BMI>=30", df[df.BMI >= 30])):
        m, n = uydur(a, "ORAN", ["SE_Z"] + TEMEL)
        bildir(f"M7 FT3/FT4 ~ SE_Z ({ad})", "ORAN", "SE_Z", m, n, satir)

    pd.DataFrame(satir).to_csv(nh.CIKTI / "va43_selenyum_tiroid.csv",
                               index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va43_selenyum_tiroid.csv'}")
    print("\n⚠ rT3 NHANES'te YOK (doğrulandı) → bu analiz D3 kolunu GÖREMEZ.")
    print("  Pozitif bir FT3/FT4 sonucu bile 'selenyum D2'yi seçici artırıyor' demez;")
    print("  iddia 199'un kendi dersi (KiSel-10'da rT3 da ARTTI) burada test EDİLEMEZ.")


if __name__ == "__main__":
    main()
