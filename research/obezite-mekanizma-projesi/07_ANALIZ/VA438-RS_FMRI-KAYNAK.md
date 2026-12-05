# VA438 — RS_fMRI kaynakça çeşitlendi (127. tur); matris v374

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-11 alt-ajan raporu yeniden doğrulandı; BMI karşı-yönü ve diyabet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA437-kanonik-v362.csv'den sıfırdan hesaplandı. 51-kaynak katmanında **RS_fMRI** kaldı (son doğrudan VA419, 48→51). K13: scratch/k13-va438.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31796869 (2020, Int J Obes)** | 105 insan, BMI + hipotalamik rsFC | BMI motive devreyi güçlendiriyor, kontrolü zayıflatıyor. |
| **24965310 (2014, AJCN)** | Obez kadın, aç/tok | Tokluk baskılaması obezde yok; NGT/T2DM **fark yok**. |
| **41520930 (2026, Magn Reson Imaging)** | 7T, glukoz infüzyonu | Prefrontal sinyal gücü doğrudan değişti. |

Sonuç: farklı kaynak **51 → 54**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7e9fe16ffeO1W2la0rUhIl3g) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/yedek adaylar elendi.

## 4. Kopru ve sınırlar
İki **hipotalamus**, iki **iştah** köprüsü; glukoz infüzyonunda CBF/iştah ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan rs-fMRI).

## 6. Dürüst kısıt
Kesitsel BMI korelasyonları nedensellik kurmaz; glukoz infüzyonu deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA437 | VA438 |
|---|---|---|
| Kenar | 3517 | **3529** (+12) |
| Düğüm | 1293 | **1296** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
271 uygulamanın ardından rule 7, RS_fMRI'i 'obezitede tek yönlü bağlantı kaybı' anlatısından çıkarıyor: BMI motive ve kontrol devrelerini zıt yönde etkiliyor, tokluk yanıtı obezitede kayboluyor ve glukoz doğrudan sinyal gücünü değiştiriyor.

## 9. VA44 → VA438 zinciri
VA44–VA437 → **VA438: RS_fMRI 51→54 kaynağa çıkarıldı; 51-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va438_rsfmri_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
