# VA641 — CB1 kaynakça çeşitlendi (332. tur); matris v577

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-45 alt-ajan raporu yeniden doğrulandı; iki null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA640-kanonik-v565.csv'den sıfırdan hesaplandı. CB1 90-kaynak katmanındaydı. K13: scratch/k13-va641.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36293486 (2022, IJMS)** | Katekolaminerjik CB1 KO | Obeziteye karşı koruma. |
| **39216835 (2024, Toxicol Appl Pharmacol)** | AM6545 | Metabolik belirteçler **null**. |
| **41866124 (2026, Kidney Int)** | Monlunabant | Birincil sonuç **null**. |

Sonuç: farklı kaynak **90 → 93**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd5465975ffe8o3WWEZrceAAti) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** köprüsü yalnızca 36293486'da.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik KO ve ilaç deneyseldir, öneri değil; endojen endokannabinoid ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA640 | VA641 |
|---|---|---|
| Kenar | 6127 | **6136** (+9) |
| Düğüm | 1902 | **1905** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
475 uygulamanın ardından rule 7, CB1'i 'her bağlamda etkili obezite hedefi' anlatısından çıkarıyor: nöron alt tipine göre koruma değişiyor, periferik antagonist sinyali değiştirip metabolizmayı değiştirmiyor ve klinik faz 2 çalışması başarısız oluyor.

## 9. VA44 → VA641 zinciri
VA44–VA640 → **VA641: CB1 kaynağa çıkarıldı; 90-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va641.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
