# VA488 — CB1 kaynakça çeşitlendi (177. tur); matris v424

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-19 alt-ajan raporu yeniden doğrulandı; hücre kompartmanı karşı-yönü ve cAMP null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA487-kanonik-v412.csv'den sıfırdan hesaplandı. CB1 62-kaynak katmanındaydı. K13: scratch/k13-va488.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34499619 (2021, JCI)** | Karaciğer CB1 KO | NAFLD **değişmedi**. |
| **36093055 (2022, iScience)** | İmmün/nonimmün CB1 | Zıt obezite fenotipleri. |
| **37534180 (2023, iScience)** | CB1R + leptin STAT3 | cAMP aracı **değil**. |

Sonuç: farklı kaynak **62 → 65**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76a94b4ffe77x5rM7TV7RMG8) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**DNL**, **hipotalamus**, **leptin** ve **iştah** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Koşullu KO ve agonist deneyseldir, öneri değil; bağışıklık kompartmanı merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA487 | VA488 |
|---|---|---|
| Kenar | 4233 | **4249** (+16) |
| Düğüm | 1443 | **1446** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
321 uygulamanın ardından rule 7, CB1'i 'periferik blokaj faydalı' anlatısından çıkarıyor: karaciğer CB1 silmesi fayda vermiyor, aynı reseptör bağışıklık hücresinde obeziteyi artırıyor ve hipotalamusta leptini baskılıyor.

## 9. VA44 → VA488 zinciri
VA44–VA487 → **VA488: CB1 kaynağa çıkarıldı; 62-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va488.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
