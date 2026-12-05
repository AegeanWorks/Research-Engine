# VA516 — POMC-AgRP kaynakça çeşitlendi (205. tur); matris v452

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-24 alt-ajan raporu yeniden doğrulandı; paradoks ve yeme null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA515-kanonik-v440.csv'den sıfırdan hesaplandı. POMC-AgRP 67-kaynak katmanındaydı. K13: scratch/k13-va516.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42277019 (2026, Nat Commun)** | POMC PKA | Obez AMA glukoz iyileşti. |
| **42953340 (2026, Phenomics)** | GPR45 KO | Yağ arttı, yeme **aynı**. |
| **41270338 (2026, Nutrition)** | Chia + HFHF | POMC arttı, leptin azaldı. |

Sonuç: farklı kaynak **67 → 70**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7289b6fffetfRCGUuAR2Tc8e) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **leptin**, bir **bagirsak_beyin_ekseni**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Genetik KO ve diyet deneyseldir, öneri değil; mRNA merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA515 | VA516 |
|---|---|---|
| Kenar | 4617 | **4635** (+18) |
| Düğüm | 1527 | **1530** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
349 uygulamanın ardından rule 7, POMC-AgRP'yi 'iştahı belirleyen devre' anlatısından çıkarıyor: POMC PKA bağırsak glukozunu yönetiyor, GPR45 kiloyu yeme olmadan etkiliyor ve fruktoz diyetinde POMC ile leptin zıt yönlü değişiyor.

## 9. VA44 → VA516 zinciri
VA44–VA515 → **VA516: POMC-AgRP kaynağa çıkarıldı; 67-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va516.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
