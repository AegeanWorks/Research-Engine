# VA564 — RS_fMRI kaynakça çeşitlendi (251. tur); matris v500

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-32 alt-ajan raporu yeniden doğrulandı; zaman ölçeği karşı-yönü ve yapısal null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA563-kanonik-v488.csv'den sıfırdan hesaplandı. RS_fMRI 76-kaynak katmanındaydı. K13: scratch/k13-va564.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40566750 (2025, Diabetes Obes Metab)** | Obezite INT | Zaman ölçeği **kısaldı**. |
| **28331554 (2017, J Neurodev Disord)** | Prader-Willi | Hipotalamik FC değişti, hacim **null**. |
| **42571999 (2026, Diabetes Obes Metab)** | Obez T2DM | Senkronizasyon bozuldu, süre **null**. |

Sonuç: farklı kaynak **76 → 79**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b8c03cffeERcNtf5RI2lgw8) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iştah**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel korelasyonlar nedensellik kurmaz, fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA563 | VA564 |
|---|---|---|
| Kenar | 5213 | **5223** (+10) |
| Düğüm | 1671 | **1674** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
398 uygulamanın ardından rule 7, RS_fMRI'i 'daha güçlü bağlantı = daha kötü' anlatısından çıkarıyor: obezitede sinyal zaman ölçeği kısalıyor, PWS'te hipotalamus yapısal olarak normal ama işlevsel olarak farklı ve T2DM'de süre değil obezite ağ bozulmasını izliyor.

## 9. VA44 → VA564 zinciri
VA44–VA563 → **VA564: RS_fMRI kaynağa çıkarıldı; 76-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va564.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
