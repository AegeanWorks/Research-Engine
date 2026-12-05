# VA519 — CB1 kaynakça çeşitlendi (208. tur); matris v455

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-24 alt-ajan raporu yeniden doğrulandı; anhedonia null'u ve yağ karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA518-kanonik-v443.csv'den sıfırdan hesaplandı. CB1 68-kaynak katmanındaydı. K13: scratch/k13-va519.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39296275 (2024, ACS Pharmacol)** | RTI-348 | MASH düzeldi, anhedonia **yok**. |
| **40660358 (2025, J Cannabis Res)** | Kenevir yağları | CB1 normale döndü. |
| **40707031 (2025, AJP Lung)** | INV-202 | Kilo ve hava yolu düzeldi. |

Sonuç: farklı kaynak **68 → 71**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd727c32bffeIMaGD6eF7EkokB) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz/DNL** köprüsü yalnızca 40660358'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Antagonistler ve kanabinoid yağlar deneyseldir, öneri değil; hepatic CB1 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA518 | VA519 |
|---|---|---|
| Kenar | 4662 | **4673** (+11) |
| Düğüm | 1536 | **1539** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
352 uygulamanın ardından rule 7, CB1'i 'merkezi iştah blokajı' anlatısından çıkarıyor: periferik nötr antagoniste anhedonia yok, sükroz CB1'i artırıyor ve yağ bileşimi sonucu değiştiriyor.

## 9. VA44 → VA519 zinciri
VA44–VA518 → **VA519: CB1 kaynağa çıkarıldı; 68-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va519.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
