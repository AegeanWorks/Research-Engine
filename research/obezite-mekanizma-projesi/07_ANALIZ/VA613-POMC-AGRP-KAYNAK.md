# VA613 — POMC-AgRP kaynakça çeşitlendi (301. tur); matris v549

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-40 alt-ajan raporu yeniden doğrulandı; üç karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA612-kanonik-v537.csv'den sıfırdan hesaplandı. POMC-AgRP 84-kaynak katmanındaydı. K13: scratch/k13-va613.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41705339 (2026, Hypertension)** | Anjiyotensin | Obez farede POMC **yanıt vermedi**. |
| **41872137 (2026, Transl Psychiatry)** | AgRP ablasyonu | Koruma **kalktı**. |
| **41986358 (2026, Nat Commun)** | m6A okuyucular | Zıt obezite sonuçları. |

Sonuç: farklı kaynak **84 → 87**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd663acc8ffe4OpyMbsWp0zYGm) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** ve iki **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Genetik ve peptit müdahaleleri deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA612 | VA613 |
|---|---|---|
| Kenar | 5787 | **5797** (+10) |
| Düğüm | 1818 | **1821** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
447 uygulamanın ardından rule 7, POMC-AgRP'yi 'sabit iştah devresi' anlatısından çıkarıyor: aynı peptit obezitede sessizleşiyor, AgRP yokluğu yağ transplantının korumasını siliyor ve m6A okuyucuları aynı nöron tipinde zıt sonuçlar veriyor.

## 9. VA44 → VA613 zinciri
VA44–VA612 → **VA613: POMC-AgRP kaynağa çıkarıldı; 84-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va613.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
