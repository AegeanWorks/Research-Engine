# ÇALIŞMA KAYDI (TASLAK) — VA-189 prospektif protein + FGF21 TEK-sorgu taraması

> ⚠ TASLAK — Fig/Supplement düzeyinde doğrulanmış prospektif protein→adipozite sayısı YOK (prospective-YOK, Fig-düzeyi). Aşağıdaki sayılar Europe PMC lite (ilk 25) başlık/özet düzeyidir; K1 gereği VERİ sayılmaz, bu kayıttan İDDİA ÜRETİLMEDİ. Tam metin/Fig okunursa taslak kaldırılır.
> Şablon: `99_SABLONLAR/calisma-kaydi.md`. Figür+supplement-dışı sayı VERİ değildir.
> Tavanlar: YÖN-TAVANI (energy-intake ≠ BMI/adipozite) + MEKANİZMA-TAVANI (FGF21-yolu sinyali ≠ protein-maruziyet değişimi) bu kayda uygulandı. TUR T352 / VA-189; ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE
- **Başlık:** VA-189 — prospektif protein + FGF21 TEK arama-dizesi taraması (protein leverage / FGF21 / protein intake + weight/BMI/obesity/adiposity + prospective/cohort/randomized/trial)
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-04
- **DOI / PMID:** yok (tarama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır — yalnızca Europe PMC lite ilk-25 başlık/özet okundu; Fig/Tab okunmadı → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (R1 `hasSuppl:Y` kaydı var ancak supplement-PDF açılmadı; diğer adaylarda `hasSuppl` lite-üstverisinde)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T352-VA-189 worker
- **Arama kaydı (TEK sorgu — verbatim):** Europe PMC REST, 2026-11-04. Sorgu: `TITLE_ABS:(("protein leverage" OR FGF21 OR "protein intake") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial))` → hitCount **1800**
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22protein%20leverage%22%20OR%20FGF21%20OR%20%22protein%20intake%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)%20AND%20TITLE_ABS:(prospective%20OR%20cohort%20OR%20randomized%20OR%20trial)&format=json&pageSize=25&resultType=lite`
- **Tarih damgası:** 2026-11-04 (hitCount anlıktır; indeks değişir). `resultType=lite`, `pageSize=25`; ilk 25 kayıt tarandı. Ek sorgu/EXT_ID/core doğrulama yapılmadı (TEK-sorgu görevi).

## SINIFLANDIRMA
- **D kodu:** **D4 (tavan)** — K12f gereği: Fig/Supplement düzeyinde doğrulanmayan tüm nicel bulgular D4 tavanını aşamaz. Adaylarda kohort/RKÇ + protein-maruziyeti lite-düzeyinde var, Fig/Tab doğrulanmadı → D4.
- **E kodu:** **E3 (tavan)** — maruziyet Fig-düzeyinde ölçülmedi/doğrulanmadı (diyet-öz-bildirim/formüla-protein; doz/maruziyet karşılaştırması kurulamaz) → E3.
- **İlgili katman(lar):** L-kayıt (literatür-varlık taraması; L1–L10 biyoloji katmanına bulgu taşınmaz).
- **İlgili hipotez kartı/kartları:** protein-leverage / FGF21 kartı takibi; bu kayıt H-kartına bulgu taşımaz.
- **Rakip model bağlantısı:** M-PLV (protein-leverage adayı) ayrımı yapılmadı; bu kayıt M-PLV lehine/aleyhine Fig-kanıtı üretmedi.
- **Tavan notu (tüm satırlara uygulanır):** **YÖN-TAVANI** — enerji-alımı/kalori-kompozisyonu farkı ≠ BMI/adipozite-sonlanımı; alım-sonlanımlı kayıtlar (örn. PHENO-Diet) adipozite-kanıtı DEĞİL. **MEKANİZMA-TAVANI** — dolaşım-FGF21 değişimi/yükselmesi ≠ protein-maruziyet değişimi kanıtı; FGF21-sonlanımlı kayıtlar (egzersiz/ilaç→FGF21) protein→adipozite üçlüsü DEĞİL; FGF21-aracılık iddiası Fig-yolu olmadan kurulamaz.

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). Protein-maruziyeti (protein leverage / protein intake / FGF21-bağlamlı) + kilo/BMI/obezite/adipozite-sonlanımı + ileriye-dönük-izlem (prospective/cohort/randomized/trial) üçlüsünü taşıyan adaylar arandı (kesitsel DEĞİL).
- **n:** sorgu-hitCount **1800** + ilk-25 lite dilimi elendi; aday n'ler VERİ'de (lite-başlık düzeyinde).
- **Süre:** tarama-anlık (2026-11-04); aday izlem-süreleri VERİ'de lite-düzeyinde (açılmadı).
- **Maruziyet / müdahale:** yok (tarama). Adayların kendi maruziyeti VERİ'de not edildi (izokalorik-protein-azaltma / yüksek-protein-kilo-verme / formül-protein / egzersiz→FGF21 — sonuncu MEKANİZMA-TAVANI ile elendi).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** aday-içi karşılaştırma VERİ'de ayrı sütunda (izokalorik-kontrol / standart-protein / standart-formül).
- **Randomizasyon:** yok (tarama düzeyi) · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış prospektif protein/FGF21-bağlamlı-maruziyet → kilo/BMI/yağ-değişimi var mı?" → **YOK (prospective-YOK, Fig-düzeyi)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList.result[].pmid/title/pubType/hasSuppl`). Tam-metin/Fig okunmadı. Geri-çekilme taraması yapılmadı (core açılmadı).
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok).

### Tasarım kontrol listesi
Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür taraması).
> Not: bu kayıt prospektif-taraması olduğundan §3.3/§3.4 işletilmedi.

## VERİ  ⟵ *sayılar buraya; yorum yok*

K1 uyarısı: Aşağıdaki sayılar Europe-PMC-lite başlık/özet cümleleridir; lite cümlesi VERİ değildir. Fig/Tab okunmadığı için tüm satırlar D4/E3 tavanında, iddia üretmez. **Her satırda YÖN-TAVANI + MEKANİZMA-TAVANI uygulanmıştır.**

| # | Aday (kaynak) | Tasarım / n (lite; Fig DEĞİL) | Maruziyet (tavanlı) | Sonlanım (lite; Fig DEĞİL) | Mutlak + baz (K8; lite) | YÖN-TAVANI | MEKANİZMA-TAVANI | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|---|
| R1 | Lyster-2026, Obesity, Dietary Protein Reduction During Isocaloric Conditions Reduces Body Weight in Men With Overweight or Obesity | RKÇ (pubType randomized controlled trial); erkek fazla-kilo/obez; izokalorik-koşul | diyet-protein-azaltma (izokalorik) | vücut-ağırlığı | lite'ta sayı yok → K8 kurulamadı (başlık-yönü azalma) | izokalorik-tasarım; serbest-yaşam hiperkalorik protein-leverage hükmüne taşınamaz | FGF21-maruziyeti yok; protein→FGF21 yolu bu lite'ta yok → yol-hükmü YOK | PMID **42299884**, PMCID PMC13422661, `hasSuppl:Y`, `hasPDF:Y` (supplement açılmadı). Lite 2026-11-04 |
| R2 | Eglseer-2026, Nutr J, Is higher protein intake during weight loss interventions in older adults associated with improved outcomes? Secondary analysis of three RCTs | 3 RKÇ'nin sekonder analizi; yaşlı kilo-verme | yüksek-protein-alımı (kilo-verme-içi) | kilo-verme-sonlanımları (lite-detay yok) | lite'ta sayı yok → K8 kurulamadı | kayıp-sonucu iyileşme ≠ alım-nedeni; alım-öngörüsü kurulamaz | FGF21-maruziyeti/yolu yok → yol-hükmü YOK | PMID **41572290**, PMCID PMC12910732, `hasSuppl:N`. Lite 2026-11-04 |
| R3 | Grote-2026/ToMI, Clin Nutr, toddler milk intervention trial: effect of protein content in young child formula on BMI and growth | çok-merkezli RKÇ (bebek-formülü); ToMI | formül-protein-içeriği | BMI/büyüme | lite'ta sayı yok → K8 kurulamadı | bebek-formülü → yetişkin-adipozite taşınamaz; büyüme-sonlanımı adipozite-hükmü DEĞİL | FGF21-maruziyeti/yolu yok → yol-hükmü YOK | PMID **41980293**, `hasSuppl:N`. Lite 2026-11-04 |
| R4 | Li-2026, J Nutr Health Aging, Exercise-induced change in FGF21 and adiponectin and their association with metabolic syndrome in older women: RCT | RKÇ; yaşlı-kadın; egzersiz | egzersiz (protein DEĞİL) | FGF21/adiponektin-değişimi + metabolik-sendrom-ilişkisi | lite'ta sayı yok → K8 kurulamadı | adipozite-değişimi üçlüsü yok (metabolik-sendrom-ilişkisi) → YÖN eler | egzersiz→FGF21 = protein-maruziyeti DEĞİL; yol-sinyali maruziyet-kanıtı DEĞİL → MEKANİZMA eler | PMID **42401082**, PMCID PMC13348046, `hasSuppl:Y` (açılmadı). Lite 2026-11-04 |
| E1–E21 (elenen ilk-25) | D0/yanlış-maruziyet/yanlış-sonlanım/derleme/preprint (Fig'e taşınmadı) | — | — | — | — | YÖN-TAVANI ile elendi: örn. 42884609 PHENO-Diet alım-kompozisyonu (alım≠adipozite); 42250107 ATTICA T2D-insidansı (T2D≠adipozite); 42674362 Becker-kesitsel; 42535295 EPIC-Norfolk sarkopenik-obezite-olasılığı (prevalent + sarkopeni-birleşik) | MEKANİZMA-TAVANI ile elendi: PPR1176487 kanagliflozin→FGF21 (ilaç→FGF21, protein DEĞİL; fare+R KÇ-karışık + preprint); 42639604 yalın-T2D'de yüksek-FGF21 (kesitsel-düzensizlik, maruziyet yok); 42593781 FGF21-santral-erken-püberte (yanlış-sonlanım) | lite-dilim 2026-11-04: derleme (42897091, 42631799, 42279134, 42800365 tinnitus/kreatin), oksidatif-belirteç (42887446 KETO-MINOX), otofaji-kan (42721581), kemik-RKÇ (41553490), diyabet-kohortu (42007503), Down-sendromu (41829952), Nordic-diyet sekonder (41702471), pilot-yaşlı-erkek (42701496) vb. prospektif-protein→adipozite üçlüsünü kurmuyor |

- **Dağılım ölçüsü:** lite-düzeyinde SD/SEM/GA çekilmedi → dağılım-yok sayıldı.
- **Baz değer (baseline) ve mutlak ölçek:** (K8) hiçbir satırda lite-düzeyinde mutlak-ort/baz kurulamadı → K8 Fig-düzeyinde kurulamadı.
- **Doz–yanıt (K4):** kurulamaz (Fig-eğrisi yok).
- **Zaman seyri:** kurulamaz (izlem-ara-ölçüm Fig'de doğrulanmadı).
- **Etki büyüklüğü (standardize):** hesaplanmadı (Fig-SD yok).
- **Dropout / kayıp veri:** yok (tarama; kohort-kayıp Fig-düzeyinde çekilmedi).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1).
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount=1800 geçerlidir, indeks zamanla değişir.
- **Geri çekilme:** çekilmedi (core açılmadı; lite `isRetracted` alanı yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-04 itibarıyla bu TEK-sorguda **Fig/Tab düzeyinde doğrulanmış prospektif protein/FGF21-bağlamlı → kilo/BMI/adipozite sayısı YOK (prospective-YOK, Fig-düzeyi)**. En-yakın 4 aday (R1/R2/R3/R4) lite-düzeyinde prospektif-sinyal/ilişki taşır ancak hiçbiri Fig/Supplement-düzeyinde doğrulanmadı: R1 izokalorik-protein-azaltma→kilo (erkek-RKÇ); R2 yüksek-protein→kilo-verme-sonlanımı (yaşlı-sekonder); R3 formül-protein→bebek-BMI (ToMI); R4 egzersiz→FGF21 (protein-maruziyeti değil).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, prospektif-protein-ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış üçlünün bu tek-sorguda ilk-25 lite-dilimde bulunamadığını gösterir. Başlıktaki "Reduces Body Weight" cümlesinden etki çıkarılamaz (K1). R4'teki FGF21-değişimi protein-alımı kanıtı DEĞİL (MEKANİZMA-TAVANI). PHENO-Diet-tipi alım-kompozisyonu farkı BMI-hükmü DEĞİL (YÖN-TAVANI).
- **Nedensellik etiketi (K6):** **K6-uygulanamaz** (maruziyet-sonuç çifti Fig-düzeyinde yok; nedensellik kurulamaz). R1/R2/R3 tek-başına K6-alsaydı dahi YÖN-tavanında **KORELE** tavanını aşamazdı (R1 izokalorik-kısa; R2 sekonder; R3 bebek-büyüme); R4 KORELE'yi bile kuramaz (maruziyet protein değil).
- **Ters nedensellik kontrolü (K7):** **Değerlendirilemez** (Fig-düzeyinde yön-testi yok; maruziyet-önceliği lite-iddiasından kurulamaz; Mendelian/müdahale-geri-dönüş verisi bu taramada yok). R4 ters-yönlüdür (egzersiz→FGF21), K7'yi kapatmaz.
- **İnsana çeviri mesafesi:** çok-uzak — Fig-doğrulanmış prospektif-protein→adipozite karşılaştırması sıfırdır (Fig-düzeyi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- Lyster-vd. (R1): izokalorik-koşulda diyet-protein-azaltma fazla-kilo/obez erkeklerde vücut-ağırlığını azaltır (başlık-cümlesi). Uyum: değerlendirilemez (tam-metin/Fig okunmadı).
- Eglseer-vd. (R2): yaşlılarda kilo-verme-müdahalelerinde yüksek-protein-alımı daha-iyi-sonlanımla ilişkili olabilir (başlık-sorusu). Uyum: değerlendirilemez (Fig okunmadı).
- Grote-vd./ToMI (R3): küçük-çocuk-formülünde protein-içeriği BMI/büyümeyi etkiler (başlık-cümlesi). Uyum: değerlendirilemez (Fig okunmadı).
- Li-vd. (R4): egzersiz-uyarılı FGF21/adiponektin-değişimi yaşlı-kadınlarda metabolik-sendromla ilişkili (başlık-cümlesi). Uyum: değerlendirilemez (Fig okunmadı; protein-sorusuna cevap vermez).
- Elenen E-dilimi yazar-iddiaları bu kaydın konusu dışındadır; uyum-değerlendirmesi yapılmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Ana-sorgu TITLE_ABS-kısıtlıdır; başlık/özette geçmeyen kohort-BMI-verisini kaçırır. (2) 1800 isabetin yalnızca ilk-25 lite-dilimi elendi; 1775 isabet tek-tek elenmedi. (3) R1 izokalorik-erkek-kısa; R2 sekonder-analiz; R3 bebek-formülü; R4 protein-maruziyeti yok — dördü de protein-leverage→serbest-yaşam-adipozite üçlüsü DEĞİL. (4) FGF21-terimi OR-yükü gürültülüdür (ilaç/egzersiz→FGF21 + kesitsel-FGF21 kayıtları ilk-25'i doldurur). (5) Core/EXT_ID doğrulama + geri-çekilme taraması yapılmadı (TEK-sorgu sınırı).
- **İstatistik sorunlar:** hitCount anlıktır; lite-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon-beyanı çekilmedi (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** sorgu-dizesi + REST-URL + tarih birebir verildi; aynı REST ile tekrarlanabilir. Ancak indeks değişir; hitCount 2026-11-04 anlıktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK; iddia-defterine satır yazılmadı — görev yasağı: ledger/Z/sentez/iddia/INDEX'e dokunulmadı).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmadı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (görev TEK-arama ile sınırlı; yeni okuma önerilmedi).
- **Açtığı veri açığı:** (1) R1-tam-metin Fig/Tab'de izokalorik-protein-azaltma→kilo mutlak+baz+supplement doğrulanması + FGF21-ölçümü var mı; (2) R2-üç-RKÇ sekonder-analizinde protein-kantil mutlak-kilo-bazı; (3) R3-ToMI tam-metninde formül-protein→BMI Fig-tablosu; (4) FGF21-aracılı protein-leverage için bazal-protein→izlem-FGF21→izlem-adipozite üçlü Fig-kohortu (bu sorguda Fig-düzeyinde bulunamadı).
