# VA615 — hipotalamik_gliosis kaynakça çeşitlendi (303. tur); matris v551

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-40 alt-ajan raporu yeniden doğrulandı; yaş/cinsiyet ve obezitesiz iltihap karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA614-kanonik-v539.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 84-kaynak katmanındaydı. K13: scratch/k13-va615.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29077836 (2018, Endocrinology)** | Neonatal aşırı beslenme | Gliosis sadece **yaşlı erkekte**. |
| **31954709 (2020, Horm Behav)** | Litter | GFAP leptini izledi. |
| **34045616 (2021, Sci Rep)** | Sukroz | İltihap var, obezite **yok**. |

Sonuç: farklı kaynak **84 → 87**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66361c5ffeVK3A5qdyjsUFQH) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **mikroglia/iltihap**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, öneri değil; TSPO/GFAP vekil ölçümlerdir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA614 | VA615 |
|---|---|---|
| Kenar | 5803 | **5822** (+19) |
| Düğüm | 1824 | **1827** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
449 uygulamanın ardından rule 7, hipotalamik gliosis'i 'obezitenin erken sonucu' anlatısından çıkarıyor: hasar yalnızca yaşlı erkeklerde görünüyor, leptin yüksekliğiyle eşleşiyor ve sukroz obezite olmadan da beyin iltihabı yaratabiliyor.

## 9. VA44 → VA615 zinciri
VA44–VA614 → **VA615: hipotalamik_gliosis kaynağa çıkarıldı; 84-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va615.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
