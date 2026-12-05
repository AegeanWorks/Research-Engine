# VA482 — RS_fMRI kaynakça çeşitlendi (171. tur); matris v418

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-18 alt-ajan raporu yeniden doğrulandı; hormon-bağlantı null'u ve HbA1c ters-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA481-kanonik-v406.csv'den sıfırdan hesaplandı. RS_fMRI 60-kaynak katmanındaydı. K13: scratch/k13-va482.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42972670 (2026, BJPsych Open)** | Bipolar gençlik | Bağlantı ile hormon **ilişkisiz**. |
| **42096043 (2026, Brain Imaging Behav)** | Diyabetik böbrek | HbA1c negatif, BOLD-CBF. |
| **42318034 (2026, Imaging Neurosci)** | rs-fMRI + FDG PET | Zamansal korelasyon glukozla ölçeklendi. |

Sonuç: farklı kaynak **60 → 63**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd772ae0effe544ADooYk6Wyff) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **iştah**, bir **CBF**, bir **PET_beyin_metabolizma** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/ters-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel korelasyon nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA481 | VA482 |
|---|---|---|
| Kenar | 4135 | **4145** (+10) |
| Düğüm | 1425 | **1428** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
315 uygulamanın ardından rule 7, RS_fMRI'i 'hormon ve davranışı yansıtan bağlantı' anlatısından çıkarıyor: bağlantı hormone bağlı değil, glisemi BOLD-CBF'i ters yönde etkiliyor ve içsel dinamikler glukoz maliyetini izliyor.

## 9. VA44 → VA482 zinciri
VA44–VA481 → **VA482: RS_fMRI kaynağa çıkarıldı; 60-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va482.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
