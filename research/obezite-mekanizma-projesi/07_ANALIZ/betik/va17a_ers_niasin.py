"""
VA-17a · ABD KİŞİ BAŞI BESİN ÖĞESİ ARZI 1909-2010 — H34'ÜN Z1/Z2 KÖPRÜSÜ
Kaynak: USDA ERS / CNPP "Nutrient Availability" (arşiv, son güncelleme 2015-02-01)

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN (GUIDELINE §8)  Tarih: 2026-09-23
============================================================================
BAĞLAM
  H34 ([Tur 17](../../01_SORULAR/tur-17-B-vitamin-fortifikasyon-LCN2-gravitostat.md)):
  Zhou SS (WJG 2010) "ABD'de kişi başı niasin tüketimi 1941 zorunlu
  fortifikasyonundan bu yana İKİYE KATLANDI" diyor. Bu iddia şimdiye kadar
  İKİNCİL KAYNAKTAN alındı. Bu betik onu BİRİNCİL SERİDEN doğrular ya da çürütür.

BİRİNCİL SONLANIM (tek)
  Kişi başı günlük niasin arzının 1941 ÖNCESİ ile günümüz arasındaki ORANI.
  YORUM KURALI (önceden yazıldı):
    oran >= 1.8  -> Zhou'nun "ikiye katlandı" iddiası DOĞRULANDI
    1.3 - 1.8    -> yön doğru, büyüklük abartılmış
    < 1.3        -> iddia ÇÜRÜTÜLDÜ

İKİNCİL
  1. Kırılmanın yılı: seri 1941'de sıçruyor mu? (fortifikasyon zorunlu oldu)
  2. ÖZGÜLLÜK: tiamin ve riboflavin de aynı anda aynı oranda sıçradı mı?
     Üçü de 1941'de aynı una katıldı -> ÜÇÜ DE sıçramalı.
     ÖNGÖRÜM (K13): üçü de sıçrayacak; niasin özgül OLMAYACAK.
     ⚠ [VA-17b](../VA17-RAPOR.md)'de AYNI öngörüyü kurmuş ve YANILMIŞTIM
       (modern pencerede ayrışmışlardı). Burada 1941 penceresine bakıyoruz —
       farklı dönem, öngörü yeniden test ediliyor.
  3. Obezite kırılmasıyla hizalama: ABD obezite kırılması 1980-88 ([Tur 01](../../01_SORULAR/tur-01-cerceve.md)).
     Niasin arzı o pencerede ne yapıyor? Zhou 10 yıllık gecikme öneriyor
     -> 1970-78 arasında bir artış görülmeli.

SINIRLAMALAR (önceden)
  1. ARZ verisi, ALIM değil. Gıda kaybı/israf düzeltilmemiş -> düzeyler
     gerçek alımdan yüksek. Ama EĞİLİM için kullanılabilir (D9/E1, ekolojik).
  2. Seri 2010'da bitiyor (CNPP artık güncellemiyor).
  3. Ekolojik veri; birey düzeyinde çıkarım yapılamaz (ekolojik yanılgı).
  4. Besin bileşim tabloları zaman içinde revize edildi; eski yılların
     değerleri geriye dönük yeniden hesaplanmış olabilir -> yapay basamaklar
     mümkün. Sıçrama bulunursa bu ihtimal ayrıca tartışılmalı.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh

DIS = nh.KOK / "veri" / "dis"
KAYNAK = DIS / "ers_besin_ogesi__Totals.csv"


def temizle() -> pd.DataFrame:
    ham = pd.read_csv(KAYNAK, header=None, dtype=str)
    ust, alt = ham.iloc[1], ham.iloc[2]
    adlar = []
    for i in range(ham.shape[1]):
        a = str(alt[i]).strip() if pd.notna(alt[i]) else ""
        u = str(ust[i]).strip() if pd.notna(ust[i]) else ""
        ad = a if a and a.lower() != "nan" else u
        ad = " ".join(ad.split())
        adlar.append(ad if ad and ad.lower() != "nan" else f"kol{i}")
    ham.columns = adlar

    # Yıl satırlarını bul (ilk sütun 4 haneli sayı)
    ilk = ham.columns[0]
    yil = pd.to_numeric(ham[ilk], errors="coerce")
    df = ham[yil.between(1900, 2030)].copy()
    df["YIL"] = yil[yil.between(1900, 2030)].astype(int)

    for c in df.columns:
        if c not in ("YIL", ilk):
            df[c] = pd.to_numeric(df[c].astype(str).str.replace(",", "", regex=False), errors="coerce")
    return df.drop(columns=[ilk]).reset_index(drop=True)


def oran(df: pd.DataFrame, kol: str, a: tuple[int, int], b: tuple[int, int]) -> tuple[float, float, float]:
    xa = df.loc[df.YIL.between(*a), kol].mean()
    xb = df.loc[df.YIL.between(*b), kol].mean()
    return xa, xb, (xb / xa if xa and not np.isnan(xa) else float("nan"))


def main():
    print("=" * 78); print("VA-17a · ABD KİŞİ BAŞI BESİN ÖĞESİ ARZI (USDA ERS, 1909-2010)"); print("=" * 78)
    df = temizle()
    print(f"\nSatır: {len(df)}   yıl aralığı: {df.YIL.min()}–{df.YIL.max()}")

    hedef = {}
    for istenen in ("Niacin", "Thiamin", "Riboflavin", "Food energy", "Folate (DFE)", "Iron"):
        eslesen = [c for c in df.columns if istenen.split()[0].lower() in c.lower()]
        if eslesen:
            hedef[istenen] = eslesen[0]
    print(f"Bulunan sütunlar: {hedef}")

    nia = hedef.get("Niacin")
    if nia is None:
        print("✗ Niasin sütunu bulunamadı"); return

    # ---------------- BİRİNCİL ---------------- #
    print("\n" + "=" * 78); print("BİRİNCİL — 1941 öncesi vs güncel niasin arzı"); print("=" * 78)
    a, b, r = oran(df, nia, (1909, 1940), (2000, 2010))
    print(f"  1909-1940 ortalama : {a:7.2f} mg/gün")
    print(f"  2000-2010 ortalama : {b:7.2f} mg/gün")
    print(f"  ORAN               : {r:7.2f}×")
    karar = ("Zhou'nun 'ikiye katlandı' iddiası DOĞRULANDI" if r >= 1.8 else
             "yön doğru, büyüklük ABARTILMIŞ" if r >= 1.3 else "iddia ÇÜRÜTÜLDÜ")
    print(f"  -> Önceden yazılan kurala göre: {karar}")

    # ---------------- İKİNCİL 1 — kırılma yılı ---------------- #
    print("\n" + "=" * 78); print("İKİNCİL 1 — 1935-1955 penceresi: sıçrama var mı?"); print("=" * 78)
    kols = [k for k in ("Niacin", "Thiamin", "Riboflavin", "Iron", "Food energy") if k in hedef]
    print("  yıl   " + "".join(f"{k:>14s}" for k in kols))
    for y in range(1935, 1956):
        s = df[df.YIL == y]
        if s.empty:
            continue
        print(f"  {y}  " + "".join(f"{s[hedef[k]].iloc[0]:>14.1f}" for k in kols))

    # ---------------- İKİNCİL 2 — özgüllük ---------------- #
    print("\n" + "=" * 78); print("İKİNCİL 2 — ÖZGÜLLÜK: 1941 sıçraması niasine mi özgü?"); print("=" * 78)
    print(f"  {'besin':14s} {'1935-40':>9s} {'1945-50':>9s} {'oran':>7s} {'2000-10':>9s} {'uzun oran':>10s}")
    for k in kols:
        c = hedef[k]
        p1, p2, r1 = oran(df, c, (1935, 1940), (1945, 1950))
        _, p3, r2 = oran(df, c, (1935, 1940), (2000, 2010))
        print(f"  {k:14s} {p1:9.1f} {p2:9.1f} {r1:7.2f} {p3:9.1f} {r2:10.2f}")
    print("\n  Yorum: 1941 fortifikasyonu niasin+tiamin+riboflavin+demir'i BİRLİKTE")
    print("  yükseltmeliydi. Yalnız niasin yükseldiyse başka bir şey oluyor.")

    # ---------------- İKİNCİL 3 — obezite kırılmasıyla hizalama ---------------- #
    print("\n" + "=" * 78); print("İKİNCİL 3 — obezite kırılması (1980-88) ve 10 yıl öncesi"); print("=" * 78)
    print(f"  {'dönem':12s} " + "".join(f"{k:>14s}" for k in kols))
    for ad, (y1, y2) in {"1960-69": (1960, 1969), "1970-78": (1970, 1978),
                         "1980-88": (1980, 1988), "1990-99": (1990, 1999),
                         "2000-10": (2000, 2010)}.items():
        s = df[df.YIL.between(y1, y2)]
        print(f"  {ad:12s} " + "".join(f"{s[hedef[k]].mean():>14.1f}" for k in kols))

    _, _, r70 = oran(df, nia, (1960, 1969), (1970, 1978))
    print(f"\n  Niasin 1960-69 -> 1970-78 oranı: {r70:.3f}")
    print("  (Zhou 10 yıllık gecikme öneriyor; obezite kırılması 1980-88)")

    df.to_csv(nh.CIKTI / "va17a_ers_besin_ogesi.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va17a_ers_besin_ogesi.csv'}")


if __name__ == "__main__":
    main()
