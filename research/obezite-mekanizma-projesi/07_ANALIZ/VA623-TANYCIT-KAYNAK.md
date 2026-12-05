# VA623 — tanycit kaynakça çeşitlendi (313. tur); matris v559

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-42 alt-ajan raporu yeniden doğrulandı; reseptör bağımsız taşıma karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA622-kanonik-v547.csv'den sıfırdan hesaplandı. tanycit 86-kaynak katmanındaydı. K13: scratch/k13-va623.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **27036089 (2016, J Chem Neuroanat)** | GLUT5 | Fruktoz taşıyıcısı tanycit uzantılarında. |
| **38728240 (2024, Endocrinology)** | GH | Taşıma reseptörden **bağımsız**. |
| **41060812 (2025, Physiol Genomics)** | Yer sincabı | Tanycit transkriptomu değişti. |

Sonuç: farklı kaynak **86 → 89**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd64b1e64ffeoKcs0rtYn2KPPw) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **CVO**, bir **BBB/astrosit** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/sincap).

## 6. Dürüst kısıt
İmmunohistoloji ve transkriptom deneyseldir, öneri değil; GLUT5 varlığı fruktoz akışı kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA622 | VA623 |
|---|---|---|
| Kenar | 5897 | **5913** (+16) |
| Düğüm | 1848 | **1851** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
457 uygulamanın ardından rule 7, tanycit'i 'leptin taşıyıcısı' anlatısından çıkarıyor: fruktoz taşıyıcısı uzantılarda görünüyor, büyüme hormonu reseptör olmadan geçiyor ve kış uykusunda gen ifadesi yeniden şekilleniyor.

## 9. VA44 → VA623 zinciri
VA44–VA622 → **VA623: tanycit kaynağa çıkarıldı; 86-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va623.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
