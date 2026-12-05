# VA542 — CVO kaynakça çeşitlendi (231. tur); matris v478

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-28 alt-ajan raporu yeniden doğrulandı; insülin alımı değişmeden obezite ve zıt elektrofizyoloji ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA541-kanonik-v466.csv'den sıfırdan hesaplandı. CVO 72-kaynak katmanındaydı. K13: scratch/k13-va542.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31172876 (2019, Physiol Genomics)** | SFO insülin R KO | Yeme aynı, yağ arttı. |
| **23481267 (2013, Neuroreport)** | SFO nöron | Hiper ve depol **zıt**. |
| **36598900 (2023, AJP Endo)** | Bariyer hasarı | Cross-fostering kısmen düzeltti. |

Sonuç: farklı kaynak **72 → 75**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6e1ebcfffeP6LI0s5hwp61yH) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **BBB/hipotalamus**, iki **iştah**, bir **tanycit** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Viral KO ve cross-fostering deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA541 | VA542 |
|---|---|---|
| Kenar | 4946 | **4964** (+18) |
| Düğüm | 1605 | **1608** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
375 uygulamanın ardından rule 7, CVO'yu 'kan kaynaklı sinyalin kapısı' anlatısından çıkarıyor: insülin reseptörü kaybı yeme değişmeden yağ biriktiriyor, aynı hormon SFO nöronlarını zıt yönlerde sürüyor ve emzirme anne obezitesinin bariyer hasarını kısmen geri alıyor.

## 9. VA44 → VA542 zinciri
VA44–VA541 → **VA542: CVO kaynağa çıkarıldı; 72-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va542.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
