# VA624 — ürik_asit kaynakça çeşitlendi (314. tur); matris v560

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-42 alt-ajan raporu yeniden doğrulandı; açlık null'u ve terapötik paradox ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA623-kanonik-v548.csv'den sıfırdan hesaplandı. ürik_asit 86-kaynak katmanındaydı. K13: scratch/k13-va624.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31614639 (2019, Biomolecules)** | Allopurinol | Akut fruktoz etkisi **önlendi**. |
| **32086945 (2020, Hepatology)** | Aldoz redüktaz | Endojen fruktoz + ürat arttı. |
| **43073554 (2026, Naunyn Arch)** | T2DM diyet/ilaç | Ürat **arttı**, glukoz düzeldi. |

Sonuç: farklı kaynak **86 → 89**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd64afaa3ffeh8c5FYFAKV3qZf) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz**, **DNL**, **KHK**, **endojen fruktoz yolu** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/insan).

## 6. Dürüst kısıt
İlaç ve diyet deneyseldir, öneri değil; oksidatif stres iltihap kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA623 | VA624 |
|---|---|---|
| Kenar | 5913 | **5927** (+14) |
| Düğüm | 1851 | **1854** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
458 uygulamanın ardından rule 7, ürik_asit'i 'tek yönlü risksiz metabolit' anlatısından çıkarıyor: açlıkta fark yokken akut yük üretiliyor, içsel fruktoz yolu üratı besliyor ve diyabet tedavileri glukozu düzeltirken üratı yükseltiyor.

## 9. VA44 → VA624 zinciri
VA44–VA623 → **VA624: ürik_asit kaynağa çıkarıldı; 86-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va624.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
