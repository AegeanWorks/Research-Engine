# VA569 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (257. tur); matris v505

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-33 alt-ajan raporu yeniden doğrulandı; fruktozin yalnızca dışsal FBP olarak görüldüğü açıkça belirtildi.

## 1. Denetim ve hedef seçimi
Denetim VA568-kanonik-v493.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 78-kaynak katmanındaydı. K13: scratch/k13-va569.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **9477067 (1998, Anesthesiology)** | FBP + NMR | ATP korundu, pH **düzelmedi**. |
| **36628927 (2023, NMR Biomed)** | Bariyatrik MRS | Kolin ve mio-inozitol düştü. |
| **27125544 (2016, Neurochem Int)** | HFD + MRS | Biyoenerjetik değişti, fruktoz **yok**. |

Sonuç: farklı kaynak **78 → 81**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b107cfffegq4YcirhnKJErR) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz** köprüsü yalnızca 9477067'de ve dışsal FBP düzeyminde.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (pH null), Ö3 TUTTU, Ö4 TUTTU (sıçan/insan).

## 6. Dürüst kısıt
Endojen beyin fruktozu hiç ölçülmedi; FBP dışsal bileşiktir, diyet fruktozu kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA568 | VA569 |
|---|---|---|
| Kenar | 5265 | **5277** (+12) |
| Düğüm | 1686 | **1689** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
403 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ adının ne kadar yanıltıcı olduğunu gösteriyor: fruktoz sinyali yalnızca dışsal bir bileşiğin metabolitinde, diğer iki kayıtta ise hiç fruktoz ölçülmeden kolin ve enerji metabolitleri izleniyor.

## 9. VA44 → VA569 zinciri
VA44–VA568 → **VA569: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 78-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va569.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
