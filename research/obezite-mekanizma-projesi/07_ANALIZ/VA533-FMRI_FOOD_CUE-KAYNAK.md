# VA533 — fMRI_food_cue kaynakça çeşitlendi (222. tur); matris v469

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-27 alt-ajan raporu yeniden doğrulandı; ters-yön ve insülin null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA532-kanonik-v457.csv'den sıfırdan hesaplandı. fMRI_food_cue 70-kaynak katmanındaydı. K13: scratch/k13-va533.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29381374 (2018, AJP Endo)** | Obezite + hiperglisemi | Normal yanıt ters döndü. |
| **27569684 (2016, Int J Obes)** | İnsülin infüzyonu | İpucu yanıtı **azalmadı**. |
| **30388597 (2019, Psychoneuroendocrinology)** | Tüp mide | Ghrelin ve DLPFC azaldı. |

Sonuç: farklı kaynak **70 → 73**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6f0ceb7ffeEf3afyyjiB3mdP) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, iki **hipotalamus**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Klamp ve cerrahi deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA532 | VA533 |
|---|---|---|
| Kenar | 4831 | **4844** (+13) |
| Düğüm | 1578 | **1581** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
366 uygulamanın ardından rule 7, gıda-cue fMRI'i 'insülin ve glukoz iştahı baskılar' anlatısından çıkarıyor: obezitede hiperglisemi yanıtı artırıyor, insülin baskılamıyor ve bariyatrik cerrahi ghrelinle birlikte sinyali düşürüyor.

## 9. VA44 → VA533 zinciri
VA44–VA532 → **VA533: fMRI_food_cue kaynağa çıkarıldı; 70-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va533.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
