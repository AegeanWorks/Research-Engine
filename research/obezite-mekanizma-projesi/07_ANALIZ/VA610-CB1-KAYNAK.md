# VA610 — CB1 kaynakça çeşitlendi (298. tur); matris v546

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-39 alt-ajan raporu yeniden doğrulandı; cinsiyet ayrışması ve reseptör/ligand karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA609-kanonik-v534.csv'den sıfırdan hesaplandı. CB1 84-kaynak katmanındaydı. K13: scratch/k13-va610.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38727803 (2024, Eur J Nutr)** | Balık yağı | CB1 her iki cinsiyette düştü, TG **yalnız dişide**. |
| **41022293 (2025, Brain Behav Immun)** | Endotoksemi | CB1 arttı, ligandlar **azaldı**. |
| **40998023 (2025, Biochem Pharmacol)** | GLP-1 + CB1 | Fruktozlu MAFLD geriledi. |

Sonuç: farklı kaynak **84 → 87**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66ebddeffeXbnj5InXsa1k7x) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL**, bir **fruktoz**, bir **bağırsak-beyin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan).

## 6. Dürüst kısıt
Diyet ve ilaç deneyseldir, öneri değil; periferik CB1 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA609 | VA610 |
|---|---|---|
| Kenar | 5756 | **5767** (+11) |
| Düğüm | 1809 | **1812** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
444 uygulamanın ardından rule 7, CB1'i 'tek bir yöne sahip reseptör' anlatısından çıkarıyor: balık yağı CB1'i indiriyor ama yağı yalnızca dişide azaltıyor, endotoksemi reseptörü artırıp ligandları düşürüyor ve periferik blokaj fruktozlu karaciğer hastalığında GLP-1 ile çalışıyor.

## 9. VA44 → VA610 zinciri
VA44–VA609 → **VA610: CB1 kaynağa çıkarıldı; 84-kaynak katmanında 7 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va610.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
