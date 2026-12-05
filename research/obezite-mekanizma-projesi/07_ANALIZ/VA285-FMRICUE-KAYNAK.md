# VA285 — Food-cue fMRI kaynakça çeşitlendi (4. tur); matris v221

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; genetik null, alışma dinamiği ve leptin/nikotin modülasyonu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA284-kanonik-v209.csv dosyasından sıfırdan hesaplandı. 25-kaynak katmanında **fMRI_food_cue** (33 kenar) ve hipotalamik_gliosis kaldı; hedef fMRI_food_cue seçildi (son doğrudan hedef VA262). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va285.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39385774** (2024, Front Nutr) | Çocuk n=151, food-commercial fMRI | **FTO** rs9939609 risk aleli sağ lateral hipotalamusta food-cue yanıtını artırdı; **MC4R ve PRS ilişkisizdi**. |
| **36875231** (2023, Front Hum Neurosci) | Obez/az kilolu n=49 | BOLD sinyali amigdal/NAc/DLPFC'de **alıştı**; hiçbir bölgede duyarlılaşma (sensitizasyon) bulunamadı. |
| **25060944** (2015, Addiction Biol) | n=18, nikotin/placebo crossover | Nikotin OGTT sonrası leptin/grelin'in vmPFC/amigdaladaki food-cue modülasyonunu artırdı; iştah 'appetizer' etkisini dolaylı değiştirdi. |

Sonuç: farklı kaynak **25 → 28**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `food cue+fMRI+obesity 2025-2026`, `food cue reactivity+fMRI+appetite`, `food cue+fMRI+no significant`, `food cue+fMRI+test-retest/reliability`.
- **39385774** MC4R ve PRS için null sonuç verdi → `MEASUREMENT_ABSENT`.
- **36875231** duyarlılaşma değil **alışma** buldu → `MEASUREMENT_ABSENT`.
- 40730315, 38237270, 37236384 derleme — elendi; 40806034, 40877587, 40101866 zaten grafikte.
- 33331960 (26 haftalık güvenilirlik) yöntem kanıtı olarak tarandı ancak 3-kaynak sınırı nedeniyle eklenmedi.

## 4. Kopru ve sınırlar

- **Gerçek hipotalamik ölçüm:** 39385774 food-cue fMRI'da **lateral hipotalamusu** doğrudan ölçtü → `mek:hipotalamus` köprüsü. Bu, kortikal ağırlıklı önceki turlarda nadir görülen bir merkezi ölçümdür.
- **Alışma dinamiği:** 36875231 ödül ve kontrol bölgelerinin zamanla duyarlılaşmadığını, aksine alıştığını gösterdi → 'food-cue yanıtı sabit artar' anlatısına karşı kayıt; `mek:istah_davranis` köprüsü.
- **Leptin köprüsü:** 25060944 leptin/grelin düzeylerini food-cue yanıtıyla birlikte ölçtü → `mek:leptin` ve `mek:istah_davranis` köprüleri; nikotin deneysel uygulamadır.
- **Beşli açık:** 39385774 hipotalamus+food-cue ölçtü ama leptin/fruktoz yok; 25060944 leptin ölçtü ama hipotalamus yok. Beş bileşen **tek kayıtta** birleşmedi; fruktoz hiçbirinde yok (K12e korundu).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (MC4R/PRS null; sensitizasyon yok) |
| Ö3 — beşli açık | **Tuttu** (bileşenler farklı kayıtlara dağıldı, birleşmedi) |
| Ö4 — kortikal/ödül ağ | **Kısmen tuttu** (39385774 istisna: lateral hipotalamus ölçüldü) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 3'ü zaten grafikte, 3'ü derleme, 1'i güvenilirlik sınırı nedeniyle eklenmedi |

## 6. Dürüst kısıt

İnsan çocuk/kohort/krossover çalışmaları; §A.4 korundu. Nikotin ve OGTT kaynaklarda deneysel uygulamalardır, öneri değil. 39385774 hipotalamik ölçümü doğrudandır ancak fruktoz içermez; merkezi fruktoz iddiası aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v221

| Ölçü | VA284 | VA285 |
|---|---|---|
| Kenar | 1645 | **1655** (+10) |
| Düğüm | 834 | **837** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 145073.5 > iştah 75997.8 > hipotalamus 61836.3 > leptin 39677.0 > POMC-AgRP 25890.1 > inflamasyon 25794.4.

## 8. AIKit iç-işleyiş bulgusu

118 uygulamanın ardından rule 7, food-cue fMRI için üç katmanı ayırıyor: genetik riskin lateral hipotalamik yanıta yansıması (MC4R/PRS null'uyla birlikte), ödül/kontrol devrelerinin zamanla alışması ve leptin/grelin sinyallerinin nikotinle güçlendirilmiş modülasyonu. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA285 zinciri

VA44–VA284 → **VA285: fMRI_food_cue 25→28 kaynağa çıkarıldı (FTO→lateral hipotalamus, MC4R/PRS null'u, alışma dinamiği, nikotin→leptin modülasyonu; hipotalamus/iştah/leptin köprüleri); 1655 kenar/837 düğüm; matris v221**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va285_fmricue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
