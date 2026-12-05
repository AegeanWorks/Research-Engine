# VA597 — CBF kaynakça çeşitlendi (285. tur); matris v533

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-37 alt-ajan raporu yeniden doğrulandı; global null ve bölgesel karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA596-kanonik-v521.csv'den sıfırdan hesaplandı. CBF 82-kaynak katmanındaydı. K13: scratch/k13-va597.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42741836 (2026, Hypertension)** | ASL 527 kişi | Risk faktörleri akışı **düşürdü**. |
| **42205008 (2026, J Neurochem)** | Burun içi insülin | Koşul farkı **null**, zaman etkisi var. |
| **40331380 (2025, Acta Med Sin)** | T2DM ASL | Global null, bölgesel **artış**. |

Sonuç: farklı kaynak **82 → 85**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd687a108ffefdjS1SAX2b2Egk) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen görüntüleme/iştah köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
ASL ve ultrason dolaylı akış ölçümleridir; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA596 | VA597 |
|---|---|---|
| Kenar | 5605 | **5612** (+7) |
| Düğüm | 1770 | **1773** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
431 uygulamanın ardından rule 7, CBF'i 'tek bir sayı' anlatısından çıkarıyor: damar riski düşürüyor, insülin ve egzersiz koşul farkı yaratmıyor ve diyabette global ölçüm null kalırken bölgesel akış artıyor.

## 9. VA44 → VA597 zinciri
VA44–VA596 → **VA597: CBF kaynağa çıkarıldı; 82-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va597.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
