# VA514 — RS_fMRI kaynakça çeşitlendi (203. tur); matris v450

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-23 alt-ajan raporu yeniden doğrulandı; leptin ters-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA513-kanonik-v438.csv'den sıfırdan hesaplandı. RS_fMRI 67-kaynak katmanındaydı. K13: scratch/k13-va514.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39958650 (2025, J Cell Neurosci)** | ABCD çocuklar | BMI/BP aracılık. |
| **41685355 (2026, Front Neurosci)** | T2DM ağ dinamiği | BF-DMN bağlantısı azaldı. |
| **43004566 (2026, J Child Psychol)** | Anoreksi | Bellek恢复 sonrası FC düştü, leptin ters. |

Sonuç: farklı kaynak **67 → 70**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7341515ffe8CDic02CApfPGe) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Yalnızca 43004566 için **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve aracılık analizleri nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA513 | VA514 |
|---|---|---|
| Kenar | 4598 | **4606** (+8) |
| Düğüm | 1521 | **1524** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
347 uygulamanın ardından rule 7, RS_fMRI'i 'sabit hastalık imzası' anlatısından çıkarıyor: bağlantı sosyoekonomik etkiyi aracılıyor, T2DM ağ dinamiğini değiştiriyor ve anorekside kilo geri kazanımı yükselmiş bağlantıyı leptinle ters yönde düşürüyor.

## 9. VA44 → VA514 zinciri
VA44–VA513 → **VA514: RS_fMRI kaynağa çıkarıldı; 67-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va514.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
