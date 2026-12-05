# VA593 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (283. tur); matris v529

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-37 alt-ajan raporu yeniden doğrulandı; fruktoz özgül MRS olmadığı açıkça kaydedildi.

## 1. Denetim ve hedef seçimi
Denetim VA592-kanonik-v517.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 81-kaynak katmanındaydı. K13: scratch/k13-va593.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39084155 (2024, Clin Neurophysiol)** | T1D MRS | NAA azaldı, fruktoz **yok**. |
| **22822230 (2012, Psychosom Med)** | BMI + mI | Osmolit bilişle bağlandı. |
| **37058464 (2023, Diabetes)** | Ağrılı DPN | Kortikal enerji tüketimi arttı. |

Sonuç: farklı kaynak **81 → 84**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd68810a4ffeCfgalP2Ym8somk) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen PET/CBF/fruktoz köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Endojen beyin fruktozu hiçbir kayıtta ölçülmedi; MRS sinyali başka metabolitlerindir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA592 | VA593 |
|---|---|---|
| Kenar | 5552 | **5561** (+9) |
| Düğüm | 1758 | **1761** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
427 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ adının yanıltıcılığını bir kez daha gösteriyor: üç insan kohortunda sinyal diabetes nöropatisini, BMI'yi ve ağrıyı izliyor, fruktoz hiç görünmüyor.

## 9. VA44 → VA593 zinciri
VA44–VA592 → **VA593: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 81-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va593.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
