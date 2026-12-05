# VA590 — fNIRS kaynakça çeşitlendi (276. tur); matris v526

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-36 alt-ajan raporu yeniden doğrulandı; oksijenasyon-davranış ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA589-kanonik-v514.csv'den sıfırdan hesaplandı. fNIRS 80-kaynak katmanındaydı. K13: scratch/k13-va590.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42352567 (2026, Brain Sci)** | Oksijenasyon | Performans farkı **null**. |
| **43088297 (2026, Brain Sci)** | Fiziksel aktivite | Davranış ve bağlantı ayrıştı. |
| **42559056 (2026, Imaging Neurosci)** | Çok yavaş koşu | Ruh hali ve PFC iyileşti. |

Sonuç: farklı kaynak **80 → 83**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6911100ffe2gk30u0ROVPzXf) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen CBF/iştah/gıda-cue köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Egzersiz deneyseldir, öneri değil; oksijenasyon metabolik veya iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA589 | VA590 |
|---|---|---|
| Kenar | 5524 | **5532** (+8) |
| Düğüm | 1749 | **1752** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
424 uygulamanın ardından rule 7, fNIRS'i 'beyin aktivitesinin doğrudan okunması' anlatısından çıkarıyor: sinyal davranışı öngörüyor ama koşul farkı yaratmıyor, aktivite düzeni davranış ile bağlantıyı ayırıyor ve çok hafif tempo bile ruh halini değiştiriyor.

## 9. VA44 → VA590 zinciri
VA44–VA589 → **VA590: fNIRS kaynağa çıkarıldı; 80-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va590.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
