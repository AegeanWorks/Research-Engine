# VA625 — CB1 kaynakça çeşitlendi (316. tur); matris v561

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-42 alt-ajan raporu yeniden doğrulandı; kilo/glukoz ayrışması ve reseptör null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA624-kanonik-v549.csv'den sıfırdan hesaplandı. CB1 87-kaynak katmanındaydı. K13: scratch/k13-va625.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37941317 (2024, Diabetes Obes Metab)** | INV-202 | Kilo azaldı, OGTT **null**. |
| **38430210 (2024, Mol Nutr Food Res)** | DHA | Reseptör ve DNL baskılandı. |
| **40284208 (2025, Nutrients)** | Anne sütü | Ligandlar arttı, reseptör **ölçülmedi**. |

Sonuç: farklı kaynak **87 → 90**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd64add6fffeR6PswNNj0i4W3A) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**DNL** köprüsü yalnızca 38430210'da.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
İlaç ve takviye deneyseldir, öneri değil; dolaşımdaki ligand merkezi CB1 kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA624 | VA625 |
|---|---|---|
| Kenar | 5927 | **5936** (+9) |
| Düğüm | 1854 | **1857** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
459 uygulamanın ardından rule 7, CB1'i 'kilo ve glukozu birlikte iyileştiren hedef' anlatısından çıkarıyor: inversely agonist yalnızca kiloyu düşürüyor, DHA reseptörü ve lipogenezi birlikte baskılıyor ve süt ligandları reseptör ölçülmeden obeziteyi izliyor.

## 9. VA44 → VA625 zinciri
VA44–VA624 → **VA625: CB1 kaynağa çıkarıldı; 87-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va625.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
