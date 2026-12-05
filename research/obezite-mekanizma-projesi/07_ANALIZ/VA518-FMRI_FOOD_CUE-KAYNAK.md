# VA518 — fMRI_food_cue kaynakça çeşitlendi (207. tur); matris v454

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-24 alt-ajan raporu yeniden doğrulandı; leptin null'u ve BOLD null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA517-kanonik-v442.csv'den sıfırdan hesaplandı. fMRI_food_cue 67-kaynak katmanındaydı. K13: scratch/k13-va518.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34581796 (2021, JAMA Netw Open)** | Sucraloz vs sükroz | Obezitede yanıt arttı, leptin aynı. |
| **33738669 (2021, Brain Imaging Behav)** | Anne BMI | Çocuk yanıtı azaldı, baba null. |
| **37916843 (2024, Nurs Res)** | Davranışsal zayıflama | Yeme değişti, BOLD **aynı**. |

Sonuç: farklı kaynak **67 → 70**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7280218ffeXVt5L16Rwl1F3X) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Küçük örneklem ve kesitsel fMRI nedensellik kurmaz; tatlandırıcı deneyseldir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA517 | VA518 |
|---|---|---|
| Kenar | 4650 | **4662** (+12) |
| Düğüm | 1533 | **1536** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
351 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede her zaman yüksek tepki' anlatısından çıkarıyor: sucraloz etkisi obeziteye bağlı, anne BMI ters yönde ilişkili ve davranışsal zayıflama iştahı BOLD olmadan değiştiriyor.

## 9. VA44 → VA518 zinciri
VA44–VA517 → **VA518: fMRI_food_cue kaynağa çıkarıldı; 67-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va518.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
