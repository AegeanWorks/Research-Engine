# VA-182 — 2024–2026 Ftalat-Adipozite Güncelleme (tek pencere taraması)

## KÜNYE (2026-11-04 / VA-182 güncelleme)
- Kayıt: `va182-2024-2026-guncelleme.md`
- Tarih: 2026-11-04
- Kapsam: VA-182 altoturumu, 2024–2026 yeni-pencere taraması
- Yöntem: Europe PMC REST tek arama-dizesi; omurga yeniden okunmadı; ledger/Z-skor/sentez güncellenmedi
- Kayıt dili: Türkçe

## SINIFLANDIRMA
- Tür: pencere-taraması (literatür iz kaydı)
- Soru: 2024–2026 ftalat-adipozite güncellemesi var mı?
- Karar: Başlık-düzeyi sinyal var; Fig-düzeyi ekleme YOK (bu kayıtta doğrulanmadı) → omurga değişikliği önermiyor

## TASARIM
- Kaynak: Europe PMC REST `search`, `resultType=core`, `pageSize=25`
- Tek dize (verbatim):
  `(phthalate OR DEHP OR "diethyl phthalate") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Omurga yeniden okuma yapılmadı; tam metin/fig incelemesi yapılmadı
- PMID doğrulama: Europe PMC REST `core` ile 5/5 MED kaydı doğrulandı
- Geri çekilme: `core` kayıt tipinde retraction işareti görülmedi (tam retraction taraması yapılmadı)

## VERİ
- Sorgu-iz: yukarıdaki verbatim dize, 2026-11-04 çalıştı
- Dönen/isabet: `hitCount=1155`, ilk sayfa dönen=25 (sorgu geniş; çoğu başlık-dışı/çevresel kayıt)
- Başlık-düzeyi adaylar (ilk 25 içinden, Fig doğrulanmadı):
  1. PMID 41154870 (2025), doi:10.3390/ijerph22101466 — Prenatal Phthalate Exposures and Adiposity Outcomes Trajectories: A Multivariate Bayesian Factor Regression Approach. (MED, inPMC:Y)
  2. PMID 42705207 (2026), doi:10.1016/j.envint.2026.110495 — Prenatal and childhood exposure to mixtures of endocrine-disrupting chemicals in association with measures of adiposity in childhood and adolescence. (MED, inPMC:N)
  3. PMID 42578344 (2026), doi:10.1080/03601234.2026.2714345 — Di(2-ethylhexyl) phthalate exposure under high-fat diet conditions alters oxidative stress, lipogenesis, and adipogenesis in rat liver and adipose tissue. (MED, inPMC:N)
  4. PMID 42908771 (2026), doi:10.3389/ftox.2026.1941846 — Phthalates: the interplay between diet, obesity, diabetes, and gut microbiota. (MED, inPMC:Y; derleme)
  5. PMID 42198508 (2026), doi:10.3390/toxics14050382 — Exploratory Study on Plasticiser Intake During Intermittent Fasting: Effects on Weight, Glycaemic Control and Vitamin D Levels in Type 2 Diabetes. (MED, inPMC:Y)
- Fig-düzeyi: bu tek-pencere kaydında fig incelenmedi → Fig-düzeyi aday doğrulanamadı / "bulunamadı"

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde ftalat + ağırlık/adipozite başlık sinyali sürüyor (prenatal-maruziyet ve DEHP + yüksek-yağlı-diyet hayvan çalışması öne çıkıyor).
- Ancak bu tarama Fig-düzeyi kanıt eklemez; VA-182 omurgasına eklenecek doğrulanmış yeni halka yok.
- Sorgu çok geniş (`hitCount=1155`); `TITLE_ABS:(...)` kısıtı ilk sayfada başlık-dışı kayıtları elemedi, daraltma gerekir.

## YAZAR İDDİASI
- Tam metin okunmadı; yalnızca başlık/özet-düzeyi:
  - 41154870 / 42705207: prenatal/çocukluk ftalat/EDC karışımları ile çocukluk adipozite ölçümleri arasında ilişki arıyor.
  - 42578344: yüksek-yağlı-diyet koşulunda DEHP'nin karaciğer/yağ dokusunda oksidatif stres-lipogenez-adipogenezi değiştirdiğini bildiriyor (başlık iddiası).
  - 42908771: derleme; diyet-obezite-diyabet-bağırsak mikrobiyotası kesişimi.
  - 42198508: aralıklı oruçta plastifiyan alımı + ağırlık/glisemik kontrol keşif çalışması.
- Hiçbiri bu kayıtta doğrulanmış VA-182 mekanizma halkası değildir.

## ZAYIFLIKLAR
- Tek dize, tek sayfa (25/1155); sıralama ve `TITLE_ABS` sözdizimi etkisi kontrol edilmedi.
- Özet/tam metin ve figler okunmadı; etki büyüklüğü, doz, karıştırıcı düzeltmesi çıkarılmadı.
- Geri çekilme/düzeltme notu için yalnızca `core` kayıt tipi bakıldı; PubMed/dergi sayfası çapraz kontrolü yok.
- K12f tavanı: bilinçli kısa kayıt; derin eleme yapılmadı.

## BAĞLANTILAR
- VA-182 omurga: yeniden okunmadı, değişiklik yok.
- Defter/ledger/Z-skor/sentez: dokunulmadı.
- İleri iş (bu kayıtta yapılmadı): dar sorgu + özet eleme + aday tam-metin fig incelemesi.
