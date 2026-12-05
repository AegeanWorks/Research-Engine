# VA-195 ÇÖZÜM-4 — TREND MAKRO TARAMASI (T387)

> **TASLAK** — Figür/supplement doğrulanmadı; abstract kanıt olarak kullanılmadı. Yalnızca toplama (gather-only).
> **Kural:** figures+supplements only, never abstracts. Abstract cümleleri VERİ değildir.
> **Kapsam:** Exactly ONE search string (aşağıda). DAĞILIM-TAVANI + EKLEMLİ≠AYRI uygulandı.
> Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.

---

## ARAMA KÜNYESİ

- **Tur:** T387 VA-195 AJAR-resolution-4 — macro trend update
- **Tek arama stringi (verbatim, exactly ONE):**
  - `TITLE_ABS:(("macronutrient preference" OR wanting) AND TITLE_ABS:(trend OR distribution) AND TITLE_ABS:(obesity))`
- **REST URL (Europe PMC, canonical):**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22macronutrient%20preference%22%20OR%20wanting%29%20AND%20TITLE_ABS%3A%28trend%20OR%20distribution%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 12
- **Tarih / kaydeden:** 2026-11-05 / T387 swarm-worker (cozum4-trend-makro)
- **Europe PMC version:** v6.9, `resultType=core`, `pageSize=25`, `synonym=false`
- **Tam metne erişildi mi:** hayır (bu kayıt için Fig taraması yapılmadı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md`

## DAĞILIM-TAVANI + EKLEMLİ≠AYRI

- **DAĞILIM-TAVANI:** İlk-25 ile sınırlı; 25 dışı tarama yok, zincir-atıf genişletmesi yok, yeni string yok. Abstract cümlesi ölçüm değildir; yalnızca Fig/Tab sayıları VERİ'dir. Ölçümsüz kayıt TASLAK kalır. Bu turda Fig açılmadı → dağılım (SD/SE/IQR/aralık + mutlak ölçek + bireysel dağılım) kurulamadı → tavan kalkmadı.
- **Üç "distribution" anlamı karıştırılmaz:** (a) öğün-bileşimi dağılımı (makro %), (b) kişiler-arası dağılım (varyans/aralık), (c) temporal trend. (a)'nın varlığı (b) veya (c) demek DEĞİLDİR. Tavan yalnızca (b)'yi Fig/Tab'da veren kayıtla kalkar.
- **EKLEMLİ≠AYRI:** Joint = makro-tercih/wanting trend-dağılımı İLE obezite/adipozitenin AYNI Fig/Tab/modelde eklemli verilmesi (örn. aynı kohortta makro-% trend eğrisi + obezite kategorisi joint dağılımı, wanting-trend × BMI joint plot). Ayrı marjinallerin (sadece makro N + ayrı obezite prevalansı, joint dağılım yok) yan-yana-konması sayılmaz.
- **Figür kuralı:** Başlık/meta taraması yalnızca aday listesidir; K6/K7 ve joint-count yalnızca Fig/Tab ile doğrulanır. Fig yok → joint-verified = 0.

---

## KÜNYE

- **Başlık:** VA-195 cozum4 trend-makro taraması (macronutrient preference / wanting trend update)
- **Yazarlar / yıl / dergi:** — (tarama kaydı, tek makale değil)
- **DOI / PMID:** — (tarama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır → **TASLAK**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T387

## SINIFLANDIRMA

- **D kodu:** D0 (tarama kaydı; çalışma sınıflaması yok)
- **E kodu:** — · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** — (VA-195 omurgası okunmadı; gather-only)
- **İlgili hipotez kartı/kartları:** — (gather-only, atama yok)
- **Rakip model bağlantısı:** — (yok)

## TASARIM

- **Model sistemi:** N/A (literatür taraması, Europe PMC REST `search`)
- **n:** toplam 12 ; taranan 12 (ilk-25 penceresi tamamı; cursor yok) ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı)
- **Maruziyet / müdahale:** — (tarama)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** joint-count (Fig-verified)
- **Ölçüm yöntemi:** başlık + REST metadata (`isOpenAccess`, `inPMC`, `hasPDF`) — abstract okunmadı, Fig/Tab açılmadı
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz; tarama kaydı)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):
- [ ] yok (literatür taraması)

Hücre çalışması ise (§3.4):
- [ ] yok (literatür taraması)

- Kural: **figür+supplement only; abstract asla veri değildir** → abstracttan gelen hiçbir cümle veri sayılmadı.

## ARAMA — TEK SORGU (exactly ONE search string)

- **Kullanılan sorgu (verbatim, tek sorgu; başka sorgu çalıştırılmadı):**
  `TITLE_ABS:(("macronutrient preference" OR wanting) AND TITLE_ABS:(trend OR distribution) AND TITLE_ABS:(obesity))`
- **REST URL (encode edilmiş):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22macronutrient%20preference%22%20OR%20wanting%29%20AND%20TITLE_ABS%3A%28trend%20OR%20distribution%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **Tarih (UTC):** 2026-11-05
- **hitCount:** 12 (`version 6.9`, `resultList.result[0:12]`)
- **Not:** `TITLE_ABS` başlık+özet arar; başlık-strict değildir. Bu yüzden ilk-12 ekranı başlık/meta düzeyinde sınıflandı; Fig/Tab hükmü YOK. Abstract cümlesi veri sayılmadı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (yok — figures+supplements only; abstract'tan sayı alınmadı) |  |  |  |  |  |  |

- **Dağılım ölçüsü:** belirtilmemiş (Fig açılmadı; SEM→SD dönüşümü yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — yok; Fig yok)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___
- **Zaman seyri:** ___ (Fig yok)
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** — (figür okunmadı; abstract'tan okuma yapılmadı)

**Özet sayılar:**
- REST hitCount: 12 (2026-11-05)
- Ekranlanan: 12/12 (pencere tamamı; 25 eşiğinin altında, cursor yok)
- **joint-count (Fig-verified, EKLEMLİ): 0**
- joint-aday (başlık-düzeyi, kanıt değil): 1 — Fig beklenir

### İlk-25 ekran (REST başlık/meta; Fig-hükmü YOK, TASLAK)

- Sınıf etiketleri: `JOINT-ADAY` = başlıkta makro-tercih/wanting + trend/distribution + obesity birlikte geçiyor (Fig-doğrulamasız aday); `WANTING-AYRI` = wanting/food-reward kolu (makro-trend joint Fig YOK); `MAKRO-AYRI` = makro-alım kolu (trend/obesity joint Fig YOK); `TREND-AYRI` = temporal-trend/weight-evolution (makro-wanting joint Fig YOK); `İLGİSİZ` = sorgu-gürültüsü / eşleşme başlık-dışı abstracttan
- 01 | PMID:41287584 (2025) DOI:10.1210/endocr/bqaf176 — Whole-brain Mapping Reveals Diet-dependent Neuronal Activation and Selective Resistance to Exogenous FGF21 — `İLGİSİZ` (başlıkta üç blok yok; FGF21/brain-mapping; trend/distribution/obesity/wanting başlık-dışı eşleşme)
- 02 | PMID:37774844 (2023) DOI:10.1016/j.appet.2023.107063 — The energy content of meals with a similar macronutrient distribution may have a greater impact on appetite sensations than food preferences in adolescents with obesity: A secondary analysis — `JOINT-ADAY` (başlıkta macronutrient-distribution + food-preferences + obesity VAR; ikinci blok `distribution` ile karşılanıyor; temporal-trend eğrisi Fig-doğrulamasız → TASLAK; joint Fig YOK)
- 03 | PMID:38376518 (2024) DOI:10.1007/s00394-024-03348-4 — The association between obesity severity and food reward in adolescents with obesity: a one-stage individual participant data meta-analysis — `WANTING-AYRI` (food-reward/obesity VAR; makro-distribution/trend Fig YOK)
- 04 | PMID:38608946 (2024) DOI:10.3168/jds.2023-23977 — Graduate Student Literature Review: A systematic review of articles influencing United States retail cheese packaging, labeling, and market trends — `İLGİSİZ` (market-trends; makro-wanting/obesity joint YOK; başlık-dışı eşleşme)
- 05 | PMID:36414146 (2023) DOI:10.1016/j.appet.2022.106384 — A comparison of meal-related appetite, food reward and eating behaviour traits in people with and without spinal cord injury — `WANTING-AYRI` (food-reward VAR; makro-trend/obesity joint Fig YOK)
- 06 | PMID:35276808 (2022, OA, PMC:Y, hasPDF:Y) DOI:10.3390/nu14030449 — Food Reward after Bariatric Surgery and Weight Loss Outcomes: An Exploratory Study — `WANTING-AYRI` (food-reward + weight-loss; makro-distribution-trend joint Fig YOK)
- 07 | PPR:PPR441239 (preprint, DOI:10.20944/preprints202201.0055.v1) — Alterations in Food Reward Regarding Bariatric Surgery Type and Weight Loss Outcomes: An Exploratory Study — `WANTING-AYRI` (No.06'nın preprint-çifti; trend-makro joint YOK)
- 08 | PMID:34620519 (2022) DOI:10.1016/j.pec.2021.09.031 — How to talk with patients about weight? Viewpoints of 1697 individuals with overweight and obesity — `İLGİSİZ` (tutum/görüş çalışması; makro-wanting/trend joint YOK)
- 09 | PPR:PPR496462 (preprint, DOI:10.1101/2022.05.18.492424) — Non-invasive vagus nerve stimulation in a hungry state decreases heart rate variability and wanting of a palatable drink — `WANTING-AYRI` (akut wanting-deneyi; makro-distribution/obesity-trend joint YOK)
- 10 | PMID:31980285 (2020, PMC:Y) DOI:10.1016/j.drugalcdep.2020.107859 — Effects of lorcaserin on oxycodone self-administration and subjective responses in participants with opioid use disorder — `İLGİSİZ` (opioid/lorcaserin; makro-trend/obesity joint YOK)
- 11 | PMID:17684199 (2007) DOI:10.1093/ajcn/86.2.308 — Methylphenidate reduces energy intake and dietary fat intake in adults: a mechanism of reduced reinforcing value of food? — `MAKRO-AYRI/WANTING-AYRI` (dietary-fat + reinforcing-value VAR; trend/distribution/obesity joint Fig YOK)
- 12 | PMID:21920157 (2011) — Weight evolution and perceptions of adults living with HIV following initiation of antiretroviral therapy in a South African urban setting — `TREND-AYRI` (weight-evolution VAR; makro-wanting/obesity joint Fig YOK)
- Özet: `JOINT-ADAY`=1/12 (No.02 — Fig-doğrulamasız TASLAK); `WANTING-AYRI`=5/12 (No.03,05,06,07,09) + No.11 kısmi; `TREND-AYRI`=1/12 (No.12); `MAKRO-AYRI`=1/12 (No.11); `İLGİSİZ`=4/12 (No.01,04,08,10)

### EKLEMLİ-satır (ayrı tutulur) — joint-count=0

- Aynı-popülasyonda makro-tercih/wanting-trend × obezite joint-modeli (aynı kohortta makro-%/wanting-trend + adipozite sonlanımını birlikte modelleyen analiz, aynı Fig/Tab/model): **bu 12'lik pencerede doğrulanmış 0; No.02 (adölesan-obezitede benzer-makro-dağılımlı öğünler + iştah-duyuları, sekonder analiz) tek-başına eklemli sayılmaz — temporal-trend eğrisi + kişiler-arası dağılım Fig'i yok.**
- **DAĞILIM-TAVANI (uygulandı):** Öğün-bileşimi `distribution` (No.02'deki benzer-makro-dağılım) kişiler-arası varyans/aralık yerine konamaz. SD/SE/IQR + mutlak ölçek + bireysel dağılım Fig/Tab'da görülmeden tavan kalkmaz; bu kayıtta Fig açılmadı → tavan kalkmadı.
- **EKLEMLİ≠AYRI (uygulandı):** Wanting-kolu (No.03,05,06,09,11) + trend-kolu (No.12) + makro-kolu (No.02,11) yan-yana-konması joint sayılmaz.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Verilen tek sorgu Europe PMC'de 12 hit döndürüyor; ilk-12 taramasında başlıkta üç bloğu birlikte taşıyan **1 TASLAK aday** var (No.02, benzer-makro-dağılımlı öğünler + food-preferences + adolescents-with-obesity). Fig/Tab doğrulanmış makro-trend YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** 1 aday, makro-trend varlığı demek DEĞİLDİR (Fig-dışı); wanting varlığı makro-tercih-trendi demek DEĞİLDİR; `distribution` kelimesi kişiler-arası dağılım demek DEĞİLDİR (No.02'de öğün-bileşimi anlamında); hitCount=12 tek başına kanıt değildir.
- **DAĞILIM-TAVANI (uygulandı):** Uygulanacak Fig kaydı yok. `dağılım ölçüsü = ___ ; mutlak ölçek = ___ ; bireysel aralık = ___` doldurulamaz → TASLAK.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde makro/wanting-trend + obeziteyi birlikte verirse sayılır. Bu taramada doğrulanmış aday yok → **joint-count 0/12 (TASLAK aday 1)**.
- **Nedensellik etiketi (K6):** verilemez / `hüküm yok` — gerekçe: eklemli figür yok; başlık taraması nedensellik taşımaz (GEREKLİ/YETERLİ/KATKILI/İZİN VERİCİ/KORELE verilemez).
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı; iştah↔alım yönü, sağkalım/seçim yanlılığı dışlanamadı).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** (1) `TITLE_ABS` başlık+özet arar; 4 İLGİSİZ (FGF21-brain-mapping/cheese-market/patient-viewpoints/lorcaserin-oxycodone) abstract-eşleşme gürültüsüdür — tek-sorgu kuralı gereği ek sorgu açılmadı; (2) Fig/supplement doğrulaması yok → TASLAK + K12f; (3) `distribution` çok-anlamlılığı (öğün-bileşimi vs kişiler-arası varyans vs temporal-trend) başlık taramasında ayrışmaz.
- **İstatistik sorunları:** joint-oran 0/12 (aday 1 TASLAK); CI/hesap yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount=12 + tarih (2026-11-05) + PMID listesi yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.
- **Omurga kilidi:** VA-195 omurgası yeniden okunmadı; T373/T358 kayıtları okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler (TASLAK aday, Fig-düzeyi):** PMID:37774844 (Moore 2023, benzer-makro-dağılımlı öğünler + food-preferences + adolescents-with-obesity, Fig/Tab + n/dağılım + mutlak EI); PMID:38376518 (Moore 2024, IPD food-reward × obesity-severity, wanting-kolu Fig); PMID:35276808 (Guyot 2022, bariatric food-reward + weight-loss, OA/PMC Fig erişilebilir).
- **Açtığı veri açığı:** Makro-tercih/wanting trend ∩ obesity eklemli figür/supplement doğrulanmadı (bu sorguda 0/12 doğrulanmış; 1 TASLAK aday); başlık-dışı tarama bu kaydın kapsamı dışında bırakıldı.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va195 kayıtları ve T373/T358 yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
