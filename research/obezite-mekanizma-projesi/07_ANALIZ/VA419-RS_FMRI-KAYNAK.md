# VA419 — RS_fMRI kaynakça çeşitlendi (108. tur); matris v355

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-8 alt-ajan raporu yeniden doğrulandı; istirahat/görev ters-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA418-kanonik-v343.csv'den sıfırdan hesaplandı. 48-kaynak katmanında **RS_fMRI** vardı (son doğrudan VA404, 46→48). K13: scratch/k13-va419.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41532333 (2026, Diabetes Obes Metab)** | 83 obez + 40 kontrol, dinamik FC | Obezitede esneklik azaldı, yeme davranışı ile ilişkili. |
| **42170361 (2026, Metabolism Open)** | HFHSD sıçan, ALFF | Obez vs dirençli: arka beyin–retrosplenial devre. |
| **32267660 (2020, Psychosomatic Medicine)** | İstirahat + gıda-cue FC | BMI ile FC işareti istirahat/görevde ters döndü. |

Sonuç: farklı kaynak **48 → 51**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd816167dffegoUlhuPzB5xvXB) EPMC core taraması; üç PMID yeniden doğrulandı (42170361 üç HTTP 503 sonrası). Önbaskı/derleme/EEG/görev-PPI adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah** köprüsü, bir **fMRI_food_cue** köprüsü; hipotalamus/CBF ölçülmedi (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (ters-yön), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan rs-fMRI).

## 6. Dürüst kısıt
Dinamik FC korelasyoneldir; nedensellik ve merkezi fruktoz iddiası kurulmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA418 | VA419 |
|---|---|---|
| Kenar | 3268 | **3279** (+11) |
| Düğüm | 1236 | **1239** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
252 uygulamanın ardından rule 7, RS_fMRI'i 'obezitede sabit bir bağlantı imzası' anlatısından çıkarıyor: bağlantı durumları zamanla değişiyor, dirençli fenotip ayrışıyor ve aynı BMI istirahatte zayıf, uyarıda güçlü bağlantı veriyor.

## 9. VA44 → VA419 zinciri
VA44–VA418 → **VA419: RS_fMRI 48→51 kaynağa çıkarıldı; 48-kaynak katmanında yalnızca bagirsak_beyin_ekseni kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va419_rsfmri_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
