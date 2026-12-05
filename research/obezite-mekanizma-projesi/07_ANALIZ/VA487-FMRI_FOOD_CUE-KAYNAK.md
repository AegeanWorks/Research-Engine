# VA487 — fMRI_food_cue kaynakça çeşitlendi (176. tur); matris v423

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-19 alt-ajan raporu yeniden doğrulandı; karşı-yön ve ghrelin null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA486-kanonik-v411.csv'den sıfırdan hesaplandı. fMRI_food_cue 61-kaynak katmanındaydı. K13: scratch/k13-va487.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33491312 (2021, Obesity)** | Glukoz + gıda ipucu | Obezitede hipokampal yanıt ters. |
| **30559151 (2019, J Neurosci)** | Uykusuzluk | Amigdala-hipotalamus arttı, ghrelin ilişkisiz. |
| **22461323 (2013, Hum Brain Mapp)** | OGTT + insulin | İnsülin ipucu yanıtını bastırdı. |

Sonuç: farklı kaynak **61 → 64**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76aca93ffeblA9J9s6xA2No7) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Korelasyonel fMRI ve kesitsel tasarım nedensellik kurmaz; fruktoz/leptin ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA486 | VA487 |
|---|---|---|
| Kenar | 4221 | **4233** (+12) |
| Düğüm | 1440 | **1443** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
320 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede hipotalamik sinyal azalır' basitleştirmesinden çıkarıyor: hipokampal yön BMI ile ters değişiyor, uykusuzluk hormondan bağımsız devre kullanıyor ve insulin uyarıyı baskılıyor.

## 9. VA44 → VA487 zinciri
VA44–VA486 → **VA487: fMRI_food_cue kaynağa çıkarıldı; 61-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va487.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
