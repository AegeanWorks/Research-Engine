# T298 (VA-197) · L3 TRAJEKTORİ TARAMASI — plato / bırakma / dropout fenotipi (2026-11-04)

`#s0116` `#dongu` `#R1` `#R3` `#G08` `#VA-197` `#T298`

> **Tek dize (kullanıcı dizesi, aynen):**
> `TITLE_ABS:(weight) AND TITLE_ABS:(trajectory OR phenotyp*) AND TITLE_ABS:(plateau OR discontinuation OR dropout)`
> **Filtre:** 2015–2026 · **Tarih damgası:** 2026-11-04
> **Veritabanı:** Europe PMC REST · **Kural:** nörobilim "plateau potentials" konu-dışıdır, elenir. Adayların figür/tam-metnine bakılır; tam-metinsizler Fig-borcu listelenir, sayı uydurulmaz. Plato-durma ile bırakmayı ayıran fenotip çalışması varsa öne çıkarılır; yoksa yokluğu açıkça yazılır.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` ilkeleri uygulandı (K1: VERİ sayılarla dolar; YAZAR İDDİASI ayrı tutulur; abstract asla kanıt sayılmaz; uydurma sayı yok).

---

## KÜNYE
- **Başlık:** T298 (VA-197) L3 trajektori taraması — tek arama-dizesi, Europe PMC, 2015–2026
- **Yazarlar / yıl / dergi:** tarama kaydı (birincil çalışma değil); dergi yok
- **DOI / PMID:** yok (arama kaydı; adayların DOI/PMID'leri VERİ tablosundadır)
- **Tam metne erişildi mi:** kısmi — OA adaylarda fullTextXML varlık + Fig sayımı doğrulandı; OA-olmayanlarda hayır (aşağıda Fig-borcu; yalnızca abstract → kayıt taslak, iddia üretmez)
- **Supplement okundu mu:** hayır (Stage-3 borcu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L3)

## SINIFLANDIRMA
- **D kodu:** D0 — Gerekçe: birincil veri yok; bu dosya literatür-tarama kaydıdır, çalışma kaydı değildir. Aday tek-kayıtları Stage-3'te açılır.
- **E kodu:** uygulanamaz · **Gerekçe:** kullanılan doz = yok (tarama; deneysel doz yok) ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** L3 (trajektori/fenotip taraması; S01.16 döngü-bitisi R1-vs-R3 zeminine malzeme)
- **İlgili hipotez kartı/kartları:** VA-197 (bitiş-nedeni-fenotipli döngü kohortu arayışı)
- **Rakip model bağlantısı:** M-EBM / M-CIM / M-PLV (plato-mekaniği rakip açıklamaları — bu taramada hüküm verilmez, yalnızca aday taşınır)

## TASARIM
- **Model sistemi:** literatür taraması; Europe PMC `resultType=core` çekimi, insan + hayvan + bitki + klinik-dışı karışık döner (başlık-özet ızgarası gürültülüdür)
- **n:** hitCount **167** (filtreli sorgunun gerçek sayısı); çekilen **100 + 67** (pageSize=100, cursorMark ile 2 dilim; tamamı başlık-düzeyinde tarandı)
- **Süre:** tek-gün taraması (2026-11-04); izlem yok
- **Maruziyet / müdahale:** tek arama dizesi (yukarıda) + `AND FIRST_PDATE:[2015-01-01 TO 2026-12-31]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tarama)
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** plato-durma (alım-sabit tartı-durağanlığı) ile bırakma (müdahale kesintisi / yapışma bozulması, alım-yükselişi) ayrımını AYNI kohortta fenotipleyen çalışma var mı?
- **Ölçüm yöntemi:** Europe PMC REST `search` (core) + `fullTextXML` Fig-varlık yoklaması (OA alt-kümede); tartı/DXA/EI/EE ölçümü bu dosyada yok
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok (tarama; sonlanım kayması uygulanamaz)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Kalem | Sayı / değer | Kaynak |
|---|---|---|
| Tam sorgu (filtreli çağrı) | `TITLE_ABS:(weight) AND TITLE_ABS:(trajectory OR phenotyp*) AND TITLE_ABS:(plateau OR discontinuation OR dropout) AND FIRST_PDATE:[2015-01-01 TO 2026-12-31]` | bu dosya (çağrı dizesi) |
| Endpoint | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>&format=json&pageSize=100&resultType=core&cursorMark=*` | Europe PMC REST |
| hitCount | **167** | API `hitCount` (resultType=core, 2026-11-04) |
| Çekilen | **100** (dilim-1, cursorMark `AoIIP6aC9ig1MDMyNTQ4OA==`) + **67** (dilim-2) = **167/167** başlık tarandı | API dilimleri |
| Nörobilim "plateau potential" exact-phrase | **0** kayıt | 167 kaydın başlık+özetinde exact-phrase yoklaması (bu tur) |
| Konu-dışı coğrafi/botanik/ortopedi/ARDS kümesi | onlarca kayıt (örnekler aşağıda); elendi, kayıt açılmadı | başlık düzeyi |
| S01.16-relevanslı aday | **12** (aşağıda R-sırasıyla) + 1 arka-plan perspektifi | başlık+özet düzeyi, relevans manuel |

> Konu-dışı örnekleri (kayıt açılmadı): Qinghai-Tibet Plateau yak/buğday/arpa/koyun/bitki çalışmaları; `tibial plateau` (diz-orto); `plateau pressure / PEEP` (ARDS); okul-dropout (örn. birthweight-school-trajectory); akciğer-fonksiyon-trajektori derlemesi. Nörobilim kuralı işletildi: exact "plateau potential" **0** olduğundan bu kural altında çıkarılan kayıt yoktur; yukarıdaki elemeler başlık-alan gürültüsüdür, nörobilim-eleme değildir.

### Aday listesi (12 + 1 arka-plan; S01.16-relevans sırasıyla)

| # | Yıl · İlk yazar · Dergi | Başlık (kısaltılmış) | PMID / DOI / PMCID | Tam-metin / Fig durumu |
|---|---|---|---|---|
| 1 | 2026 · Winter · Diabetes Obes Metab | Early Treatment Trajectory and Long-Term Persistence to Semaglutide (popülasyon kohortu; bırakma = 60-gün boşluk; erken-trajektori vs sebat) | PMID 42957437 / DOI 10.1111/dom.71488 / PMCID yok | **hayır (OA değil)** → Fig-borcu; sayı YOK |
| 2 | 2026 · Kow · Endocrinol Diabetes Metab | Weight Regain Trajectories After Discontinuation (aggregate-data Bayesian longitudinal yeniden-analiz) | PMID 42673571 / DOI 10.1002/edm2.70325 / PMC13529306 (OA) | **evet (OA)**; fullTextXML'de **3 Fig** görüldü → hücre-değerleri Stage-3 borcu; bu satırda sayı YOK |
| 3 | 2025 · Wu · BMC Med | Trajectory of the body weight after drug discontinuation (AOM kesinti-sonrası trajektori meta) | PMID 40691794 / DOI 10.1186/s12916-025-04200-0 / PMC12281790 (OA) | **evet (OA)**; fullTextXML'de **5 Fig** görüldü → hücre-değerleri Stage-3 borcu; bu satırda sayı YOK |
| 4 | 2026 · (EClinicalMedicine) · nonlinear meta-regression | Trajectory of weight regain after cessation of GLP-1RAs (nonlineer meta-regresyon) | PMID 41938838 / DOI 10.1016/j.eclinm.2026.103796 / PMC13043475 (OA) | **evet (OA)**; fullTextXML'de **2 Fig** görüldü → hücre-değerleri Stage-3 borcu; bu satırda sayı YOK |
| 5 | 2026 · Hubert · J Acad Nutr Diet | Mind the Plateau (Hall-modeliyle 176-hf modelleme + 17-hf kesinti) | PMID 42055215 / DOI 10.1016/j.jand.2026.156366 / PMCID yok | **hayır (OA değil)** → Fig-borcu; tek-temsili-fenotip ortalaması; bireysel dağılım bu özetten çıkarılamaz; sayı YOK |
| 6 | 2026 · Manninen · preprint | The Plateau as Physical Necessity (tirzepatid-plato enerji-açığı eleştirisi) | PMID yok / DOI 10.20944/preprints202609.2173.v1 / PMCID yok | **hayır (preprint, stabil değil)** → Fig-borcu değil, kapsam-dışı (arka-plan notu); sayı YOK |
| 7 | 2026 · (Obesity Pillars) · perspektif | Adaptive maintenance after incretin-induced weight loss (continue-or-stop ötesi çerçeve) | PMID 42733607 / DOI 10.1016/j.obpill.2026.100327 / PMC13571586 (OA) | **evet (OA)**; fullTextXML'de **2 Fig** görüldü → birincil ayrım verisi YOK (çerçeve); sayı YOK |
| 8 | 2026 · (Front Med) · derleme | Phenotypic and genomic frameworks for precision pharmacotherapy in obesity | PMID 42519802 / DOI 10.3389/fmed.2026.1803474 / PMC13382510 (OA) | **evet (OA)**; fullTextXML'de **2 Fig** görüldü → birincil ayrım verisi YOK (derleme/çerçeve); sayı YOK |
| 9 | 2025 · (Obes Facts) · prospektif kohort | Weight-Loss Plateau during Lifestyle Intervention Predicts Treatment Response (MASLD vs non-MASLD; plato-zamanlaması) | PMID 40049156 / DOI 10.1159/000543818 / PMC12052359 (OA) | **evet (OA)**; fullTextXML'de **Tablo 1 + Fig 1–4** görüldü → alım-sabit vs bırakma ayrımı YOK; hücre-değerleri Stage-3 borcu; bu satırda sayı YOK |
| 10 | 2026 · (Front Nutr) · kohort + NLP/ML | Patient-reported weight gain cause narratives → phenotyping + clustering (hedefe-ulaşma vs dropout izlemli) | PMID 42058713 / DOI 10.3389/fnut.2026.1777240 / PMC13123420 (OA) | **evet (OA)** → plato-vs-bırakma mekanik ayrımı YOK (anlatı-temalı kümeleme); Fig/Tab Stage-3 borcu; sayı YOK |
| 11 | 2024 · (Sci Rep) · sekonder RKÇ-analizi | Switching diets after 6-months does not result in renewed weight loss (crossover; 6-ay plato noktasında diyet-değişimi) | PMID 38684815 / DOI 10.1038/s41598-024-60547-z / PMC11058757 (OA) | **evet (OA)** → bırakma ayrımı YOK (plato-fizyolojisi lehine sekonder bulgu); Fig/Tab Stage-3 borcu; sayı YOK |
| 12 | 2024 · (Nutrients) · çevrimiçi program | Weight Loss Trajectories and Short-Term Prediction (4-trajektori sınıflaması: plato+devam-düşüş vs plato+artış dahil) | PMID 38674914 / DOI 10.3390/nu16081224 / PMC11055013 (OA) | **evet (OA)** → fenotipe EN YAKIN aday ama davranışsal program (ilaç-platosu değil); bireysel alım-kaydı Stage-3 borcu; sayı YOK |
| A | 2023 · (Nat Metab) · perspektif | Differential mechanisms affecting weight loss and weight loss maintenance | PMID 37612402 / DOI 10.1038/s42255-023-00864-1 / PMCID yok (OA değil) | **hayır (OA değil)** → Fig-borcu; birincil veri YOK (tez: kayıp vs sürdürme farklı mekanizma); sayı YOK |

> Not: ilk-167'nin geri kalanı esasen yukarıdaki konu-dışı kümeler + tek-olgu/yan-etki/vaka-serileri + anoreksiya/yeme-bozukluğu-trajektorileri + RYGB üstel-model/liraglutid-PKPD-modeli gibi yöntem-kayıtlarıdır; S01.16 bitiş-nedeni sorusuna malzeme taşımadıkları için elendi. Molekül ikamesi yasağı (semaglutid↔tirzepatid birbirinin yerine konmaz) Stage-3'e borç olarak devredildi.

- **Dağılım ölçüsü:** tarama-düzeyi (hitCount + dilim sayımı); etki-dağılımı (SD/SEM/CI) bu dosyada YOK — aday Fig/Tab'larından çekilmedi
- **Baz değer (baseline) ve mutlak ölçek:** (K8) uygulanamaz (tarama; bazal-tartı yok)
- **Doz–yanıt (K4):** uygulanamaz (tarama)
- **Zaman seyri:** uygulanamaz (tarama)
- **Etki büyüklüğü (standardize):** hesaplanmadı
- **Dropout / kayıp veri:** API dilim-kaybı yok (167/167 çekildi); aday-içi kayıp-veri Stage-3 borcudur
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (Fig-hücre okuması yapılmadı — kural gereği yapılmadan sayı yazılmaz)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Tek-dize sorgu, beklenen çekirdeği YAKALADI (kesinti-sonrası regain meta-analizleri R2/R3, sebat-kohortu R1, plato-modellemesi R11, MASLD-plato ve trajektori-sınıflamaları). OA alt-kümede Fig VARLIĞI doğrulandı (yukarıdaki Fig sayımları). Bitiş-nedeni-fenotipine EN YAKIN kayıt, 4-trajektori sınıflaması yapan çevrimiçi-program çalışmasıdır (plato+artış vs plato+düşüş ayrımı); ancak ilaç-platosu değildir ve alım-kaydı Fig-doğrulaması yoktur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Hiçbir aday, **alım-sabit plato-durma** ile **alım-yükselen bırakma** ayrımını AYNI kohortta bireysel-düzeyde (tartı + tarihler + alım-kaydı + Fig/Tab dağılımı) kurmaz. Grup-ortalama regain eğrileri, meta-regresyon üstel-kurtarma sabitleri ve sebat-kohortu HR'ları bitiş-nedeni dağılımı DEĞİLDİR (T281 dersi). "Plato bulundu" ≠ "plato-durma belgelendi".
- **Nedensellik etiketi (K6):** uygulanamaz (tarama; nedensellik adayı Fig/Tab'a borç) · **Gerekçe:** abstract-düzeyi tarama, Fig-hücre doğrulaması yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz (tarama) · **Gerekçe:** ayrıştırıcı veri (alım-sabit plato belgesi) hiçbir adayda başlık-özet düzeyinde yoktur
- **İnsana çeviri mesafesi:** tarama-düzeyi; kohort-bağlamları (Clalit-sebat, telehealth-tahmin, MASLD-klinik, çevrimiçi-davranışsal) birbirinin yerine konmaz; ilaç-dönemi ayırıcısı (O3) Stage-3'e borç

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Aday-özetlerdeki plato/regain/fenotip cümleleri (modelleme "öngörülebilir enerji-dinamikleri", meta-analiz "karakteristik regain-trajektorisi", sebat-kohortu "erken-trajektori sebatı öngörür", derleme/çerçeve "hassas-fenotip önerisi") YAZAR İDDİASIDIR; bu dosyaya sayı olarak alınmadı.
- **Veriyle uyumlu mu:** değerlendirilemez (Fig-borcu) · **Fark nerede:** Uyum hükmü yalnızca Fig/Tab + supplement doğrulamasıyla verilir (Stage-3). Bu dosya iddia-defterine iddia YAZMAZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** TITLE_ABS ızgarası gürültülüdür (Tibet-coğrafyası, tibial-plato, plateau-pressure, bitki-fenotipi, okul-dropout karışır); relevance-sıralaması prospektif/RKÇ önceliğini garanti etmez; preprintler stabil değildir (Manninen + Week-8-tahmin preprintleri kapsam-dışı not).
- **İstatistik sorunlar:** hitCount filtreye-duyarlıdır (resultType=core); alt-grup/çoklu-karşılaştırma bu dosyada yok; aggregate-data meta-analizlerde IPD/bireysel-dağılım yoktur (grup-eğrisi bireysel-fenotip sayılmaz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bu turda çekilmedi (Stage-3 borcu).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar = aynı sorgunun aynı-filtreyle yeniden-çağrısı (aşağıda); aday-Fig tekrarı Stage-3'e borç.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (tarama; iddia-defteri satır no yazılmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** R12 (PMID 38674914, 4-trajektori; Fig/Tab + alım-kaydı borcu) · R1-sebat (PMID 42957437, OA-dışı Fig-borcu) · R2-aggregate (PMCID PMC13529306, Fig-hücre borcu) · Wu-meta (PMCID PMC12281790, Fig-hücre borcu) · MASLD-plato (PMCID PMC12052359, Fig-hücre borcu) · Week-8-tahmin preprinti (kapsam-dışı izleme notu)
- **Açtığı veri açığı:** alım-sabit ≥2-hafta plato + tartı-tarihleri + izlem-bırakma-tarihi üçlüsünü AYNI kohortta ölçen kayıt bulunamadı → **VA-197 sürer** (`veri-aciklari.md` satırına borç)

---

## SONUÇ (VA-197 hükmü — arama-seviyesi, iddia değil)
- **Plato-durma ile bırakmayı AYIRAN fenotip çalışması:** **YOKTUR** (bu tek-dize taramada). En yakın adaylar (erken-trajektori→sebat ilişkisi; plato+zamanlama kohortu; 4-trajektori sınıflaması; fenotip-çerçeve derlemeleri) ayrımı kurmaz: ya grup-ortalama eğrisidir, ya sebat-öngörüsüdür, ya çerçeve-önerisidir, ya ilaç-dışı program verisidir.
- **Nörobilim kuralı:** exact "plateau potential" **0** kayıt → kural altında çıkarılan kayıt yoktur.
- **Sonraki:** R12 + R1 + R2 + MASLD-plato Fig/Tab-doğrulamaları Stage-3'e (ayrı tek-kayıtlar) borç; K5/K5b aleyhte-brifing bu dosyada ÇALIŞTIRILMADI; G11-kronoloji eşleşmesi ana-oturumda.

## TEKRAR-ÜRETİM
```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(weight) AND TITLE_ABS:(trajectory OR phenotyp*) AND TITLE_ABS:(plateau OR discontinuation OR dropout) AND FIRST_PDATE:[2015-01-01 TO 2026-12-31]
  &format=json&pageSize=100&resultType=core&cursorMark=*
# hitCount=167 (2026-11-04); dilim-1 cursorMark=AoIIP6aC9ig1MDMyNTQ4OA== -> 100+67
# Fig-varlık yoklaması: GET https://www.ebi.ac.uk/europepmc/webservices/rest/{PMCID}/fullTextXML (PMC13529306:3, PMC12281790:5, PMC13043475:2, PMC13571586:2, PMC13382510:2, PMC12052359:Tablo1+Fig1-4 görüldü)
```
