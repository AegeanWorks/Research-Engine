# VA637 — NG2_glia kaynakça çeşitlendi (328. tur); matris v573

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-44 alt-ajan raporu yeniden doğrulandı; NG2 ölçülmeyen kayıt null olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA636-kanonik-v561.csv'den sıfırdan hesaplandı. NG2_glia 89-kaynak katmanındaydı. K13: scratch/k13-va637.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39962079 (2025, Nat Commun)** | Diyabet + SGK1 | KD miyelini **geri getirdi**. |
| **42587127 (2026, EMBO Mol Med)** | Sfingomiyelin | Olgun hücre öncü programı **korudu**. |
| **39254564 (2025, Neural Regen Res)** | PLIN2 | Ferroptoz KD'si hasarı azalttı. |

Sonuç: farklı kaynak **89 → 92**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd635cd2fffeIfA7w2ZRwJh5uQ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**mikroglia/iltihap** köprüleri 42587127'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, öneri değil; inme modeli metabolik hastalık kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA636 | VA637 |
|---|---|---|
| Kenar | 6073 | **6085** (+12) |
| Düğüm | 1890 | **1893** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
471 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarımı' anlatısından çıkarıyor: diyette SGK1 hasarı sürdürüyor, lipid birikimi olgunlaşmayı durduruyor ve yağ damlası proteini hücre ölümünü yönetiyor.

## 9. VA44 → VA637 zinciri
VA44–VA636 → **VA637: NG2_glia kaynağa çıkarıldı; 89-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va637.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
