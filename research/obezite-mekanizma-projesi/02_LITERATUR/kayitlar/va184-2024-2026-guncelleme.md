# VA-184 — 2024–2026 Stres-Adipozite Güncelleme (tek pencere taraması)

## KÜNYE (2026-11-04 / VA-184 güncelleme)
- Kayıt: `va184-2024-2026-guncelleme.md`
- Tarih: 2026-11-04
- Kapsam: VA-184 altoturumu, 2024–2026 yeni-pencere taraması
- Yöntem: Europe PMC REST tek arama-dizesi; omurga yeniden okunmadı; ledger/Z-skor/sentez güncellenmedi
- Kayıt dili: Türkçe

## SINIFLANDIRMA
- Tür: pencere-taraması (literatür iz kaydı)
- Soru: 2024–2026 stres-adipozite güncellemesi var mı?
- Karar: Başlık-düzeyi sinyal var; Fig-düzeyi ekleme YOK (bu kayıtta doğrulanmadı) → omurga değişikliği önermiyor

## TASARIM
- Kaynak: Europe PMC REST `search`, `resultType=core`, `pageSize=25`
- Tek dize (verbatim):
  `(stress OR cortisol OR "job strain" OR "hair cortisol") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Omurga yeniden okuma yapılmadı; tam metin/fig incelemesi yapılmadı
- PMID doğrulama: Europe PMC REST `core` ile 5/5 MED kaydı doğrulandı
- Geri çekilme: `core` kayıt blobunda retraction/withdraw/correction işareti görülmedi (tam retraction taraması yapılmadı)

## VERİ
- Sorgu-iz: yukarıdaki verbatim dize, 2026-11-04 çalıştı
- Dönen/isabet: `hitCount=76101`, ilk sayfa dönen=25 (sorgu geniş; çoğu başlık-dışı/çevresel kayıt)
- Başlık-düzeyi adaylar (ilk 25 içinden, Fig doğrulanmadı):
  1. PMID 42689261 (2026), doi:10.1002/agm2.70101 — Association Between Hair Cortisol, Sarcopenia, and Sarcopenic Obesity: Results From the ELSA-Brasil Study. (MED, inPMC:Y)
  2. PMID 42780838 (2026), doi:10.3389/fendo.2026.1959212 — Clinical indices and anthropometric measures for magnetic resonance imaging-defined visceral adiposity across the hypercortisolism spectrum. (MED, inPMC:Y)
  3. PMID 41949768 (2026), doi:10.1007/s00787-026-02999-4 — Does cortisol mediate the association between school bullying and weight status in preadolescents? (MED, inPMC:Y)
  4. PMID 42855673 (2026), doi:10.1186/s10020-026-01661-8 — CD248 expression in human adipose tissue is upregulated in obesity and following glucocorticoid exposure. (MED, inPMC:N)
  5. PMID 42121609 (2026), doi:10.3390/healthcare14091166 — Effect of Multi-Antioxidant Supplement on Lipid Profile, Occupational Fatigue, Work Stress, and Hair Cortisol in Administrative Workers with and Without Obesity. (MED, inPMC:Y)
- Fig-düzeyi: bu tek-pencere kaydında fig incelenmedi → Fig-düzeyi aday doğrulanamadı / "bulunamadı"

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde stres/kortizol + ağırlık/adipozite başlık sinyali sürüyor (saç kortizolü + sarkopenik obezite / ELSA-Brasil ve hiperkortizolizm-spektrumu visseral adipozite öne çıkıyor).
- Ancak bu tarama Fig-düzeyi kanıt eklemez; VA-184 omurgasına eklenecek doğrulanmış yeni halka yok.
- Sorgu çok geniş (`hitCount=76101`); `TITLE_ABS:(...)` kısıtı ilk sayfada başlık-dışı kayıtları elemedi, daraltma gerekir.

## YAZAR İDDİASI
- Tam metin okunmadı; yalnızca başlık-düzeyi:
  - 42689261: ELSA-Brasil'de saç kortizolü ile sarkopeni/sarkopenik obezite ilişkisi arıyor.
  - 42780838: hiperkortizolizm spektrumunda MR-tanımlı visseral adipozite için klinik/antropometrik ölçütler öneriyor (başlık iddiası).
  - 41949768: preadölesanlarda akran zorbalığı-kilo ilişkisinde kortizol aracılığını test ediyor.
  - 42855673: CD248'in obezitede ve glukokortikoid maruziyetinde arttığını, insülin direnci/adipoz disfonksiyon aracısı olduğunu bildiriyor (başlık iddiası).
  - 42121609: idari çalışanlarda multi-antioksidanın lipid profili, iş stresi ve saç kortizolüne etkisini test ediyor.
- Hiçbiri bu kayıtta doğrulanmış VA-184 mekanizma halkası değildir.

## ZAYIFLIKLAR
- Tek dize, tek sayfa (25/76101); sıralama ve `TITLE_ABS` sözdizimi etkisi kontrol edilmedi.
- Özet/tam metin ve figler okunmadı; etki büyüklüğü, prospektif yön, karıştırıcı düzeltmesi çıkarılmadı.
- Geri çekilme/düzeltme notu için yalnızca `core` kayıt blobu bakıldı; PubMed/dergi sayfası çapraz kontrolü yok.
- K12f tavanı: bilinçli kısa kayıt; derin eleme yapılmadı.

## BAĞLANTILAR
- VA-184 omurga: yeniden okunmadı, değişiklik yok.
- Defter/ledger/Z-skor/sentez: dokunulmadı.
- İleri iş (bu kayıtta yapılmadı): dar sorgu + özet eleme + aday tam-metin fig incelemesi.
