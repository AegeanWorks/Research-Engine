# VA503 — fMRI_food_cue kaynakça çeşitlendi (192. tur); matris v439

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-22 alt-ajan raporu yeniden doğrulandı; insulin direnci null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA502-kanonik-v427.csv'den sıfırdan hesaplandı. fMRI_food_cue 64-kaynak katmanındaydı. K13: scratch/k13-va503.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **24583185 (2014, Brain Res)** | PCOS + glukoz | İnsülin direncinde baskı **yok**. |
| **17986612 (2007, PNAS)** | Leptin eksikliği | Leptin yanıtı devreyi değiştirdi. |
| **23555620 (2013, PLoS One)** | Leptin + hipotalamus | Bağlantı içsel duyuma kaydı. |

Sonuç: farklı kaynak **64 → 67**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7417b93ffeUp6NTR8C1Y3yDI) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, iki **leptin**, bir **hipotalamus/RS-fMRI** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Küçük örneklemler ve kesitsel fMRI nedensellik kurmaz; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA502 | VA503 |
|---|---|---|
| Kenar | 4446 | **4459** (+13) |
| Düğüm | 1488 | **1491** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
336 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede artan ödül yanıtı' anlatısından çıkarıyor: insülin direnci glukozun baskılayıcı etkisini ortadan kaldırıyor, leptin eksikliğinde devre değişiyor ve leptin yenilemesi hipotalamik bağlantıyı içsel duyuma kaydırıyor.

## 9. VA44 → VA503 zinciri
VA44–VA502 → **VA503: fMRI_food_cue kaynağa çıkarıldı; 65-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va503.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
