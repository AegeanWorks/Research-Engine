"""
VA-02f · MÜKERRER DÖNGÜ KUSURU: ETKİ ÖLÇÜMÜ

============================================================================
KUSUR (2026-09-23'te bulundu, kendi veri tabanımızda)
============================================================================
`nhanes_birlesik.parquet` hem "2017-2018" hem "2017-Mar2020" döngüsünü taşıyor.
2017-Mar2020 (P_) dosyası, 2017-2018 katılımcılarını ZATEN İÇERİR (üstüne
2019-Mar2020 eklenmiştir). Normalde bu çift sayım SEQN ile yakalanırdı, ama:

  ⚠ CDC, P_ dosyaları için SEQN'LERİ YENİDEN ATAMIŞ.
     2017-2018    : SEQN 93 703 - 102 956
     2017-Mar2020 : SEQN 109 263 - 124 822   (kesişim = 0)

Bu yüzden "benzersiz SEQN" kontrolü sessizce geçiyor ve ~9 254 kişi
veri tabanında İKİ KEZ bulunuyor (toplamın ~%7'si).

============================================================================
BU BETİĞİN SORUSU (tek, önceden belirlenmiş)
============================================================================
Kusur, VA-02'nin yayımlanmış sayılarını değiştiriyor mu?

  BİRİNCİL SONLANIM (VA-02)  R = Δp95/Δp50, 1999-2000 -> 2021-2023
      Bu iki uç döngü de temiz -> ETKİLENMEMESİ BEKLENİYOR (kontrol edilecek).

  İKİNCİL (VA-02)  persentil başına BMI/10 yıl gradyanı (ağırlıklı regresyon,
      TÜM döngüler) -> mükerrer döngü bu regresyonda iki yakın nokta üretiyor
      ve 2017-2020 dönemini fazla ağırlıklandırıyor -> ETKİLENEBİLİR.

YORUM KURALI (önceden yazıldı)
  Gradyan katsayıları |Δ| < 0.05 BMI/10 yıl değişiyorsa: kusur raporlanır ama
  sonuçlar düzeltilmez (ihmal edilebilir).
  |Δ| >= 0.05 ise: VA-02 raporundaki ikincil sayılar düzeltilir ve
  birlesik_vt_kur.py'ye kalıcı dedüplikasyon eklenir.

DOĞRU ELE ALIŞ (NHANES rehberi)
  2017-Mar2020 dönemi için P_ dosyaları 2017-2018'in YERİNE geçer; ikisi
  birlikte kullanılmaz. Uzun seri için P_ tutulur (3.2 yıllık ağırlık taşır).
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
YUZDELIKLER = [5, 10, 25, 50, 75, 90, 95]
YAS_ALT, YAS_UST = 20, 74


def yuzdelik_serisi(df: pd.DataFrame) -> pd.DataFrame:
    """Döngü × yüzdelik tablosu (ağırlıklı)."""
    satir = []
    for (d, mid), g in df.groupby(["DONGU", "ORTA_NOKTA"], observed=True):
        s = {"DONGU": d, "ORTA_NOKTA": mid, "n": len(g)}
        for q in YUZDELIKLER:
            s[f"p{q}"] = float(nh.agirlikli_yuzdelik(g.BMI.values, g.W_MEC.values, q / 100))
        satir.append(s)
    return pd.DataFrame(satir).sort_values("ORTA_NOKTA").reset_index(drop=True)


def gradyan(tab: pd.DataFrame) -> dict:
    """Her yüzdelik için BMI / 10 yıl eğimi (n ile ağırlıklı EKK)."""
    x = tab.ORTA_NOKTA.values
    w = tab.n.values.astype(float)
    out = {}
    for q in YUZDELIKLER:
        y = tab[f"p{q}"].values
        X = np.column_stack([np.ones_like(x), x])
        W = np.diag(w)
        beta = np.linalg.solve(X.T @ W @ X, X.T @ W @ y)
        out[f"p{q}"] = beta[1] * 10.0
    return out


def main():
    print("=" * 78)
    print("VA-02f · MÜKERRER DÖNGÜ KUSURUNUN ETKİSİ")
    print("=" * 78)

    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "ORTA_NOKTA", "W_MEC", "BMI",
                                  "YAS", "CINSIYET", "GEBE"])
    vt = vt[(vt.YAS >= YAS_ALT) & (vt.YAS <= YAS_UST) & (vt.GEBE != 1)
            & vt.BMI.notna() & (vt.W_MEC > 0)]

    for cins, etiket in ((1, "ERKEK"), (2, "KADIN")):
        d = vt[vt.CINSIYET == cins]
        tam = yuzdelik_serisi(d)                                   # mevcut hâli
        ded = yuzdelik_serisi(d[d.DONGU != "2017-2018"])           # P_ tutulur
        alt = yuzdelik_serisi(d[d.DONGU != "2017-Mar2020"])        # 2017-2018 tutulur

        print(f"\n{'=' * 78}\n{etiket}\n{'=' * 78}")

        # --- birincil sonlanım: uç döngüler ---
        ilk, son = tam.iloc[0], tam.iloc[-1]
        R = (son.p95 - ilk.p95) / (son.p50 - ilk.p50)
        print(f"  BİRİNCİL  R = Δp95/Δp50 ({ilk.DONGU} -> {son.DONGU}) = {R:.3f}")
        print(f"            (uç döngüler mükerrerlikten etkilenmiyor — değişmez)")

        # --- ikincil: gradyan ---
        g_tam, g_ded, g_alt = gradyan(tam), gradyan(ded), gradyan(alt)
        print(f"\n  İKİNCİL  persentil gradyanı (BMI / 10 yıl)")
        print(f"  {'yüzdelik':>9s} {'mevcut':>9s} {'P_ tutuldu':>11s} {'17-18 tut.':>11s} "
              f"{'|Δ| maks':>9s}")
        maks = 0.0
        for q in YUZDELIKLER:
            k = f"p{q}"
            d1, d2 = abs(g_ded[k] - g_tam[k]), abs(g_alt[k] - g_tam[k])
            maks = max(maks, d1, d2)
            print(f"  {k:>9s} {g_tam[k]:+9.3f} {g_ded[k]:+11.3f} {g_alt[k]:+11.3f} "
                  f"{max(d1, d2):9.3f}")
        print(f"\n  → En büyük sapma: {maks:.3f} BMI/10 yıl  "
              f"→ {'ÖNEMSİZ (<0.05), düzeltme gerekmiyor' if maks < 0.05 else 'ÖNEMLİ (>=0.05), DÜZELTİLMELİ'}")

    # --- mükerrerliğin boyutu ---
    print(f"\n{'=' * 78}\nMÜKERRERLİĞİN BOYUTU\n{'=' * 78}")
    n1 = (vt.DONGU == "2017-2018").sum()
    n2 = (vt.DONGU == "2017-Mar2020").sum()
    print(f"  2017-2018      analitik n = {n1:6d}")
    print(f"  2017-Mar2020   analitik n = {n2:6d}  (2017-2018'i İÇERİR + 2019-Mar2020)")
    print(f"  Toplam analitik n         = {len(vt):6d}")
    print(f"  Tahmini mükerrer kişi     = {n1:6d}  (%{100 * n1 / len(vt):.1f})")


if __name__ == "__main__":
    main()
