# VA620 — NG2_glia kaynakça çeşitlendi (311. tur); matris v556

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-41 alt-ajan raporu yeniden doğrulandı; NG2 ölçülmeyen kayıtlar null olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA619-kanonik-v544.csv'den sıfırdan hesaplandı. NG2_glia 86-kaynak katmanındaydı. K13: scratch/k13-va620.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38773070 (2024, Cell Death Dis)** | Seipin KO | Lipid bozuldu, OPC farkı **azaldı**. |
| **39243989 (2025, Brain Behav Immun)** | TNFR2 KO | Köpüksü mikroglia arttı, rol **yanlışlandı**. |
| **40061215 (2025, Obstet Gynecol Res)** | Anne obezitesi | MBP düştü, Nkx2.2 **aynı**. |

Sonuç: farklı kaynak **86 → 89**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd65a196cffeOYiowa2l7DxKWF) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**DNL** ve **mikroglia/iltihap** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik KO ve doku çalışması deneyseldir, öneri değil; sphingolipid akışı DNL ile aynı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA619 | VA620 |
|---|---|---|
| Kenar | 5867 | **5879** (+12) |
| Düğüm | 1839 | **1842** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
454 uygulamanın ardından rule 7, NG2_glia'yı 'sayıyla ölçülen öncü hücre' anlatısından çıkarıyor: lipid geni farklılaşmayı bozuyor, TNFR2 beklenen rolü oynamıyor ve insan fetal dokusunda olgun işaretler düşerken öncü havuzu korunuyor.

## 9. VA44 → VA620 zinciri
VA44–VA619 → **VA620: NG2_glia kaynağa çıkarıldı; 86-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va620.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
