"""
VA-02b (devam) · KIRILMA PENCERESİNİN KENDİSİ: NHANES II (1976-80) -> NHANES III (1988-94)
Tur 01'de obezite artış hızının 6.7 kat hızlandığı aralık.

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)  Tarih: 2026-09-21
============================================================================

SORU
  Kırılmanın kendisi rijit bir kayma mıydı, yoksa genişleme imzası
  (VA-02: 1999-2023; va02c: 1988-2023) kırılmada da var mıydı?
  Bu, Flegal & Troiano 2000'in doğrudan tekrarıdır (ABD 1976-80 -> 1988-94).

BİRİNCİL SONLANIM (değişmedi)
  R = Δp95 / Δp50, 1976-1980 -> 1988-1994, cinsiyete göre

YORUM KURALI (önceden)
  R ≈ 1  -> kırılma rijit kaymaydı; genişleme sonradan geldi
           (iki ayrı mekanizma dönemi ima eder)
  R > 1  -> genişleme imzası kırılmanın KENDİSİNDE var
           (tek mekanizma, en baştan heterojen)

BİLİNEN SINIRLAMALAR (önceden yazıldı)
  1. NHANES II antropometri dosyasında GEBELİK değişkeni yok. Gebe kadınlar
     dışlanamıyor. Etki: 20-44 yaş kadınların ~%3-4'ü; üst kuyruğu hafif
     yukarı iter. -> ERKEKLER daha temiz karşılaştırma; kadın sonucu bu
     uyarıyla okunur.
  2. NHANES II ağırlığı (N2BM0282) tam sayı; tasarım 32 tabaka × 2 PSU.
  3. BMI hesaplanmış (kg×100 / (cm×10)²), NHANES III'te ise hazır.
     Yuvarlama farkı ihmal edilebilir.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh
from va02_bmi_dagilim import dongu_ozeti, YUZDELIKLER, YAS_ALT, YAS_UST
from va02c_nhanes3_genisletme import nhanes3_hazirla, R_hesapla, R_bootstrap


def nhanes2_hazirla() -> pd.DataFrame:
    df = nh.nhanes2_yukle()
    n0 = len(df)
    df = df[(df.RIDAGEYR >= YAS_ALT) & (df.RIDAGEYR <= YAS_UST)]
    n1 = len(df)
    df = df[df.BMXBMI.notna() & (df.BMXBMI < 100) & df.W.notna() & (df.W > 0)]
    n2 = len(df)
    print(f"NHANES II filtre: {n0} -> yaş: {n1} -> BMI+ağırlık: {n2}   "
          f"(gebe dışlanamadı — sınırlama 1)")
    return df[["SEQN", "BMXBMI", "RIAGENDR", "RIDAGEYR", "W",
               "SDMVSTRA", "SDMVPSU", "DONGU", "ORTA_NOKTA"]]


def main():
    print("=" * 78); print("VA-02b · KIRILMA PENCERESİ  1976-80 -> 1988-94"); print("=" * 78)
    n2 = nhanes2_hazirla()
    n3 = nhanes3_hazirla(faz_ayir=False)
    df = pd.concat([n2, n3], ignore_index=True)

    ozet = dongu_ozeti(df)
    ozet.to_csv(nh.CIKTI / "va02d_kirilma_ozet.csv", index=False, encoding="utf-8")

    print("\nYÜZDELİKLER:")
    print(ozet[["cinsiyet", "dongu", "n", "p5", "p10", "p25", "p50", "p75", "p90", "p95",
                "ortalama", "sd"]].to_string(index=False, float_format=lambda v: f"{v:6.2f}"))

    print("\n" + "=" * 78); print("BİRİNCİL SONLANIM  R = Δp95/Δp50"); print("=" * 78)
    R = R_hesapla(ozet, "1976-1980", "1988-1994")
    R.to_csv(nh.CIKTI / "va02d_kirilma_R.csv", index=False, encoding="utf-8")
    for _, r in R.iterrows():
        print(f"  {r.cinsiyet:6s} Δp5 {r.d_p5:+5.2f}  Δp50 {r.d_p50:+5.2f}  Δp95 {r.d_p95:+5.2f}"
              f"  -->  R = {r.R_95_50:5.2f}   R(5/50) = {r.R_5_50:5.2f}"
              f"   SD {r.sd_ilk:.2f}->{r.sd_son:.2f}  CV {r.cv_ilk:.3f}->{r.cv_son:.3f}")

    print("\nBOOTSTRAP GA (500 tekrar):")
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        m, lo, hi, p = R_bootstrap(df, "1976-1980", "1988-1994", cins)
        print(f"  {ad:6s}  R = {m:5.2f}  [{lo:5.2f}, {hi:5.2f}]  P(R>1) = {p:.3f}")

    # Tüm yüzdeliklerin mutlak değişimi — gradyan var mı?
    print("\nTÜM YÜZDELİKLERDE Δ (1976-80 -> 1988-94):")
    for cins, g in ozet.groupby("cinsiyet", observed=True):
        a = g[g.dongu == "1976-1980"].iloc[0]; b = g[g.dongu == "1988-1994"].iloc[0]
        d = [b[f"p{p}"] - a[f"p{p}"] for p in YUZDELIKLER]
        print(f"  {cins:6s} " + "  ".join(f"p{p}:{v:+5.2f}" for p, v in zip(YUZDELIKLER, d)))

    # Referans doğrulama: Tur 01 obezite prevalansı
    print("\nDOĞRULAMA — obezite prevalansı (BMI≥30), Tur 01 referansı: 1976-80 %15.0, 1988-94 %23.2")
    for dongu, g in df.groupby("DONGU", observed=True):
        ob = np.average((g.BMXBMI >= 30).astype(float), weights=g.W) * 100
        print(f"  {dongu}: %{ob:.1f}  (yaş-standardize DEĞİL; ham ağırlıklı)")

    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
