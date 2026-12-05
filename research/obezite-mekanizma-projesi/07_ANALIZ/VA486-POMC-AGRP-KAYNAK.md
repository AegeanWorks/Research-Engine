# VA486 — POMC-AgRP kaynakça çeşitlendi (175. tur); matris v422

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-19 alt-ajan raporu yeniden doğrulandı; karşıregülatör ve yeme null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA485-kanonik-v410.csv'den sıfırdan hesaplandı. POMC-AgRP 61-kaynak katmanındaydı. K13: scratch/k13-va486.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42875018 (2026, J Neuroendocrinol)** | CSF melanokortin | Kilo kaybına karşı yanıt. |
| **41679434 (2026, Mol Metab)** | AgRP FGFR1 KO | Obezite kötüleşti. |
| **43102938 (2026, Sci Adv)** | Kiss1/MC4R | Termogenez, yeme **aynı**. |

Sonuç: farklı kaynak **61 → 64**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76afcdbffeeGDzGgxtm4B0Ou) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/iştah**, iki **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Cerrahi ve genetik müdahaleler deneyseldir, öneri değil; CSF peptitleri nöron kaydı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA485 | VA486 |
|---|---|---|
| Kenar | 4203 | **4221** (+18) |
| Düğüm | 1437 | **1440** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
319 uygulamanın ardından rule 7, POMC-AgRP'yi 'zayıflatan devre' anlatısından çıkarıyor: kilo kaybı karşıregülatör sinyal yaratıyor, AgRP intrinsik aktivitesi obeziteyi artırıyor ve termogenez yeme olmadan çalışıyor.

## 9. VA44 → VA486 zinciri
VA44–VA485 → **VA486: POMC-AgRP kaynağa çıkarıldı; 61-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va486.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
