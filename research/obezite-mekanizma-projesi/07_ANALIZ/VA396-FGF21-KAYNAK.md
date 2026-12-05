# VA396 — FGF21 kaynakça çeşitlendi (85. tur); matris v332

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; üç karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA395-kanonik-v320.csv'den sıfırdan hesaplandı. 44-kaynak katmanında **FGF21** vardı (son doğrudan VA378, 41→44). K13: scratch/k13-va396.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42709008** (2026, FASEB J) | Fenofibrat + olanzapin, FGF21 KO | Koruma FGF21'e bağımlı AMA akut FGF21 artışı yetersiz. |
| **41931110** (2026, J Physiol) | Dişi Fgf21 KO, DIO | FGF21 kaybı obezite/glukoz bozulmasını şiddetlendirdi. |
| **41204286** (2025, J Transl Med) | 30 obez, ketojenik diyet | Kilo düştü AMA FGF21 **%51.9 azaldı**. |

Sonuç: farklı kaynak **44 → 47**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd85f0e89ffenedReRcSHi8p1C) EPMC core taraması; üç PMID EXT_ID ile yeniden doğrulandı. FGF21 ölçmeyen ve derleme adaylar elendi.

## 4. Kopru ve sınırlar
İki fare kaynağı **iştah** köprüsü taşıyor; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (üç karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan klinik).

## 6. Dürüst kısıt
Fenofibrat/ketojenik diyet deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v332
| Ölçü | VA395 | VA396 |
|---|---|---|
| Kenar | 2959 | **2969** (+10) |
| Düğüm | 1167 | **1170** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
229 uygulamanın ardından rule 7, FGF21'i tek bir 'kilo kaybettiren hormon' anlatısından çıkarıyor: yükseltmek tek başına korumuyor, kaybı dişi obezitede zararlı ve ketojenik kilo kaybı seviyeyi düşürüyor.

## 9. VA44 → VA396 zinciri
VA44–VA395 → **VA396: FGF21 44→47 kaynağa çıkarıldı; 2969 kenar/1170 düğüm; matris v332**; 44-kaynak katmanında 5 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va396_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
