"""
VA-18 · PROTEİN SEYRELMESİ (H04, protein leverage) — Z1, Z2, Z4 TESTİ
Kaynaklar: USDA ERS besin öğesi arzı 1909-2010 + NHANES diyet geri çağırma 2003-2023

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN (GUIDELINE §8)  Tarih: 2026-09-25
Tur: [tur-18](../../01_SORULAR/tur-18-protein-seyrelme-H04.md) — öngörüler Ö1-Ö8 orada.
============================================================================

HİPOTEZİN ÖZGÜL İMZASI (Simpson & Raubenheimer)
  Protein alımı SABİT bir hedefe öncelikli olarak düzenlenir. Diyetteki protein
  ORANI düşerse, hedefe ulaşmak için TOPLAM enerji alımı artar.
  -> İmza: MUTLAK protein ~sabit kalırken TOPLAM enerji artar ve protein
     ORANI düşer. Üçü birlikte görülmelidir.

BİRİNCİL SONLANIM (tek) — ERS arzı, kırılma çevresi
  Protein enerji yüzdesi: 1970-78 ortalaması vs 1990-99 ortalaması.
  YORUM KURALI (önceden):
    • oran düştü VE mutlak protein ~sabit (<%5 değişim) VE enerji arttı
        -> leverage İMZASI VAR (Z1 +)
    • oran düştü ama mutlak protein de belirgin arttı (>%5)
        -> oran düşüşü var ama leverage imzası YOK (protein hedefi aşılıyor)
    • oran düşmedi -> Z1 −

İKİNCİL 1 — Z2 büyüklük (aritmetik, önceden tanımlı)
  Leverage modelinin öngördüğü enerji artışı = E0 × (p0/p1 − 1)
  (p = protein enerji oranı). Hedef: Tur 01'in 200-265 kcal/gün kalıcı dengesizliği.
  ⚠ ERS arz düzeyleri gerçek alımdan yüksek; bu yüzden Z2 hem ERS hem NHANES
     düzeyleriyle hesaplanır ve ORAN kullanılır, mutlak kcal değil.

İKİNCİL 2 — Z1 modern pencere (NHANES 2003-2023, tek AMPM yöntemi)
  Protein enerji yüzdesinin seküler eğilimi.

İKİNCİL 3 — Z4 doz-yanıt (NHANES)
  BMI ~ protein enerji yüzdesi beşlikleri.
  ⚠ ASİMETRİK YORUM (önceden yazıldı): obez bireyler enerjiyi eksik bildirir ve
    eksik bildirim SEÇİCİDİR — karbonhidrat/yağ, proteinden daha çok eksik
    bildirilir. Bu, obezlerde protein YÜZDESİNİ yapay olarak YÜKSELTİR ve
    POZİTİF bir protein%–BMI ilişkisini beklenen artefakt yönü yapar.
    Leverage NEGATİF ilişki öngörür. Dolayısıyla:
      • negatif ilişki  -> artefakta RAĞMEN görülüyor, H04 lehine (muhafazakâr)
      • pozitif / null  -> BİLGİ VERMEZ (artefakt yönü)

SINIRLAMALAR (önceden)
  1. ERS = arz, alım değil; kayıp düzeltmesiz. Oran ve eğilim için kullanılır.
  2. ERS 2010'da bitiyor.
  3. NHANES 24 sa geri çağırma, öz-bildirim (D3z), tek gün.
  4. 1999-2002 AMPM öncesi -> birincil NHANES penceresi 2003+.
  5. Kesitsel; nedensellik yok.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
ERS = nh.CIKTI / "va17a_ers_besin_ogesi.csv"
YAS_ALT, YAS_UST = 20, 74
HEDEF_KCAL = (200, 265)          # Tur 01 Z2 hedefi


def ers_analizi() -> dict:
    df = pd.read_csv(ERS)
    pk = next(c for c in df.columns if c.lower().startswith("protein"))
    ek = next(c for c in df.columns if c.lower().startswith("food energy"))
    df = df[["YIL", pk, ek]].rename(columns={pk: "PROT_G", ek: "KCAL"}).dropna()
    df["PROT_PCT"] = df.PROT_G * 4 / df.KCAL * 100

    print("=" * 84); print("ERS ARZI — protein ve enerji, dönem ortalamaları"); print("=" * 84)
    print(f"  {'dönem':10s} {'protein g/gün':>14s} {'enerji kcal':>12s} {'protein % enerji':>17s}")
    for yil, grup in df.groupby("YIL"):
        print(f"  {int(yil):>10d} {grup['PROT_G'].mean():>14.2f} "
              f"{grup['KCAL'].mean():>12.1f} {grup['PROT_PCT'].mean():>17.2f}")
    return {
        "donem_sayisi": int(df["YIL"].nunique()),
        "protein_g_ortalama": float(df["PROT_G"].mean()),
        "kcal_ortalama": float(df["KCAL"].mean()),
        "protein_yuzde_ortalama": float(df["PROT_PCT"].mean()),
    }
