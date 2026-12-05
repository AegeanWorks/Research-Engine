# VA404 — bağırsak-beyin ekseni kaynakça çeşitlendi (93. tur); matris v340

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-4 raporu yeniden doğrulandı; üç null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA402-kanonik-v327.csv'den sıfırdan hesaplandı. 45-kaynak katmanında **bağırsak-beyin ekseni** vardı (son köprü VA397, 44→45). K13: scratch/k13-va404.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42255680** (2026, Food Sci Nutr) | HFD fare + HAS | GLP-1/PYY arttı, NPY/AgRP↓ POMC↑; vagus/bariyer ölçülmedi. |
| **43082237** (2026, Sci Rep) | SG vs klip gastroplasti | Benzer kilo; sadece SG NPY/AgRP baskıladı, GP'de **yok**. |
| **41928384** (2026, Gut Microbes) | Çocuk FMT + HFFr | Obezite arttı; iştah/vagus/beyin ölçümü **yok**. |

Sonuç: farklı kaynak **45 → 48**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd84478f7ffea9sWf4qoGqne54) EPMC core taraması; üç PMID yeniden doğrulandı. 42269609 zaten grafikte; zayıf/protokol adaylar elendi.

## 4. Kopru ve sınırlar
İki **iştah/POMC-AgRP**, bir **fruktoz** köprüsü; vagal/bariyer/beyin ölçümleri yok (MEASUREMENT_ABSENT), beşli açık (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (GP null'u ve ölçüm null'ları), Ö3 TUTTU, Ö4 TUTTU (fare cerrahi/FMT).

## 6. Dürüst kısıt
Bileşik ve cerrahi müdahaleler deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v340
| Ölçü | VA405 | VA404 |
|---|---|---|
| Kenar | 3062 | **3079** (+17) |
| Düğüm | 1191 | **1194** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
237 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'mikrobiyota her zaman faydalı' anlatısından çıkarıyor: bitkisel bileşik sindirim ve merkezi iştah genlerini değiştiriyor, kısıtlayıcı cerrahi nöroendokrin faydayı kaçırıyor ve çocuk mikrobiyotası fruktozlu obeziteyi artırıyor.

## 9. VA44 → VA404 zinciri
VA44–VA405 → **VA404: bağırsak-beyin ekseni 45→48 kaynağa çıkarıldı; 3079 kenar/1194 düğüm; matris v340**; 45-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va404_bagirsak_beyin_ekseni_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
