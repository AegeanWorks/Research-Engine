# VA599 — KHK kaynakça çeşitlendi (287. tur); matris v535

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-38 alt-ajan raporu yeniden doğrulandı; yapısal ve ilaç null'ları açıkça MEASUREMENT_ABSENT olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA598-kanonik-v523.csv'den sıfırdan hesaplandı. KHK 82-kaynak katmanındaki son düğümdi. K13: scratch/k13-va599.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39954938 (2025, J Mol Cell Cardiol)** | Meyve sineği | KHK KD kardiyak hasarı geri çevirdi. |
| **41070915 (2025, Acta Cryst F)** | KHK-A kristal | Yapı korundu, metabolik **null**. |
| **42320803 (2026, Reprod Toxicol)** | PF-06835919 | Etki KHK'ye **atfedilmedi**. |

Sonuç: farklı kaynak **82 → 85**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd67ddd40ffeGRzWkzGghPNAY7) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz** köprüsü; üçüncü kayıtta desteklenen köprü yok.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sinek/fare/sıçan).

## 6. Dürüst kısıt
Kristal yapı ve toksikoloji deneyseldir, öneri değil; KHK'ye atfedilmeyen etki mekanizma kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA598 | VA599 |
|---|---|---|
| Kenar | 5625 | **5635** (+10) |
| Düğüm | 1776 | **1779** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
433 uygulamanın ardından rule 7, KHK'i 'ölçülebilir bir hedef' anlatısından çıkarıyor: kalpte genetik olarak zorunlu, kristalografide yalnızca yapısal ve bir ilacın yan etkisinde ise nedensel olmaktan çıkarılıyor.

## 9. VA44 → VA599 zinciri
VA44–VA598 → **VA599: KHK kaynağa çıkarıldı; 82-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va599.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
