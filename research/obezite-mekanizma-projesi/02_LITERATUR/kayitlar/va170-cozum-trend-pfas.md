# VA-170 ÇÖZÜM — PFAS Trend Güncelleme (T369 AJAR)

> T369 swarm işçisi — tek sorgu kaydı. Figür+supplement only; abstract asla kullanılmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Durum: **TASLAK** (tam metin/figür doğrulanmadı → iddia üretmez).

---

## KÜNYE
- **Başlık:** VA-170 PFAS trend update — joint (trend ∩ obesity/BMI) taraması
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (arama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (Fig/Tab açılmadı; `hasSupp` bayrağı REST-meta iz olarak alındı, içerik açılmadı) → **TASLAK + K12f**
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T369-literatür-swarm (VA-170)
- **Arama dizesi (verbatim, tek sorgu):** `TITLE_ABS:(PFAS AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(PFAS%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25&resultType=core`
- **hitCount:** 19
- **REST tarihi:** 2026-11-04 (Europe PMC v6.9, `resultType=core`, `pageSize=25`)
- **Not:** `TITLE_ABS` başlık+özet arar; başlık-strict değildir. Bu yüzden ilk-25 ekranı başlık/meta düzeyinde sınıflandı; Fig/Tab hükmü YOK. Abstract cümlesi veri sayılmadı.

## SINIFLANDIRMA
- **D kodu:** D0 — arama kaydı (tek çalışma sınıflaması yok; TASLAK)
- **E kodu:** — · **Gerekçe:** doz yok; oran hesaplanmadı (Fig açılmadı)
- **İlgili katman(lar):** L-taraması (VA-170 PFAS ekseni, trend kolu)
- **İlgili hipotez kartı/kartları:** — (joint doğrulanmadı → kart bağlanmadı; omurga kilidi)
- **Rakip model bağlantısı:** —
- **K1:** Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi.

## TASARIM
- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `resultType=core`
- **n:** toplam 19 ; taranan 19 (ilk-25 penceresi tamamı; cursor yok) ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı)
- **Maruziyet / müdahale:** — (PFAS; legacy + yeni-nesil ayrımı Fig-dışı yapılamaz)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** joint-count = başlıkta üç bloğu izleyen + figür/supplementte trend ∩ obesity/BMI'yi EKLEMLİ veren kayıt sayısı
- **Ölçüm yöntemi:** başlık + REST metadata (`inPMC`, `isOpenAccess`, `hasPDF`) — abstract okunmadı, Fig/Tab açılmadı
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)
- **Omurga kilidi:** VA-170 omurgası YENİDEN OKUNMADI.

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı).
- Kural: **figür+supplement only; abstract asla veri değildir** → abstracttan gelen hiçbir cümle veri sayılmadı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **19 isabet (hitCount=19)** | Europe PMC REST, 2026-11-04, `resultType=core` |
| İlk-pencere taraması | 19 başlık/meta (pencere tamamı) | aynı gün, `resultList.result[0:19]` |
| Fig/Tab düzeyinde doğrulanmış PFAS serum-trendi | **0 (TASLAK — Fig okunmadı)** | bu turda Fig çıkarımı YOK |
| Aynı-popülasyonda PFAS×adipozite joint-model (aynı Fig/Tab/model) | **0 doğrulanmış (TASLAK aday 2)** | ayrı-satır, eklemli≠ayrı kuralı — joint-count=0 |

### İlk-25 ekran (REST başlık/meta; Fig-hükmü YOK, TASLAK)
- Sınıf etiketleri: `JOINT-ADAY` = başlıkta trend + overweight/obesity/BMI birlikte geçiyor (Fig-doğrulamasız aday); `PFAS-AYRI` = PFAS×metabolik/kohort asosiasyonu (trend-eğrisiyle birleştirme YOK); `TREND-AYRI` = PFAS temporal-trend (adipozite-joint Fig YOK); `İLGİSİZ` = sorgu-gürültüsü / eşleşme başlık-dışı abstracttan
- 01 | PMID:41967749 (2026) — PFAS + incident metabolic syndrome, SWAN midlife women — `PFAS-AYRI` (trend Fig YOK)
- 02 | PMID:40490542 (2025, OA) — longitudinal + cross-sectional PFAS + kidney function — `PFAS-AYRI` (trend kelimesi longitudinal-takip; obesity-joint Fig YOK)
- 03 | PMID:39319151 (2024, OA) — Sex and obesity influence PFAS-lean body mass, NHANES 2011-2018 — `JOINT-ADAY` (başlıkta obesity VAR; trend-eğrisi Fig-doğrulamasız → TASLAK; joint Fig YOK)
- 04 | PMID:39260512 (2024) — Metabolic changes + PFAS exposure in firefighters, pilot — `PFAS-AYRI` (trend YOK)
- 05 | PMID:41023872 (2025, OA) — causal effects of exposure mixtures, generalized propensity score method — `İLGİSİZ` (metodoloji; PFAS/trend/obesity başlık-dışı eşleşme)
- 06 | PMID:37561199 (2023) — Serum PFAS + growth/development US adolescents — `PFAS-AYRI` (kesit; trend YOK)
- 07 | PMID:38423340 (2024) — serum PFAS mixtures + lipid levels, Jinan cross-sectional — `PFAS-AYRI` (trend YOK)
- 08 | PMID:39195715 (2024, OA) — PFAS vs pregnancy/live birth numbers — `İLGİSİZ` (trend/obesity-joint YOK)
- 09 | PMID:38377901 (2024) — liver cancer effect on PFAS accumulation/transport — `PFAS-AYRI` (mekanistik; trend YOK)
- 10 | PMID:36965679 (2023) — PFAS early pregnancy + GDM nested case-control — `PFAS-AYRI` (trend YOK)
- 11 | PMID:35399113 (2022) — PFAS + incident diabetes SWAN — `PFAS-AYRI` (prospektif asosiasyon; trend YOK)
- 12 | PPR:PPR411409 (2021, preprint) — chlorinated polyfluorinated ether sulfonic acids + overweight/obesity — `PFAS-AYRI` (ikame-PFAS kesit; trend YOK → İKAME-TAVANI adayı, Fig YOK)
- 13 | PMID:34333293 (2021) — Temporal trends of PFAS among adults with overweight and obesity, DPP + NHANES — `JOINT-ADAY` (başlıkta temporal-trend + overweight/obesity VAR; Fig/n/dönem doğrulanmadı → TASLAK; joint Fig YOK)
- 14 | PMID:33984575 (2021) — PFAS early pregnancy + glucose/GDM prospective — `PFAS-AYRI` (trend YOK)
- 15 | PMID:31931806 (2020, OA) — PFAS + blood lipids/apolipoproteins, POUNDS-lost — `PFAS-AYRI` (kesit/lipid; trend YOK)
- 16 | PMID:29758015 (2018, OA) — Determinants and Temporal Trends of PFAS in pregnant women, Hokkaido — `TREND-AYRI` (temporal-trend VAR; adipozite-joint Fig YOK → eklemli DEĞİL)
- 17 | PMID:36673742 (2023, OA) — Psychological First Aid e-Orientation, Muntinlupa — `İLGİSİZ` (PFA kısaltma çarpması; PFAS/obesity/trend YOK)
- 18 | PMID:30731307 (2019) — PFAS + PCOS infertility — `İLGİSİZ` (trend/obesity-joint YOK)
- 19 | PMID:27003842 (2016) — PFAS in older male anglers, Wisconsin — `PFAS-AYRI` (kesit envanter; trend YOK)
- Özet: `JOINT-ADAY`=2/19 (No.03,13 — ikisi de Fig-doğrulamasız TASLAK); `TREND-AYRI`=1/19 (No.16); `PFAS-AYRI`=12/19; `İLGİSİZ`=4/19 (No.05,08,17,18)

### EKLEMLİ-satır (ayrı tutulur) — joint-count=0
- Aynı-popülasyonda PFAS-trendi × BMI/obezite joint-model (aynı kohortta serum-trend + adipozite sonlanımını birlikte modelleyen analiz, aynı Fig/Tab/model): **bu 19'luk pencerede doğrulanmış 0; No.13 (DPP+NHANES overweight/obese temporal-trend) + No.03 (NHANES 2011-2018 obesity-stratified PFAS-lean mass) yan-yana-konması eklemli sayılmaz.**
- **İKAME-TAVANI (uygulandı):** Legacy PFAS düşüşü → yeni-nesil (GenX/Cl-PFESA, No.12 preprint dahil) güvenli okuması YASAK. İkame-PFAS için ayrı serum-trendi + ayrı doz-aralığı + Fig-düzeyi adipozite-bağı gerekir; bu kayıtta Fig açılmadı → tavan kalkmadı.
- **EKLEMLİ≠AYRI (uygulandı):** Trend-adayları (No.13,16) + ayrı-asosiasyonların (No.01,03,11,15) yan-yana-konması joint sayılmaz.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Verilen tek sorgu Europe PMC'de 19 hit döndürüyor; ilk-19 taramasında başlıkta üç bloğu birlikte taşıyan **2 TASLAK aday** var (No.13 DPP+NHANES overweight/obese temporal-trend; No.03 NHANES obesity-stratified). Fig/Tab doğrulanmış trend YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** 2 aday, PFAS-trend varlığı demek DEĞİLDİR (Fig-dışı); trend varlığı adipozite-etkisi demek DEĞİLDİR; hitCount=19 tek başına kanıt değildir.
- **MARUZİYET/İKAME-TAVANI (uygulandı):** Uygulanacak Fig kaydı yok. `kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat` doldurulamaz → TASLAK. Yeni-nesil PFAS tavanı bu kayıtta hükme bağlanmadı.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde trend + obesity/BMI'yi birlikte verirse sayılır. Bu taramada doğrulanmış aday yok → **joint-count 0/19 (TASLAK aday 2)**.
- **Nedensellik etiketi (K6):** değerlendirilemez / `hüküm yok` — gerekçe: eklemli figür yok; başlık taraması nedensellik taşımaz.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı; böbrek-atılım, dağılım-hacmi/sequestrasyon, sağkalım yanlılığı dışlanamadı).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) `TITLE_ABS` başlık+özet arar; 4 İLGİSİZ (metodoloji/PFA-kısaltma/pregnancy/PCOS) abstract-eşleşme gürültüsüdür — tek-sorgu kuralı gereği ek sorgu açılmadı; (2) Fig/supplement doğrulaması yok → TASLAK + K12f.
- **İstatistik sorunları:** joint-oran 0/19 (aday 2 TASLAK); CI/hesap yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount=19 + tarih (2026-11-04) + PMID listesi yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.
- **Omurga kilidi:** VA-170 omurgası yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler (TASLAK aday, Fig-düzeyi):** PMID:34333293 (Lin 2021, DPP+NHANES overweight/obese temporal-trend, Fig/Tab + n/dönem + mutlak GM); PMID:39319151 (Jia 2024, NHANES 2011-2018 obesity-stratified lean-mass, Fig/Tab + supplement); PMID:29758015 (Hokkaido temporal-trend, Fig-dışı trend kolu).
- **Açtığı veri açığı:** PFAS trend ∩ obesity/BMI eklemli figür/supplement doğrulanmadı (bu sorguda 0/19 doğrulanmış; 2 TASLAK aday); başlık-dışı tarama bu kaydın kapsamı dışında bırakıldı.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va170 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
