# VA-171 2024–2026 Güncelleme — Tek Pencere Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-171 güncelleme (tek arama-dizesi görevi)
- Kapsam: YALNIZCA 2024–2026 yeni-pencere taraması. T255 omurgası YENİDEN OKUNMADI. Defter/ledger/Z-skor/sentez işlem YOK.
- Ana sorgu (Europe PMC REST, `resultType=lite`):
  `(antipsychotic OR antidepressant OR psychotropic) AND TITLE_ABS:(weight OR BMI OR obesity) AND PUB_YEAR:[2024 TO 2026]`
- Ana sorgu izi: `hitCount=4090`, `pageSize=5`, `sort=CITED desc`, `2026-11-04` çalıştı. CITED-sıralı ilk 5 genel (AHA istatistik vb.) — VA-171 Fig-adayı DEĞİL (gürültü kaydı).
- Odak alt-sorgular (aynı gün, REST/lite):
  - `olanzapine semaglutide weight AND PUB_YEAR:[2024 TO 2026]` → `hitCount=168`
  - `antidepressant weight gain BMI AND PUB_YEAR:[2024 TO 2026]` → `hitCount=1303`
  - `antipsychotic weight gain meta-analysis AND PUB_YEAR:[2024 TO 2025]` → `hitCount=1099`
- Doğrulama: Aşağıdaki PMID'ler Europe PMC REST `search` (lite/core) ile tekil döndü; `pubType` içinde `retraction / retracted / withdrawal` YOK. Geri çekilme notu arandı, bulunamadı.

## SINIFLANDIRMA
- Tür: Literatür pencere-taraması kaydı (Fig-düzeyi aday taraması).
- VA-171 bağlamı: psikotrop-kilo güncellemesi + GLP-1-çağı psikiyatri-kilo-yönetimi dahil.
- Karar: Pencere BOŞ DEĞİL — Fig-düzeyi adaylar var (aşağıda 5 aday). Tam metin Fig-çıkarımı BU kayıtta yapılmadı.

## TASARIM
- Kaynak: Europe PMC REST `webservices/rest/search?query=...&format=json&resultType=lite`.
- Strateji: Geniş ana sorgu (isabet/dönen kontrolü) + 3 daraltılmış odak sorgusu (olanzapin+semaglutid / antidepresan-kilo / 2024–2025 meta-analiz).
- PMID doğrulama: Her aday `id/pmid/doi/journal/pubYear/firstPublicationDate` ile REST'ten doğrulandı.
- Geri çekilme taraması: `pubType`, `journalTitle`, Europe PMC kaydında çekilme işareti kontrolü. Seçili adaylarda çekilme kaydı yok.
- Limit: Başlık/özet düzeyi; tam metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı.

## VERİ
1. Lappin JM ve ark. (2026) Schizophr Res. 296:19-28. **PMID: 42372344** — `firstPublicationDate: 2026-06-30`. DOI: `10.1016/j.schres.2026.06.021`. Başlık: "Weight loss and gut microbial changes associated with semaglutide among people living with schizophrenia receiving clozapine or olanzapine: An open-label 24-week semaglutide intervention and 76-week trial." Tasarım: açık-etiketli girişim. İlaç: klozapin/olanzapin + semaglutid.
2. Trott M ve ark. (2026) BJPsych Open. 12(3):e147. **PMID: 42179170** — PMCID: `PMC13202607`. DOI: `10.1192/bjo.2026.12001`. Başlık: "The safety and efficacy of semaglutide in people with schizophrenia spectrum disorders: systematic review and meta-analysis of randomised controlled trials." Tasarım: SR+MA (RCT).
3. Buczkowska A ve ark. (2026) Cureus. 18(8):e114435. **PMID: 42730175** — PMCID: `PMC13568719`. DOI: `10.7759/cureus.114435`. Başlık: "GLP-1 and GIP/GLP-1 Receptor Agonists for Antipsychotic-Induced Weight Gain: A Narrative Review."
4. Smith ECC ve ark. (2025) JAMA Psychiatry. 82(10):977-991. **PMID: 40864439** — PMCID: `PMC12392150`. DOI: `10.1001/jamapsychiatry.2025.2240`. Başlık: "Antipsychotic Drugs and Dysregulated Glucose Homeostasis: A Systematic Review and Meta-Analysis." `citedByCount: 11`.
5. Seiter HT ve ark. (2025) Int J Bipolar Disord. 13:33. **PMID: 41288798** — PMCID: `PMC12647513`. DOI: `10.1186/s40345-025-00397-4`. Başlık: "Weight gain under antipsychotic and mood stabilizing treatment: a narrative review about mechanisms and future options." `citedByCount: 5`.
- Antidepresan eki (Fig-dışı, bağlam): Śnieżek J ve ark. (2026) Nutrients. 18(18):2940. **PMID: 42796923**. "Weight Gain During SSRI Therapy: The Potential Role of the Gut Microbiota — A Narrative Review and Mechanistic Hypothesis."

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde psikotrop-kilo güncellemesi VAR.
- GLP-1-çağı psikiyatri-kilo-yönetimi çalışmaları VAR: en az 1 açık-etiketli semaglutid girişimi (42372344) + 1 RCT-derlemesi SR+MA (42179170) + 2 anlatı derlemesi (42730175, 42792699 ek).
- En güçlü Fig-adayları: **42372344** (birincil girişim verisi) ve **40864439** (JAMA Psychiatry SR+MA) ve **42179170** (semaglutid SR+MA). Bunlar VA-171 Fig-çıkarımına aday; sayısal çıkarım bu kayıtta YOK.
- T255 ile karşılaştırma YAPILMADI (görev yasağı).

## YAZAR İDDİASI
- 42372344: Klozapin/olanzapin alanlarda semaglutid kilo kaybı + bağırsak mikrobiyal değişimle ilişkili (yazar iddiası; etki büyüklüğü bu kayıtta çıkarılmadı).
- 42179170: Şizofreni spektrumunda semaglutid etkililik/güvenlilik RCT kanıtını havuzluyor (yazar iddiası SR+MA).
- 42730175: GLP-1/GIP agonistleri antipsikotik-kaynaklı kilo alımında seçenek olarak çerçeveliyor (anlatı derlemesi iddiası).
- 40864439: Antipsikotikler-glikoz düzensizliği ilişkisini SR+MA ile niceliyor (yazar iddiası).
- 41288798: Kilo alım mekanizmaları + gelecek seçenekleri derliyor (anlatı iddiası).

## ZAYIFLIKLAR
- Ana sorgu çok gürültülü (4090 isabet; CITED-sıralı tepede AHA/tox derlemeleri). İlgililik için odak sorgular gerekti.
- 2026 kayıtları erken-indeksli (`firstIndexDate` 2026); atıf yok (`citedByCount: 0` çoğunda), bulgu olgunluğu düşük.
- 42372344 açık-etiketli, küçük/kontroller-sınırlı olabilir; tam metin risk-değerlendirmesi yapılmadı.
- Anlatı derlemeler (42730175, 41288798) düşük kanıt düzeyi; Fig-çıkarım için birincil veri yerine geçmez.
- Bu kayıt Fig-düzeyi sayı (ortalama fark, % kilo değişimi, orman-grafiği verisi) İÇERMEZ; yalnızca aday + künye.

## BAĞLANTILAR
- VA-171: Psikotrop reçete eğilimi + kilo sinyali penceresine 2024–2026 eki olarak eklenecek adaylar: 42372344 / 42179170 / 40864439 (öncelikli), 41288798 / 42730175 (arka-plan).
- Europe PMC doğrulama bağlantıları:
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42372344&format=json&resultType=lite`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42179170&format=json&resultType=lite`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40864439&format=json&resultType=lite`
- Geri çekilme: Seçili 5 PMID'de `pubType` içinde çekilme yok; Europe PMC kaydında çekilme notu görülmedi.
- Sonraki iş (BU görev dışında): Fig-çıkarımı yapacak kişi tam metinden N, bazal BMI, Δkg/ΔBMI, takip süresi, kontrol kolunu çıkarsın.
