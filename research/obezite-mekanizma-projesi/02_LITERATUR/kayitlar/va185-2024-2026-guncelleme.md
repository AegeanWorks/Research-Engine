# VA-185 — 2024–2026 BMR/REE-Kilo Güncelleme (tek pencere taraması)

## KÜNYE (2026-11-04 / VA-185 güncelleme)
- Kayıt: `va185-2024-2026-guncelleme.md`
- Tarih: 2026-11-04
- Kapsam: VA-185 altoturumu, 2024–2026 yeni-pencere taraması (BMR/REE-kilo)
- Yöntem: Europe PMC REST tek arama-dizesi; omurga yeniden okunmadı; ledger/Z-skor/sentez güncellenmedi
- Kayıt dili: Türkçe

## SINIFLANDIRMA
- Tür: pencere-taraması (literatür iz kaydı)
- Soru: 2024–2026 BMR/REE-kilo güncellemesi var mı?
- Karar: Başlık-düzeyi sinyal var; Fig-düzeyi ekleme YOK (bu kayıtta doğrulanmadı) → omurga değişikliği önermiyor

## TASARIM
- Kaynak: Europe PMC REST `search`, `resultType=lite` (tarama) + `resultType=core` (PMID doğrulama), `pageSize=25`
- Tek dize (verbatim):
  `(basal metabolic rate OR resting metabolic rate OR adaptive thermogenesis OR metabolic adaptation) AND TITLE_ABS:(weight OR BMI OR obesity) AND PUB_YEAR:[2024 TO 2026]`
- Omurga yeniden okuma yapılmadı; tam metin/fig incelemesi yapılmadı
- PMID doğrulama: Europe PMC REST `core` ile 5/5 MED kaydı doğrulandı
- Geri çekilme: `core` kayıt blobunda retraction/withdraw/correction işareti görülmedi (tam retraction taraması yapılmadı)

## VERİ
- Sorgu-iz: yukarıdaki verbatim dize, 2026-11-04 çalıştı
- Dönen/isabit: `hitCount=2850`, ilk sayfa dönen=25 (sorgu geniş; çoğu başlık-dışı/çevresel kayıt)
- Başlık-düzeyi adaylar (ilk sayfadan VA-185'e en ilgili 5, Fig doğrulanmadı):
  1. PMID 42409173 (2026), doi:10.1016/j.clnesp.2026.103463 — Resting energetic adaptations over the course of a 10-month multidisciplinary weight loss intervention in adolescents with obesity: The POWELL-2 project. (MED, inPMC:N)
  2. PMID 42277575 (2026), doi:10.1111/jhn.70293 — Effect of Time-Restricted Eating on Metabolic Adaptation in Adults With Severe Obesity During Early Phase of Weight Loss. (MED, RCT, inPMC:Y)
  3. PMID 41912835 (2026), doi:10.1007/s11695-026-08640-2 — Resting Energy Expenditure and Metabolic Adaptation Following Sleeve Gastrectomy in Hispanic Adults with Obesity. (MED, inPMC:N)
  4. PMID 41556842 (2026), doi:10.1152/ajpendo.00185.2025 — Changes in body composition and resting energy expenditure during the first year after Roux-en-Y or one-anastomosis gastric bypass. (MED, inPMC:N)
  5. PMID 42618848 (2026), doi:10.1007/s11695-026-08890-0 — Effects of Sleeve Gastrectomy and Subsequent Whole-Body Vibration Training on Resting Metabolic Rate and Body Composition: A Pilot Randomized Controlled Trial. (MED, inPMC:Y)
- Fig-düzeyi: bu tek-pencere kaydında fig incelenmedi → Fig-düzeyi aday doğrulanamadı / "bulunamadı"

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde BMR/REE + kilo/adipozite başlık sinyali sürüyor; öne çıkanlar kilo-kaybı-sonrası adaptif termojenez/REE (POWELL-2 adölesan, TRE+ER erken AT, sleeve/gastrik-bypass REE-MA serileri).
- Ancak bu tarama Fig-düzeyi kanıt eklemez; VA-185 omurgasına eklenecek doğrulanmış yeni halka yok.
- Yön-tavanı notu: adayların tamamı kilo-kaybı-sonucu adaptasyon; kilo-alım-nedeni kanıtı olarak taşınamaz.
- Sorgu `hitCount=2850` ile geniş; `TITLE_ABS:(...)` kısıtı ilk sayfada başlık-dışı kayıtları elemedi, daraltma gerekir.

## YAZAR İDDİASI
- Tam metin okunmadı; `core` özet-düzeyi yalnızca:
  - 42409173: 10 aylık müdahalede REE stabil kaldı, AT net görülmedi; RQ artışı (karbonhidrat oksidasyonuna kayış) bildiriyor.
  - 42277575: 1 haftada TRE+ER erken AT'yi hafif azalttı (-13'e karşı -83 kcal, p=0.038) ama RMR farkı yok; hormonal/iştah yanıtı benzer.
  - 41912835: SG sonrası REE -372 kcal (1.5-ay), MA -329 kcal; ama 1.5/6-ay REE/MA 12/24-ay kompozisyonla ilişkili değil.
  - 41556842: 6-ayda REE -383 kcal/gün, ~%44'ü AT (168 kcal), kalanı doku-kaybı; 12-ayda AT saptanabilir değil; RYGB≈OAGB.
  - 42618848: SG sonrası RMR -358 kcal; WBV appendiküler kas kaybını hafifletti, RMR düşüşü %20 küçük ama p=0.085 (anlamsız); kesitsel LST-RMR ilişkisi güçlü.
- Hiçbiri bu kayıtta doğrulanmış VA-185 mekanizma halkası değildir.

## ZAYIFLIKLAR
- Tek dize, tek sayfa (25/2850); sıralama ve `TITLE_ABS` sözdizimi etkisi kontrol edilmedi.
- Özet-düzeyi bakıldı, tam metin ve figler okunmadı; etki büyüklüğü, prospektif yön, karıştırıcı düzeltmesi çıkarılmadı.
- Geri çekilme/düzeltme notu için yalnızca `core` kayıt blobu bakıldı; PubMed/dergi sayfası çapraz kontrolü yok.
- K12f tavanı: bilinçli kısa kayıt; derin eleme yapılmadı.

## BAĞLANTILAR
- VA-185 omurga: yeniden okunmadı, değişiklik yok.
- Defter/ledger/Z-skor/sentez: dokunulmadı.
- İleri iş (bu kayıtta yapılmadı): dar sorgu + özet eleme + aday tam-metin fig incelemesi.
