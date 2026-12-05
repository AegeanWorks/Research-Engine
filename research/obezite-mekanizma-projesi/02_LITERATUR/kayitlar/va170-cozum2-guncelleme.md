# VA-170 ÇÖZÜM-2 GÜNCELLEME — T376 (AJAR-resolution-2)

> T376 işçi kaydı · TEK arama dizgisiyle 2024-2026 PFAS exposure-validation update
> figures+supplements only · tam metin/Fig doğrulanmadı → **TASLAK**, iddia üretmez
> İKAME-TAVANI + YÖN-TAVANI uygulandı · ledger/Z/sentez/iddia/INDEX'e dokunulmadı · omurga/T369 yeniden okunmadı

---

## KÜNYE
- **Başlık:** VA-170 cozum-2 2024-2026 PFAS exposure-validation update (tek-sorgu tarama)
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (arama kaydı; aday PMID'ler VERİ'de)
- **Arama dizgisi (TEK, verbatim):** `TITLE_ABS:((PFAS OR GenX) AND TITLE_ABS:(2024 OR 2025 OR 2026) AND TITLE_ABS:(obesity OR adiposity OR validation))`
- **REST URL (verbatim tekrar-üretim):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28PFAS%20OR%20GenX%29%20AND%20TITLE_ABS%3A%282024%20OR%202025%20OR%202026%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20adiposity%20OR%20validation%29%29&format=json&pageSize=25&resultType=lite`
- **hitCount:** 24
- **REST tarihi / Europe PMC sürümü:** 2026-11-05 / v6.9 (`resultType=lite`, `pageSize=25`)
- **Tam metne erişildi mi:** hayır (yalnızca REST lite metadata + başlık düzeyi → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır (Fig/Tab açılmadı; `hasSuppl` bayrağı metadata iz olarak alındı, içerik açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T376-literatür-swarm (VA-170 cozum-2)
- **Not:** `TITLE_ABS` başlık+özet arar; başlık-strict değildir. İç-içe `TITLE_ABS:(2024 OR 2025 OR 2026)` bloğu yıl-filtresi değil metin-eşleşmesidir; bu yüzden `validation` analitik/çevresel-validasyon gürültüsü + `2024` dergi-sayfa/yıl eşleşmesi üretir. İlk-24 ekranı başlık/meta düzeyinde sınıflandı; Fig/Tab hükmü YOK. Abstract cümlesi veri sayılmadı.

## SINIFLANDIRMA
- **D kodu:** D0 (güncelleme/tarama kaydı; tekil deney değil)
- **E kodu:** uygulanamaz · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (Fig açılmadı, oran kurulamadı)
- **İlgili katman(lar):** L-taraması (VA-170 PFAS ekseni, exposure-validation kolu; omurga okunmadı, atama yok)
- **İlgili hipotez kartı/kartları:** atama yok (TASLAK)
- **Rakip model bağlantısı:** yok (TASLAK)

## TASARIM
- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `resultType=lite` (tek sorgu, zincir genişletilmedi)
- **n:** toplam 24 (hitCount) ; taranan 24 (ilk-25 penceresi tamamı; cursor yok) ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı 2026-11-05)
- **Maruziyet / müdahale:** — (PFAS + GenX metin-eşleşmesi; legacy/yeni-nesil ayrımı Fig-dışı yapılamaz)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** Fig/Supplement düzeyinde PFAS×obesity/adiposity exposure-validation joint-verisi veren kayıt sayısı (aynı Fig/Tab/modelde maruziyet-doğrulama + adipozite sonlanımı)
- **Ölçüm yöntemi:** başlık + REST metadata (`pubYear`, `journalTitle`, `pubType`, `isOpenAccess`, `inPMC`, `hasSuppl`, `citedByCount`) — abstract okunmadı, Fig/Tab açılmadı
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)
- **Omurga kilidi:** VA-170 omurgası / T369 yeniden okunmadı.

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı).
- Kural: **figür+supplement only; abstract asla veri değildir** → abstracttan gelen hiçbir cümle veri/iddia sayılmadı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

> figures+supplements only kuralı: aşağıdaki sayılar **başlık/REST-meta** düzeyindedir, Fig/Tab no doğrulanmadı → VERİ bölümü tamamlanmadı (K1 karşılanmadı).

| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **24 isabet (hitCount=24)** | Europe PMC REST, 2026-11-05, `resultType=lite` |
| İlk-pencere taraması | 24 başlık/meta (pencere tamamı, 25'lik sayfa dolmadı) | aynı gün, `resultList.result[0:24]` |
| Fig/Tab düzeyinde doğrulanmış PFAS exposure-validation × obesity/adiposity joint-verisi | **0 (TASLAK — Fig okunmadı)** | bu turda Fig çıkarımı YOK |
| Aynı Fig/Tab/modelde PFAS×adipozite joint-model | **0 doğrulanmış** | eklemli≠ayrı kuralı |

### İlk-25 ekran (24/24 REST başlık/meta; Fig-hükmü YOK, TASLAK)
- Sınıf etiketleri: `DERLEME-BAĞLAM` = PFAS×obesity/adiposite derlemesi (birincil Fig YOK); `PFAS-AYRI` = PFAS maruziyet/asosiasyon (adipozite-validation joint Fig YOK); `VALIDASYON-GÜRÜLTÜ` = analitik/çevresel validasyon (obesity/adiposity YOK); `İLGİSİZ` = sorgu-gürültüsü / başlık-dışı abstract eşleşmesi / text-mine çarpması
- 01 | PMID:42915986 (2026) — PFAS groundwater mobility prediction, EU drinking water — `VALIDASYON-GÜRÜLTÜ` (hasSuppl=Y ama çevresel-model; adipozite YOK)
- 02 | PMID:42418917 (2026) — Method development and validation for neutral PFAS in food packaging, GC-MS — `VALIDASYON-GÜRÜLTÜ` (analitik validasyon; adipozite YOK)
- 03 | PMID:42950666 (2026) — Emerging contaminants reshape legacy contaminants in soils — `İLGİSİZ` (toprak-remediasyon derlemesi)
- 04 | PMID:42673916 (2026) — Spatial validation, national PFAS screening UCMR5 — `VALIDASYON-GÜRÜLTÜ` (spatial validation; adipozite YOK)
- 05 | PMID:42279659 (2026, OA) — QuEChERS LC-MS/MS/HRMS PFAS in food, systematic review — `VALIDASYON-GÜRÜLTÜ` (analitik method derlemesi; hasSuppl=Y ama adipozite YOK)
- 06 | PMID:42437549 (2026) — Spatiotemporal dynamics PFAS ecological risk, Chinese rivers 2011-2024 — `İLGİSİZ` (ekolojik risk)
- 07 | PMID:41406766 (2026) — Association PFAS × adult overweight/obesity/gestational weight gain, scoping review — `DERLEME-BAĞLAM` (VA-170 bağlam derlemesi; birincil Fig YOK → TASLAK aday değil)
- 08 | PPR1195899 (2025 preprint) — Comment on Tokranov groundwater PFAS occurrence — `İLGİSİZ`
- 09 | PMID:42571748 (2026) — Urban biosolids to biochar/nanobiochar, scoping review — `İLGİSİZ`
- 10 | PMID:42836965 (2026) — TFA in grain products, US supermarkets — `PFAS-AYRI` (ultra-kısa-zincir/ikame maruziyet envanteri; adipozite-joint Fig YOK)
- 11 | PPR1148322 (2026 preprint) — Fiber optic drone cable, Ukraine-Russia war — `İLGİSİZ` (text-mine çarpması)
- 12 | PMID:41014993 (2025) — PFAS in atmosphere, fate/methods — `İLGİSİZ`
- 13 | IND609151187 / AGR (2025) — Quantifying PFAS in air emissions, incinerator lab+field — `VALIDASYON-GÜRÜLTÜ` (emisyon ölçüm; adipozite YOK)
- 14 | PMID:42785860 (2026) — β-Cyclodextrin composites wastewater — `İLGİSİZ`
- 15 | PMID:40403365 (2025) — Quantifying PFAS in air emissions (No.13 MED sürümü) — `VALIDASYON-GÜRÜLTÜ` (aynı çalışma çift-kayıt; adipozite YOK)
- 16 | PMID:40412253 (2025) — EDCs as environmental obesogens 2014-2024 overview — `DERLEME-BAĞLAM` (PFAS alt-küme; birincil Fig YOK; citedBy 15)
- 17 | PMID:40341549 (2025) — PFAS × NAFLD Korean adults KoNEHS 2018-2020 cross-sectional — `PFAS-AYRI` (karaciğer-yağlanması kesitsel; obesity-validation joint Fig YOK)
- 18 | PPR1253728 (2026 preprint) — Breathable/thermal clothing high-altitude trekking — `İLGİSİZ` (text-mine çarpması)
- 19 | PPR1045988 (2025 preprint) — PFAS × childhood obesity umbrella review — `DERLEME-BAĞLAM` (preprint umbrella; birincil Fig YOK → TASLAK)
- 20 | PMID:40315548 (2025) — Photocatalytic PFAS removal — `İLGİSİZ`
- 21 | PMID:41653853 (2026) — Groundwater contamination concerns/trends — `İLGİSİZ`
- 22 | PMID:40809751 (2025, OA) — Ovarian dysfunction × environmental toxins SR (hasSuppl=Y) — `İLGİSİZ` (overyan; adipozite YOK)
- 23 | PMID:39558676 (2024) — Vein of Galen/straight sinus angle, prenatal microvascular flow — `İLGİSİZ` (`validation study` pubType çarpması; PFAS/obesity YOK)
- 24 | PMID:38985433 (2024, OA) — Chemical exposures × maternal-child health, ECHO scoping review — `DERLEME-BAĞLAM` (maternal-child; PFAS alt-küme; birincil Fig YOK)
- Özet: `DERLEME-BAĞLAM`=4/24 (No.07,16,19,24); `PFAS-AYRI`=2/24 (No.10,17); `VALIDASYON-GÜRÜLTÜ`=6/24 (No.01,02,04,05,13,15); `İLGİSİZ`=12/24; **başlıkta `GenX` geçen = 0/24**

### EKLEMLİ-satır (ayrı tutulur) — joint-count=0
- Aynı-popülasyonda PFAS-maruziyet-validasyonu × BMI/obesity/adiposity joint-model (aynı kohortta serum-validasyon + adipozite sonlanımını birlikte modelleyen analiz, aynı Fig/Tab/model): **bu 24'lük pencerede doğrulanmış 0; No.07/No.16/No.19/No.24 derlemeleri + No.17 kesitsel NAFLD yan-yana-konması eklemli sayılmaz.**
- **İKAME-TAVANI (uygulandı):** Legacy PFAS düşüşü → GenX/güvenli-ikame okuması YASAK. Bu sorguda başlıkta GenX = 0; No.10 TFA envanteri ikame-maruziyet kaydıdır ama adipozite-bağı Fig-dışıdır → tavan kalkmadı.
- **EKLEMLİ≠AYRI (uygulandı):** Validasyon-adayları (No.01,02,04,05 analitik/spatial) + ayrı-asosiasyonların (No.10,17) yan-yana-konması joint sayılmaz.

- **Dağılım ölçüsü:** verilemedi (Fig yok; SEM/SD çevrimi yapılamadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) kurulamadı — TASLAK
- **Doz–yanıt (K4):** kaç doz seviyesi kurulamadı ; monotonik mi kurulamadı ; eğrinin şekli kurulamadı
- **Zaman seyri:** kurulamadı
- **Etki büyüklüğü (standardize):** hesaplanamadı
- **Dropout / kayıp veri:** kurulamadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok — figür okunmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Verilen TEK sorgu Europe PMC'de 24 hit döndürüyor; ilk-24 taramasında Fig/Supplement düzeyinde PFAS×obesity/adiposity exposure-validation joint-verisi **doğrulanmış 0**. Başlıkta üç bloğu birlikte taşıyan doğrulanmış birincil çalışma yok; 4 derleme-bağlam + 2 PFAS-ayrı kayıt Fig-doğrulamasız TASLAK düzeyinde kalır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** hitCount=24 "PFAS-validasyon güncellemesi var" demek DEĞİLDİR (çoğunluk analitik/spatial validasyon + text-mine gürültüsü); No.07/No.16 derlemeleri PFAS→adiposite etkisi demek DEĞİLDİR (birincil-veri değil); No.17 NAFLD-kesitsel obesity-validasyonu demek DEĞİLDİR; `validation` kelimesi adipozite-ölçüm-validasyonu demek DEĞİLDİR.
- **Nedensellik etiketi (K6):** değerlendirilemez / `hüküm yok` · **Gerekçe:** eklemli figür yok; başlık/metadata taraması nedensellik taşımaz; YÖN-TAVANI altında GEREKLİ/YETERLİ/KATKILI/İZİN-VERİCİ/KORELE dahi verilemez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz · **Gerekçe:** ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı; böbrek-atılım, dağılım-hacmi, diyet-ambalaj karıştırıcısı dışlanamadı).
- **İnsana çeviri mesafesi:** kurulamadı (TASLAK; doz/tür/süre/bağlam farkı Fig-dışı kurulamaz).

## İKAME-TAVANI + YÖN-TAVANI (uygulama kaydı)
- **İKAME-TAVANI:** Legacy PFOA/PFOS düşüşü ≠ toplam-PFAS-yük düşüşü. GenX (HFPO-DA) / kısa-zincir / TFA ikameler PFOA ile 1:1 sayılmadı; potens eşdeğerliği yok; bu sorguda GenX başlığı 0 iken "ikame güvenli/tehlikeli" genelleme yok; No.10 TFA-maruziyet-envenateri adipozite-bağ olarak okunmadı; toplam-PFAS toplaması geçerli sayılmadı.
- **YÖN-TAVANI:** K6 hükmü `hüküm yok` tavanında tutuldu; KORELE dahi verilmedi (eklemli Fig yok); kesitsel serum-PFAS → obesite yönü kurulmadı; analitik-validasyon → insan-adiposite yönü kurulmadı; derleme "association/overview" hükmü etki-hükmüne çevrilmedi.
- **Sonuç:** Bu tavanlar altında VA-170 cozum-2 için doğrulanmış güncelleme sayısı = 0.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) İç-içe `TITLE_ABS:(2024 OR 2025 OR 2026)` bloğu yıl-filtresi değildir; `PUB_YEAR:[2024 TO 2026]` kullanılmadı (tek-sorgu kuralı gereği ek sorgu açılmadı) → 2024-dışı kayıtlar + preprint/çift-kayıt (No.13/15) pencereye girer; (2) `validation` terimi analitik-validasyon gürültüsünü (No.01,02,04,05) ve `validation study` pubType çarpmasını (No.23) çeker; (3) Fig/supplement doğrulaması yok → TASLAK + K12f.
- **İstatistik sorunları:** joint-oran 0/24 (Fig-doğrulanmış); CI/hesap yok; hitCount kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount=24 + tarih (2026-11-05) + PMID/PPR listesi yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.
- **Omurga kilidi:** VA-170 omurgası / T369 yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0; iddia-defteri satır no verilmedi)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler (TASLAK aday, Fig-düzeyi — bu görev dışında):** PMID:41406766 (Obeegadoo 2026 scoping review, Fig/Tab + supplement); PPR1045988 (childhood obesity umbrella preprint, tam metin + Fig); PMID:40341549 (KoNEHS NAFLD kesitsel, Fig/Tab + supplement); PMID:40412253 (EDC obesogen overview, Fig/Tab).
- **Açtığı veri açığı:** PFAS exposure-validation ∩ obesity/adiposity eklemli Fig/Supplement doğrulanmadı (bu sorguda 0/24 doğrulanmış); GenX-başlıklı birincil-validasyon bu pencerede 0/24.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga/T369 yeniden okunmadı; yalnızca bu dosya yazıldı/üzerine yazıldı.*
**Hüküm:** update-found? = ADAY-var (derleme-bağlam 4) / DOĞRULANMIŞ-yok → `update-YOK (Fig/Supplement)` · durum = **TASLAK** · Fig = doğrulanmadı (0 Fig) · K6 = hüküm yok (tavan) · K7 = uygulanamaz
