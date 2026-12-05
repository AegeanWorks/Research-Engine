# VA-177 Emülgatör × Prospektif-Adipozite Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-177 prospektif-bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:(carrageenan OR CMC OR polysorbate-80 OR emulsifier) AND TITLE_ABS:(BMI OR obesity OR adiposity OR "weight gain") AND TITLE_ABS:(prospective OR cohort OR randomized OR trial)`
- Hit: 59 (2026-11-04, `resultType=core/lite`, `pageSize=25/100` ile tüm liste çekildi)
- Doğrulama: PMID'ler Europe PMC REST `search?query=` + `EXT_ID:` ile tekil çekildi; `commentCorrectionList` tarandı — geri çekme (retraction) kaydı yok
- Kapsam: Yalnızca maruziyet-türü + izlem-süresi + sonlanım üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı. Kesitsel ≠ prospektif; hayvan ≠ insan; UC/ağrı-sonlanım ≠ adipozite (tavan, ayrı-satır)
- Omurga yeniden okundu: üçlü-kural (maruziyet + izlem + adipozite-sonlanım) + tavan-kural (UC/ağrı RKÇ ayrı-satır) uygulandı

## SINIFLANDIRMA
- Prospektif-adipozite (insidans/trajektori): 0 kayıt. Bu dizide insan-emülgatör → adipozite insidansını üçlüyle taşıyan Fig/Tab kaydı yok.
- Kesitsel-ayrı (prospektif DEĞİL): Atary-2026 Tel-Hai — PMID 41739765 (maruziyet var + adipozite var, izlem-süresi yok)
- Non-adipozite RKÇ-ayrı (adipozite-kanıtı DEĞİL): Wagner-2024 karragenan-insülin RKÇ — PMID 39593091 (maruziyet + izlem var, sonlanım insülin/permeabilite, kilo yalnızca bazal kovaryat)
- SONLANIM-TAVANI ayrı-satır (UC-sonlanımlı RKÇ adipozite-kanıtı DEĞİL, diziden gelmedi — kapsam-dışı olduğunu göstermek için PMID-doğrulamayla eklendi): Bhattacharyya-2017 no-carrageenan UC RKÇ — PMID 28447072
- Elenenler (59 isabetin çöküşü): CMC kısaltma-çakışması (karpometakarpal artroplastik ~10 kayıt; Chungju Metabolic Cohort CMC ~5 kayıt; CMC taşıyıcı-araç fare/sıçan ~2 kayıt) + broiler/balık emülgatör-büyüme denemeleri (~10 kayıt, hayvan-üretim) + CPS-3 emülgatör özeti (PMID yok, sonlanım permeabilite/inflamasyon, adipozite yok) + diğer non-emülgatör/non-adipozite kayıtlar

## TASARIM
- Kaynak: yukarıdaki tek dize, Europe PMC REST. İlk-25 dilim değil, 59/59 başlık tarandı; üçlü-aday 2 kayıt `resultType=core` ile çekildi + tavan-RKÇ 1 kayıt `EXT_ID:` ile doğrulandı.
- Dahil (üçlüyü taşıyan prospektif): yok.
- Ayrı-satır tasarımlar:
  1. Atary ve ark. 2026, PLoS One, DOI 10.1371/journal.pone.0341825, PMID 41739765 — Tel-Hai kohort-çerçeveli kesitsel, n=924 erişkin 19-65y; FFQ (116-madde) + öz-bildirim boy/kilo ile BMI; izlem-süresi 0 (tek-zamanlı)
  2. Wagner ve ark. 2024, BMC Med, DOI 10.1186/s12916-024-03771-8, PMID 39593091 — randomize çift-kör plasebo-kontrollü çapraz-geçişli RKÇ, n=20 erkek 27,4±4,3y, bazal BMI 24,5±2,5; karragenan 250 mg sabah+akşam ×2 hafta / plasebo ×2 hafta; birincil OGTT + hiperinsülinemik-öglisemik klemp insülin-duyarlılığı; kayıt NCT02629705
  3. TAVAN: Bhattacharyya ve ark. 2017, Nutrition and Healthy Aging, DOI 10.3233/nha-170023, PMID 28447072 — randomize çift-kör plasebo-kontrollü çok-merkezli RKÇ, remisyonda ÜK hastaları; tümüne no-carrageenan diyeti + kapsül (karragenan < günlük-diyet-ortalama / plasebo); sonlanım SCCAI +2 ve tedavi-yoğunlaşması ile relaps; 2-haftada-bir telefon, relapsa-kadar veya 1-yıl; tamamlayan n=12

## VERİ

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Atary-2026: excess-weight prevalansı (BMI>25) | normal 622/924 (%67,3) | excess 302/924 (%32,7) — maruziyet-karşılaştırması: excess grupta sorbat/nitrit + karragenan/sülfat + asesülfam-K/siklamat/aspartam daha yüksek | — (tek-zamanlı oran, adj-yok) | — | p<0,05 (grup-karşılaştırma) | Abstract/Tab düzeyi (FFQ-maruziyet + BMI) |
| Wagner-2024: birincil insülin-duyarlılığı (OGTT-indeks / klemp) | plasebo-dönemi (çapraz) | karragenan-dönemi (250 mg BID ×2hf) — genel fark yok | 0 (genel) | 0 | genel null; BMI×tedavi etkileşimi p=0,04 (OGTT-indeks), p=0,01 (açlık-insülin-rezistansı), p=0,04 (hepatik-indeks) | Abstract düzeyi (OGTT/klemp; kilo-sonlanım yok) |
| TAVAN Bhattacharyya-2017: UC-relaps (SCCAI+tedavi) | plasebo-kapsül: 0 relaps (tamamlayan içinde) | karragenan-kapsül: 3 relaps (tamamlayan n=12 içinde) | +3 olgu | — | p=0,046 log-rank; IL-6 artış p=0,02, fekal-kalprotektin p=0,06 (karragenan-grup başlangıç-son) | Abstract düzeyi (SCCAI-relaps; adipozite-sonlanım yok) |

- Dağılım ölçüsü: Atary — oran (SD/SEM belirtilmemiş); Wagner — bazal yaş/BMI ort±SD (27,4±4,3y / 24,5±2,5 kg/m²); Bhattacharyya — olgu-sayımı (n=12 tamamlayan)
- Baz değer (baseline) ve mutlak ölçek (K8): Wagner bazal BMI 24,5±2,5 kg/m² (mutlak ölçek var, değişim-sonlanımı yok); Atary BMI eşiği ≤25 vs >25, mutlak kilo-değişimi yok; Bhattacharyya remisyonda ÜK, adipozite-bazali yok
- Doz–yanıt: yok (tek-doz karragenan 250 mg BID; Atary FFQ-sürekli ama doz-eğrisi raporlanmadı; Bhattacharyya tek-kapsül-dozu)
- Zaman seyri: Wagner 2-haftalık-dönemler; Atary 0-yıl (izlem yok); Bhattacharyya 2-haftalık-telefonla 1-yıla-kadar
- Etki büyüklüğü (standardize): hesaplanmadı (üçlü-tam prospektif yok; non-adipozite/tek-zamanlı veriden standardized-etki üretilmedi)
- Dropout / kayıp veri: Bhattacharyya tamamlayan n=12 (randomize-edilen N özet-dışı); Wagner/Atary dropout özet-dışı
- Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler: bu kayıtta Fig/Tab çekimi yapılmadı (özet-düzeyi; tam-metin Tab/Fig gerekir)

## VERİDEN ÇIKARDIĞIMIZ
- Üçlüyü taşıyan prospektif insan-emülgatör → adipozite kaydı bu dizide boş (0/59). Maruziyet-türü + izlem-süresi + adipozite-sonlanımı aynı-kayıtta birleşmiyor.
- En-yakın iki kayıt üçlüyü tamamlamıyor: Atary'de izlem-süresi yok (kohort-adı geçmesi prospektif yapmaz); Wagner'de adipozite-sonlanımı yok (kilo yalnızca bazal-kovaryat, insülin-etkileşimi BMI-bağımlı).
- Tavan-satır (Bhattacharyya-2017) adipozite-hanesine yazılmaz: sonlanım SCCAI-relapsı, n=12 tamamlayan; karragenan-UC etkisi adipozite-insidansı olarak SAYILMAZ.
- CMC isabetlerinin tamamı kısaltma-gürültüsü; broiler/balık büyüme-denemeleri insan-adipozite vekili DEĞİL.

## YAZAR İDDİASI
- Atary-2026: "Güvenlik-limitleri aşılmasa da katkı-maruziyeti (koruyucu/stabilizan/tatlandırıcı, dahil karragenan) obeziteyle ilişkili; UPF-ötesi diyet-kılavuzu gerekir." (kesitsel tasarım; nedensellik iddiası yok)
- Wagner-2024: "Karragenan fazla-kilolularda insülin-duyarlılığını düşürebilir + bağırsak-geçirgenliği/CRP/IL-6 artışı; pro-inflamatuvar-bağırsak mekanizması." (kısa-süreli çapraz-RKÇ; kilo-sonlanım iddiası yok)
- Bhattacharyya-2017 (tavan): "Karragenan remisyonda ÜK'de erken-relapsa katkıda bulundu; kısıtlama faydalı olabilir." (n=12; adipozite iddiası yok)

## ZAYIFLIKLAR
- Tek-dize + başlık/özet-düzeyi: 59 isabetin tam-metni taranmadı; Fig/Tab-düzeyi bu kayıtta tamamlanmadı.
- Atary: öz-bildirim boy/kilo + FFQ-katkı-tahmini, tek-zamanlı (temporalite yok, ters-nedensellik açık); yaş/etnisite/MD-uyumu karıştırıcıları adj-durumu özet-dışı.
- Wagner: n=20 erkek, 2-haftalık-maruziyet, genel-null + alt-grup BMI-etkileşimi (çoklu-karşılaştırma riski); kilo/adipozite-değişimi ölçülmedi.
- Bhattacharyya (tavan): n=12 tamamlayan, kırılgan p=0,046; diziden gelmedi (TITLE_ABS adipozite-terimi yok), yalnızca tavan-gösterimi için PMID-doğrulamayla eklendi.
- Dizinin kendisi yanlı-gürültülü: CMC polisemisi + hayvan-büyüme kayıtları prospektif-insan sinyalini bastırıyor; Chassaing-CMC/polysorbate-80 insan-RKÇ'leri bu TITLE_ABS-filtresine takılmıyor (başlık/özette adipozite-terimi yoksa kaçırılır).

## BAĞLANTILAR
- VA-177 prospektif-bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; defter/ledger/Z-skor/senteze dokunulmadı.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dize; tekil-doğrulama `EXT_ID:41739765`, `EXT_ID:39593091`, `EXT_ID:28447072`; üçünde de retraction yok — 28447072'de yalnızca yorum/yanıt `31922053` var).
- DOI'ler: 10.1371/journal.pone.0341825 (Atary); 10.1186/s12916-024-03771-8 (Wagner); 10.3233/nha-170023 (Bhattacharyya-UC-tavan).
