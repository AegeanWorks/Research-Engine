# VA628 — POMC-AgRP kaynakça çeşitlendi (319. tur); matris v564

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-42 alt-ajan raporu yeniden doğrulandı; POMC ölçülmeyen kayıtlar null olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA627-kanonik-v552.csv'den sıfırdan hesaplandı. POMC-AgRP 87-kaynak katmanındaydı. K13: scratch/k13-va628.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35902915 (2022, Cell Biosci)** | Açlık CRF | POMC **etkisiz**, AgRP etkili. |
| **41671341 (2026, Sci Transl Med)** | TUB varyantı | Leptin yanıtı köreldi. |
| **38224492 (2024, Cell Rep)** | Sukroz | AgRP susturulması **zayıfladı**. |

Sonuç: farklı kaynak **87 → 90**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd64a86f9ffeQJDjiLe6pMwzUe) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **hipotalamus/leptin**, iki **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik ve diyet modelleri deneyseldir, öneri değil; POMC ölçülmeyen kayıtlarda AgRP kanıtı genelleştirilmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA627 | VA628 |
|---|---|---|
| Kenar | 5963 | **5976** (+13) |
| Düğüm | 1863 | **1866** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
462 uygulamanın ardından rule 7, POMC-AgRP'yi 'POMC tokluk, AgRP açlık' anlatısından çıkarıyor: açlık stresini AgRP yönetiyor, insan TUB varyantı leptini köreltiyor ve sukroz AgRP'nin doygunluk sinyalini zayıflatıyor.

## 9. VA44 → VA628 zinciri
VA44–VA627 → **VA628: POMC-AgRP kaynağa çıkarıldı; 87-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va628.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
