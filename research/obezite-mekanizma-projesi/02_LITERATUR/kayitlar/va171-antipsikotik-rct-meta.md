# VA-171 — Antipsikotik-kilo RCT/meta-analiz taraması (RKÇ)

## KÜNYE
- Tarih: 2026-11-04 / VA-171 RKÇ
- Kaynak: Europe PMC REST (`www.ebi.ac.uk/europepmc/webservices/rest/search`, `resultType=core`, `format=json`)
- Tek arama dizesi (değiştirilmeden):
  `TITLE_ABS:(olanzapine OR clozapine OR quetiapine OR risperidone OR aripiprazole) AND TITLE_ABS:(weight OR BMI) AND TITLE_ABS:(randomized OR trial OR meta-analysis)`
- Dönen: `hitCount=1286`; isabet: ilk 25 kayıt listelendi (`pageSize=25`)
- Doğrulama: PMID'ler Europe PMC REST `EXT_ID:<PMID>` ile tek tek doğrulandı; geri çekilme notu tarandı
- T255 omurgası yeniden okunmadı (görev emri)
- Kapsam: K1 (tek arama), K8 (PMID doğrulama + geri çekilme taraması), K12f tavanı (kısa kayıt)

## SINIFLANDIRMA
- Tür: RKÇ (randomize-kontrollü-kanıt taraması) / meta-analiz öncelikli
- Sinyal sınıfı: Tedavi-kümesi sinyali (ilaç-ilişkili kilo değişimi)
- **ENDİKASYON-TAVANI:** Bu küme tedavi-alan popülasyonda gözlenen ilaç etkisidir; genel popülasyon obezite mekanizma kanıtı DEĞİL. Tavan-satır ayrı tutulur; popülasyon çıkarımı yapılmaz.

## TASARIM
- Veritabanı: Europe PMC (MED özütü)
- Sorgu: yukarıdaki tek dize; ek filtre uygulanmadı
- Doğrulama adımı: `EXT_ID:42752275` → 1 isabet (MED, `isOpenAccess=N`, `inEPMC=N`); `EXT_ID:41254540` → 1 isabet (MED, `PMCID=PMC12625743`, `inEPMC=Y/inPMC=Y`, `license=cc by-nc-nd`)
- Geri çekilme taraması: `resultType=core` alanlarında `retraction`-ilişkili işaret ve `publicationStatus` kontrolü; doğrulanan iki kayıtta geri çekilme/baskı-öncesi anormallik yok (`42752275`: `aheadofprint`; `41254540`: `epublish`)

## VERİ
- Yığın: 1286 isabet; ilk 25 içinde RCT/meta-ağırlıklı seçki:
- 42752275 (2026) — Abu-Zaid ve ark., olanzapin zaman-doz meta-analizi (15 RCT, 18 kol): BW WMD +1,72 kg (%95 GA 0,55–2,88; p=0,004; 16 kol), BMI WMD +0,84 kg/m² (%95 GA 0,24–1,43; p=0,005; 4 kol), bel çevresi WMD +5,79 cm (%95 GA 1,85–9,73; p=0,004; 2 kol); ≥10 mg/gün ve ≤12 hafta daha güçlü; bazal BMI<25'te daha fazla kazanım; >5 mg/gün doz-yanıt artışı.
- 41254540 (2025) — Rahimi Darehbagh ve ark., aripiprazol vs risperidon 7-hafta randomize çift-kör RCT (n=60, şizofreni): BMI değişimi +0,4 ±0,2 vs +1,1 ±0,3 (p<0,001); trigliserid +7,3 vs +28,1 mg/dL ve total kolesterol +0,1 vs +5,1 mg/dL (anlamlı değil); iştah ayrışması (aripiprazolde iştah azalması %60,7 vs %20,7 p=0,002; risperidonda iştah artışı %55,2 vs %39,3).
- 41740325 (2026) — Verma ve ark., olanzapin-kilo sonrası kariprazin vs aripiprazol geçiş RCT'si (başlık düzeyi; özet detayı bu kayda alınmadı).
- 42521648 (2026) / 40887215 (2025) — klozapin/olanzapin metabolik yan etkiye aripiprazol ekleme sistematik derlemeleri (başlık düzeyi).
- 41894186 (2026) — yüksek-doz olanzapin vs klozapin dirençli şizofreni meta-analizi (başlık düzeyi).
- 42372344 (2026) / kayıt-13 — klozapin/olanzapin alanlarda semaglutid müdahale RCT/açık-etiket izlem (başlık düzeyi).
- Fig/Tab sayıları: `resultType=core` özütü Fig/Tab vermez; tam-metin sayımı yalnızca açık erişim kayıtta mümkün (41254540 → PMC12625743); bu RKÇ kaydında Fig/Tab sayısı çıkarılmadı, boş bırakıldı: Fig=—, Tab=— (bilerek eksik; şişirme yok).

## VERİDEN ÇIKARDIĞIMIZ
- İlaç-bazında yön (bu taramadan, popülasyon-dışı):
| İlaç | Kilo/BMI yönü (bu tarama) | Kaynak |
|---|---|---|
| Olanzapin | Plaseboya karşı +1,72 kg; BMI +0,84; erken-dönem ve ≥10 mg'da daha büyük | 42752275 |
| Risperidon | Aripiprazole karşı ~2,75 kat BMI artışı (+1,1 vs +0,4) | 41254540 |
| Aripiprazol | Karşılaştırılan SGA'lara göre en düşük artış / iştah-baskılayıcı yön | 41254540 |
| Klozapin | Bu taramada doğrudan WMD yok; ekleme-azaltma derlemeleri başlık düzeyinde (olanzapinle birlikte yüksek-risk kümesi) | 42521648; 40887215 |
- İkinci-nesil farkı tablosu: olanzapin/klozapin >> aripiprazol yönü bu iki doğrulanmış kayıtta tutarlı; ketiapin bu sayfada sayısal WMD vermedi (başlıkta geçti, özüt yok).
- Tavan: tedavi-kümesi içi sıralama; genel-popülasyon kilo-mekanizmasına taşınamaz.

## YAZAR İDDİASI
- 42752275 yazarları: olanzapinin BW/BMI/santral adipoziteyi artırdığı, özellikle yüksek doz ve erken dönemde doz optimizasyonu + metabolik izlem gerektiği.
- 41254540 yazarları: aripiprazolün kısa vadede daha iyi metabolik profil sunduğu, iştah değişiminin erken belirteç olabileceği ve seçimin metabolik riske göre bireyselleştirilmesi gerektiği.
- (Yazar iddiası ile `VERİDEN ÇIKARDIĞIMIZ` ayrımı korunur; yukarıdaki tablo yalnızca özüt-sayılarına dayanır.)

## ZAYIFLIKLAR
- Tek dize + ilk 25 pencere; 1286 isabetin tamamı taranmadı.
- Fig/Tab tam-sayımı yapılamadı (core özüt limiti); tam-metin taraması yok.
- 42752275 kapalı erişim (`inEPMC=N`); yanlılık-duyarlılık ve huni-grafiği detayı özütte yok.
- 41254540 kısa süre (7 hafta), n=60, tek-merkez ağırlığı; uzun-dönem çıkarımı yok.
- Endikasyon tavanı: şizofreni tedavi popülasyonu; VA-171 popülasyon-kanıtı olarak kullanılamaz.

## BAĞLANTILAR
- Europe PMC sorgusu (tek dize, 2026-11-04): hitCount 1286
- Doğrulanan: PMID 42752275 (DOI 10.1177/00369330261487638); PMID 41254540 (DOI 10.1186/s12888-025-07496-7, PMC12625743)
- Geri çekilme notu: doğrulanan kayıtlarda yok (core alan taraması)
- Defter/ledger/Z-skor/sentez: dokunulmadı
