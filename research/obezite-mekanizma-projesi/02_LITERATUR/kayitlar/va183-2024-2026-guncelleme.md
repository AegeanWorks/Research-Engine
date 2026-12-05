# VA-183 — 2024–2026 Bisfenol-Adipozite Güncelleme (tek pencere taraması)

## KÜNYE (2026-11-04 / VA-183 güncelleme)
- Kayıt: `va183-2024-2026-guncelleme.md`
- Tarih: 2026-11-04
- Kapsam: VA-183 altoturumu, 2024–2026 yeni-pencere taraması
- Yöntem: Europe PMC REST tek arama-dizesi; omurga yeniden okunmadı; ledger/Z-skor/sentez güncellenmedi
- Kayıt dili: Türkçe

## SINIFLANDIRMA
- Tür: pencere-taraması (literatür iz kaydı)
- Soru: 2024–2026 bisfenol-adipozite güncellemesi var mı?
- Karar: Başlık-düzeyi sinyal var; Fig-düzeyi ekleme YOK (bu kayıtta doğrulanmadı) → omurga değişikliği önermiyor

## TASARIM
- Kaynak: Europe PMC REST `search`, `resultType=lite`, `pageSize=10`
- Tek dize (verbatim):
  `(bisphenol OR BPA OR BPS) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Omurga yeniden okuma yapılmadı; tam metin/fig incelemesi yapılmadı
- PMID doğrulama: Europe PMC REST `EXT_ID:+SRC:MED`, `resultType=core` ile 6/6 MED kaydı doğrulandı
- Geri çekilme: `core` kayıt tipinde retraction işareti görülmedi (tam retraction taraması yapılmadı)

## VERİ
- Sorgu-iz: yukarıdaki verbatim dize, 2026-11-04 çalıştı
- Dönen/isabit: `hitCount=2103`, ilk sayfa dönen=10 (sorgu geniş; çoğu başlık-dışı/çevresel kayıt)
- Dar sorgular (aynı gün): `TITLE_ABS:adipogenesis` → `hitCount=50`; `TITLE_ABS:adiposity` (BPS/BPF/bisphenol) → `hitCount=85`
- Başlık-düzeyi adaylar (geniş dizenin ilk 10 içinden, Fig doğrulanmadı):
  1. PMID 42058792 (2026) — The role of endocrine-disrupting chemicals in obesity: mechanisms, evidence, and public health implications. (derleme)
  2. PMID 42790849 (2026) — First and second trimester concentrations of environmental phenols in association with gestational weight gain in the ECHO cohort.
  3. PMID 42918740 (2026) — Neonatal exposure to bisphenol A and bisphenol S induces reproductive toxicity without altering sexual differentiation of the anteroventral periventricular nucleus in female rats.
  4. PMID 42911320 (2026) — Risk assessment of bisphenol A and its analogues via breast milk within a select population of lactating women in South Korea.
  5. PMID 42766133 (2026) — Beyond medication adherence: bisphenol exposure and its relationship with good glycemic control in type 2 diabetes.
  6. PMID 42931066 (2026) — Potential Adverse Effects of Urinary Bisphenol A Concentrations on Renal Function, Gestation, and Newborn Characteristics in Healthy Pregnant Women.
  7. PMID 41866316 (2026) — Bisphenol A decreases peripheral insulin sensitivity in normal weight adults: a double-blind randomized controlled trial.
  8. PMID 42236199 (2026) — BPS and BPF linked to metabolic alterations independent of adiposity in Thai children and adolescents.
  9. PMID 42545546 (2026) — Endoplasmic reticulum stress is associated with cardiac effects of bisphenol S independently of a high-fat diet.
  10. PMID yok (2026 preprint) — Prenatal Exposure to Bisphenol Analogues Programs Sex-Specific Metabolic Dysfunction and Enhances Susceptibility to High-Fat Diet in Adulthood. (MED doğrulanamadı)
- Fig-düzeyi adaylar (dar sorgulardan, bu kayıtta fig incelenmedi → "bulunamadı"/doğrulanamadı):
  1. PMID 39537008 (2024) — Bisphenol A and its metabolites promote white adipogenesis and impair brown adipogenesis in vitro. (Toxicology)
  2. PMID 39842701 (2025) — The obesogenic effects of Bisphenol A and its analogues are differentially regulated via PPARγ transactivation in mouse 3T3-L1 cells.
  3. PMID 41650247 (2026) — Mechanistic Insights of BPA Alternatives on PPARγ Binding and the Consequence on Adipocyte Differentiation.
  4. PMID 42483579 (2026) — Combined Exposure to Endocrine Disruptors, BPA and BP-3, during Pregnancy and Lactation Alters Postnatal Body Mass, Growth, White Adipose Tissue Morphology, and Adipogenic Gene Expression in a Sex-Specific Manner.

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde bisfenol + ağırlık/adipozite başlık sinyali sürüyor (PPARγ-adipogenez in vitro ve prenatal-maruziyet çalışmaları öne çıkıyor).
- Ancak bu tarama Fig-düzeyi kanıt eklemez; VA-183 omurgasına eklenecek doğrulanmış yeni halka yok.
- Sorgu çok geniş (`hitCount=2103`); `TITLE_ABS:(...)` kısıtı ilk sayfada başlık-dışı kayıtları elemedi, daraltma gerekir.

## YAZAR İDDİASI
- Tam metin okunmadı; yalnızca başlık-düzeyi:
  - 39537008: BPA ve metabolitleri in vitro beyaz adipogenezi artırıp kahverengi adipogenezi bozuyor (başlık iddiası).
  - 39842701 / 41650247: obezojenik etki PPARγ transaktivasyon/bağlanma üzerinden farklılaşıyor; adiposit farklılaşması sonucu.
  - 42483579: gebelik/laktasyon BPA+BP-3 maruziyeti postnatal vücut kütlesi, beyaz yağ morfolojisi ve adipojenik gen ekspresyonunu cinsiyet-seçici değiştiriyor.
  - 41866316: BPA normal kilolu erişkinde periferik insülin duyarlılığını azaltıyor (çift-kör RKÇ başlığı).
  - 42236199: BPS/BPF Thai çocuklarda adipoziteden bağımsız metabolik değişikliklerle bağlantılı.
- Hiçbiri bu kayıtta doğrulanmış VA-183 mekanizma halkası değildir.

## ZAYIFLIKLAR
- Tek dize, tek sayfa (10/2103); sıralama ve `TITLE_ABS` sözdizimi etkisi kontrol edilmedi.
- Özet/tam metin ve figler okunmadı; etki büyüklüğü, doz, karıştırıcı düzeltmesi çıkarılmadı.
- Geri çekilme/düzeltme notu için yalnızca `core` kayıt tipi bakıldı; PubMed/dergi sayfası çapraz kontrolü yok.
- K1 / K8 / K12f tavanı: bilinçli kısa kayıt; derin eleme yapılmadı.

## BAĞLANTILAR
- VA-183 omurga: yeniden okunmadı, değişiklik yok.
- Defter/ledger/Z-skor/sentez: dokunulmadı.
- İleri iş (bu kayıtta yapılmadı): dar sorgu + özet eleme + aday tam-metin fig incelemesi (öncelik: 39537008, 39842701, 41650247, 42483579).
