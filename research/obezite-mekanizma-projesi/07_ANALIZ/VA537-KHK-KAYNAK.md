# VA537 — KHK kaynakça çeşitlendi (226. tur); matris v473

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-27 alt-ajan raporu yeniden doğrulandı; KHK eğilim null'u ve tümör karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA536-kanonik-v461.csv'den sıfırdan hesaplandı. KHK 71-kaynak katmanındaydı. K13: scratch/k13-va537.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41152612 (2026, Naunyn Arch Pharmacol)** | M35G | KHK-C baskılandı. |
| **41760319 (2026, In Vivo)** | Dişi HFCS | KHK sadece eğilim, glukoz korundu. |
| **42724565 (2027, Bioact Mater)** | Tümör KHK | Manganez fruktozu **artırdı**. |

Sonuç: farklı kaynak **71 → 74**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6ef92caffeClxNeKWOnghw9H) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **DNL/AMPK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (hücre/fare).

## 6. Dürüst kısıt
Flavonoid ve metalloplatform deneyseldir, öneri değil; KHK eğilimi Kanıt değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA536 | VA537 |
|---|---|---|
| Kenar | 4875 | **4889** (+14) |
| Düğüm | 1590 | **1593** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
370 uygulamanın ardından rule 7, KHK'i 'belirleyici enzim' anlatısından çıkarıyor: bileşik KHK-C'yi baskılıyor, dişi farelerde anlamlı değişim olmadan glukoz korunuyor ve tümör ortamında inhibitörle karşıt bir yükseliş görülüyor.

## 9. VA44 → VA537 zinciri
VA44–VA536 → **VA537: KHK kaynağa çıkarıldı; 71-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va537.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
