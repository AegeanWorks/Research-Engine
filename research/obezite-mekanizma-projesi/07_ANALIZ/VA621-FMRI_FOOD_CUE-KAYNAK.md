# VA621 — fMRI_food_cue kaynakça çeşitlendi (310. tur); matris v557

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-41 alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA620-kanonik-v545.csv'den sıfırdan hesaplandı. fMRI_food_cue 86-kaynak katmanındaydı. K13: scratch/k13-va621.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32541652 (2020, Nutr Diabetes)** | Sınıf III obezite | DLPFC arttı, insula **azaldı**. |
| **37345661 (2023, JCI Insight)** | Yağ kısıtı | Ödül yanıtı **baskılandı**. |
| **36235824 (2022, Nutrients)** | Stevia | Şekerli içecekler **null**. |

Sonuç: farklı kaynak **86 → 89**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd659d6f1ffeX6KuCI7X9hEyPD) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah** kısmi köprü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve küçük kohortlar, fruktoz ölçülmedi; kısıt diyeti deneyseldir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA620 | VA621 |
|---|---|---|
| Kenar | 5879 | **5888** (+9) |
| Düğüm | 1842 | **1845** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
455 uygulamanın ardından rule 7, gıda-cue fMRI'i 'daha fazla ödül sinyali' anlatısından çıkarıyor: aşırı obezitede DLPFC artarken insula düşüyor, yağ kısıtı ödülü baskılıyor ve tatlandırıcılar hiçbir fark yaratmıyor.

## 9. VA44 → VA621 zinciri
VA44–VA620 → **VA621: fMRI_food_cue kaynağa çıkarıldı; 86-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va621.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
