# VA-159 K5 — H3-OBEZİTE-RKCT-YOK-KARŞITI + NÖROLOJİK-ENDİKASYON + ERKEN-TERMİNASYON (adversarial, Figür/meta-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T444 VA-159 K5):** Tek görev — H3-obezite-RKCT-YOK-karşıtı + nörolojik-endikasyon + erken-terminasyon Fig/meta düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1/2/Fig 1/2-caption (PMC6802569 fullTextXML) + ClinicalTrials.gov API v2 JSON (registry + posted results) + Europe PMC REST sayaç/metadata düzeyindendir. Europe PMC `abstractText` alanları veri olarak KULLANILMADI (yalnızca hitCount/inPMC/inEPMC/hasSuppl/PMCID metadata okundu).
> ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu adversarial-null kaydı tezi DESTELEMEZ; teze karşı en güçlü Fig/meta-düzeyi adayları tarar ve üçünün de tezi yıkamadığını Fig/meta sayıyla gösterir. En güçlü Fig-düzeyi null + endikasyon-ayrıştırması Harmony III (açık erişim, Tablo 1/2 + Fig 1/2) + pediatrik RKCT registry-sonucu (NCT02611687, posted results: UNS/PDSS + ≥%5 AE tablosu) + PWS Faz-3 registry (NCT06366464, RECRUITING + site-düzeyi terminasyon) + Europe PMC meta-sayaçtır (hitCount=10, dedicated RCT 0). Ali 2010 / Barak 2008 bu tur tam-metinsizdir (Fig-borcu, V4) — abstract sayıları bilerek ALINMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab/meta sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2 + Results-metin + registry JSON + sayaçlar; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T444 VA-159 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC fullTextXML + ClinicalTrials.gov API v2, 2019–2026
- **S_K5a (RKCT-YOK-karşıtı avı):** `TITLE_ABS:pitolisant AND TITLE_ABS:weight AND PUB_YEAR:[2020 TO 2026]` → **hitCount=10** (2026-11-06, `resultType=core`, `pageSize=25`; ID'ler: 42759347 / 42797407 / 38174838 / 42266437 / 35598693 / 34456229 / 41140453 / 32565240 / 31978866 / 35426627). Başlık-taraması: dedicated H3 × obezite-ağırlık-birincil RKCT 0 (derleme / farmakovijilans / umbrella-review / PK / vaka / uyku-apne-derlemesi; kilo-birincil RCT yok). Önceki RCT-filtreli dalga (va159-registry, 2026-11-04): hitCount=3, üçü de dedicated değil (derleme / umbrella-review / narkolepsi-PK) — bu tur yeniden iddia-çıkarılmadı, yalnızca meta-sayaç olarak anıldı.
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:pitolisant%20AND%20TITLE_ABS:weight%20AND%20PUB_YEAR:[2020%20TO%202026]&format=json&pageSize=25&resultType=core`
- **S_K5b (nörolojik-endikasyon avı):** Harmony III tam-metin (PMC6802569 fullTextXML OKUNDU, bu tur) + pediatrik pitolisant RKCT registry-sonucu (NCT02611687 API v2 JSON OKUNDU, bu tur; posted results: UNS/PDSS + AE modülü).
- **S_K5c (erken-terminasyon avı):** NCT06366464 (PWS Faz-3) API v2 JSON OKUNDU (bu tur) + NCT01399606 (Harmony III) API v2 JSON OKUNDU (bu tur) + NCT02611687 API v2 JSON OKUNDU (bu tur).
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:31529094 → 1 (`inEPMC=Y`, `inPMC=Y`, PMCID PMC6802569, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`, citedBy 55) · EXT_ID:20881066 → 1 (`inEPMC=Y`, `inPMC=Y`, PMCID PMC2980955, `isOpenAccess=N`; fullTextXML bu tur HTTP-500 → Fig-borcu) · EXT_ID:18698316 → 1 (`inEPMC=N`, `inPMC=N`, kapalı-erişim → Fig-borcu)
- **Tam-metin erişimi:** `PMC6802569/fullTextXML` OKUNDU (bu tur; Table 1/2 + §Results + Fig 1/2-caption; sayıların tamamı buradan) · `PMC2980955/fullTextXML` bu tur HTTP-500 (Ali 2010 Fig-borcu; abstract-sayısı ALINMADI) · Barak 2008 (`inPMC=N`) kapalı (Fig-borcu; abstract-sayısı ALINMADI) · Geri-çekilme: `EXT_ID:31529094` + `EXT_ID:20881066` + `EXT_ID:18698316` kayıtlarında retraction bayrağı yok (core metadata düzeyi; tam retraction-DB taraması değil)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Long-term use of pitolisant to treat patients with narcolepsy: Harmony III Study.
- **Yazarlar / yıl / dergi:** Dauvilliers Y, Arnulf I, Szakacs Z, Leu-Semenescu S, Lecomte I, Scart-Gres C, Lecomte JM, Schwartz JC, HARMONY III study group / 2019 / Sleep 42(11):zsz174
- **DOI / PMID:** 10.1093/sleep/zsz174 / 31529094 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC6802569, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin XML; Table 1/2 + Results-metin + Fig 1/2-caption okundu; abstract-sayıları veri olarak kullanılmadı)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=N`; makalede ek dosya yok)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T444 VA-159 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D4 (insan, açık-etiketli tek-kollu prospektif uzun-dönem güvenlilik kohortu; randomizasyon yok, körleme yok, kontrol kolu yok — kilo için nedensel tasarım değil, TEAE-sayımı tasarımı)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = pitolisant HCl oral OD sabah, bireysel titrasyon 5→10→20 mg + yetersiz-yanıtta 40 mg (3. ayda %67,5 40 mg; 12. ay tamamlayıcısında %76,5 40 mg; ortalama uyum reçetelenenin %90'ı) ; insanda ölçülen aralık = aynı klinik narkolepsi dozu (etiket-aralığı içi) ; oran ≈ 1 kat (klinik-doz, klinik-popülasyon)
- **İlgili katman(lar):** L-klinik-güvenlilik (insan advers-olay sayımı; mekanizma katmanı değil — H3R antagonizması tartışılır ama kilo için santral/periferik mekanizma ölçümü yok)
- **İlgili hipotez kartı/kartları:** H37 (H3-ligandı × vücut-ağırlığı ekseni; bu kayıt H37'ye veri eklemez — yalnızca "pitolisant maruziyetinde kilo-artış TEAE sıklığı" girdi-satırı olarak bağlanabilir; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı; narkolepsi-ilişkili bazal-obezite/oreksin-dizregülasyonu modeli yazar-tartışması düzeyindedir — VERİDEN ÇIKARDIĞIMIZ'da konfounder olarak ele alındı)

## TASARIM

- **Model sistemi:** insan, erişkin narkolepsi (ICSD-2, ESS ≥12, katapleksi var/yok); 7 merkez Fransa + 1 merkez Macaristan; pragmatik/"real-life" doğal akış (Mayıs 2011–Ekim 2013 dahil)
- **n:** toplam 104 dahil, pitolisant alan (güvenlilik/ITT) n=102 (75 katapleksili); de novo n=73 (52 katapleksili) + önceden-maruz n=29 (23 katapleksili; 13 önceki-çalışma + 16 CUP-geçişi); 12-ayı tamamlayan n=68 (51 katapleksili; de novo 44/73 [%60,3] + önceden-maruz 24/29 [%82,8]) ; **biyolojik replikat** yok (kohort) / teknik replikat yok
- **Süre:** titrasyon 1 ay + idame toplam 12 ay; de novo ortalama maruziyet 260 ± 143 gün; önceden-maruz ortalama 548 ± 308 gün (CUP-geçmişi dahil); erken-bırakma 34/102 (%33,3), çoğu ilk-3-ayda (31/34)
- **Maruziyet / müdahale:** pitolisant hidroklorür oral OD sabah; CUP'tan gelen 16 hasta hariç titrasyon H1 5 mg/gün (7 gün) → H2 10 mg/gün (7 gün) → H3 20 mg'e kadar → H4 bireysel 5/10/20 mg → 1. aydan sonra yetersiz-etkinlikte 40 mg OD; sonra 2 ay stabil; 3/6/9/12. ay vizitlerinde yeniden 5/10/20/40 mg ayar
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tek-kollu); eşzamanlı stimulan/anti-kataplektik serbest (çalışma boyunca en-az-bir-kez kullanan %52,9; metilfenidat %22,5, modafinil %17,6); trisiklik + H1-antihistaminik yasak
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (açık-etiketli; kantitatif IF körlemesi yok — kilo TEAE MedDRA-kodlamalı)
- **Birincil sonlanım (önceden belirlenmiş):** 12. ayda TEAE insidansı (kilo birincil DEĞİL)
- **Ölçüm yöntemi:** TEAE MedDRA v15.1 kodlama; vital/fizik/lab kan + EKG (giriş/6/12. ay) + BDI-13; kilo için prospektif seri tartım-eğrisi/ortalama-kg-farkı tablosu YOKTUR — kilo yalnızca TEAE PT sayımı + Tablo 2 dipnot-aralığı olarak vardır
- **Kayıt (registry) no ve protokol uyumu:** ClinicalTrials.gov NCT01399606 (Methods'ta kayıtlı; API v2'de OVERALL_STATUS=COMPLETED, enrollment 102 ACTUAL doğrulandı, 2026-11-06) · (K9 — sonlanım kayması var mı?) birincil (TEAE) kayıtla uyumlu görünmektedir; outcome-switching denetimi bu tek-kayıtta hükme bağlanamaz

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan açık-etiketli kohort — liste uygulanmaz; diyet-karıştırıcısı chow-değil, serbest-yaşam + eş-ilaç-karışımıdır — bkz. ZAYIFLIKLAR.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Table/Results-caption + ClinicalTrials.gov JSON + Europe PMC sayaç/metadata; abstracttan sayı YOK*

### V1. Nörolojik-endikasyon Fig-düzeyi (Harmony III — fullTextXML Table 1/2 + Results-metin + Fig 1/2-caption)

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Kayıt-durumu (registry-meta) | — | OVERALL_STATUS=COMPLETED; enrollment 102 ACTUAL; primary TEAE 12-ay | — | — | — | NCT01399606 API v2 JSON (2026-11-06) |
| Akış (Fig 1) | — | 104 dahil → 102 tedavi → 68 tamamlayan (de novo 44/73; önceden-maruz 24/29) | bırakma 34/102 | %33,3 bırakma | — | Fig 1-caption + Results §Participants |
| Baz ağırlık Tablo 1 (K8-baz) | — | de novo 74,8 (SE 2,06) kg n=73; önceden-maruz 81,8 (SE 4,01) kg n=29 | gruplar-arası +7,0 kg | +%9,4 (ham, nedensel değil) | p=0,223 (NS) | Tablo 1 |
| Doz-maruziyeti (K4-yerine) | — | 3. ay 56/83 (%67,5) 40 mg; 12. ay 52/68 (%76,5) 40 mg; uyum %90 | — | — | — | Results §Participants |
| ★ **Weight-increased TEAE (tüm kohort)** | yok (tek-kol) | 8/102 hasta (%7,8) | — | — | CI yok | Results §Safety + Tablo 2 |
| Weight-increased, monoterapi | yok | 3/48 (%6,3) | — | — | bu satır için p yok (yalnızca tüm-TEAE p=0,003) | Tablo 2 |
| Weight-increased, ek-ilaçlı | yok | 5/54 (%9,3) | monoterapiye +2 hasta (+3,0 puan) | rölatif +%47,6 (ham oran, nedensel değil) | bu satır için p yok | Tablo 2 |
| Tedavi-ilişkili Weight-increased (investigations) | yok | 7/102: mono 3/48 (%6,3) + ek-ilaç 4/54 (yazar %13,8 yazar; ham 4/54=%7,4 — payda tutarsızlığı not edildi) | — | — | satır-p yok (ilişkili-tüm-TEAE p=0,012) | Tablo 2 |
| Tablo 2 dipnot-aralığı | — | tedavi-ilişkili weight-increased %2–%12 vücut-ağırlığı aralığı (hasta-düzeyi kg listesi yok) | — | — | — | Tablo 2 dipnot-c |
| Tüm-TEAE (herhangi) | yok | 58/102 (%56,9); 168 olay | — | — | — | Results + Fig 2 + Tablo 2 |
| TEAE zaman-dağılımı (Fig 2) | — | ilk-3-ay 92/168 (%54,8); son-3-ay 21/168 (%12,5) (kilo-özel çubuk YOK) | — | — | — | Fig 2-caption |
| Tüm-TEAE mono vs ek-ilaç | — | mono 20/48 (%41,7) vs ek-ilaç 38/54 (%70,4) | +18 hasta (+28,7 puan) | — | **p=0,003** (tüm-TEAE) | Tablo 2 |
| İlişkili-TEAE mono vs ek-ilaç | — | 14/48 (%29,2) vs 29/54 (%53,7) | — | — | **p=0,012** | Tablo 2 |
| Şiddetli / ciddi / bırakma | yok | şiddetli mono 6/48 (%12,5) vs 9/54 (%16,7) p=0,553; ciddi 2/48 (%4,2) vs 5/54 (%9,3) p=0,442; bırakma 9/48 (%18,8) vs 10/54 (%18,5) p=0,976 | — | — | yukarıda | Tablo 2 |
| ESS (tamamlayıcı) | baz (Tablo 3) | −4,6 ± 0,59 (SE) n=68 | — | — | p<0,001 (de novo + maruz-ayrı) | Results §Efficacy |
| ESS (LOCF-tümü) | baz | −4,0 ± 0,49 (SE) N=102 | — | — | — | Results §Efficacy |
| QTc (tamamlayıcı 67/68) | 409 ± 25 ms | 416 ± 25 ms | +7 ms | — | anlamlı-değişim-yok (metin) | Results §Safety |
| BDI-ortalama | 4,1 ± 0,42 (SE) | 3,8 ± 0,49 (SE) 12. ay | −0,3 | — | — | Results §Safety |
| EudraCT-karşılaştırma (registry-meta) | — | non-serious weight-increased 7/102 (%6,86) + weight-decreased 2/102 (%1,96) (makale-metni 8/102 ile 1-hasta fark — kodlama/pencere farkı) | — | — | — | EU CTR 2010-023804-28 sonuç tablosu (meta) |

- **Dağılım ölçüsü:** sürekli-değişkenler Mean ± SE (SD değil — çeviri yapılmadı); TEAE-oranları için CI yok ← *SEM ise SD'ye çevir: SD = SEM × √n — bu kayıtta çeviri yapılmadı, orijinal ölçü aynen kodlandı*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) giriş-ağırlığı Tablo 1'de var (74,8 SE 2,06 / 81,8 SE 4,01); BMI-baz YOK; seri kilo/BMI-ortalaması, ortalama-kg-farkı, baz-son-farkı YOK ("data not shown") → K8 karşılanamıyor: baz-kg var, mutlak-kg-farkı yok → kilo-hükmü kurulamaz
- **Doz–yanıt (K4):** YOKTUR (kilo-TEAE doz-katmanına ayrılmamış; doz-dağılımı yalnızca maruziyet-bilgisidir)
- **Zaman seyri:** tüm-TEAE Fig 2'de (ilk-3-ay yoğun); kilo-özel zaman-eğrisi YOK
- **Etki büyüklüğü (standardize):** hesaplanmadı (kontrol-kolu yok; TEAE-oranı etki-büyüklüğü değildir)
- **Dropout / kayıp veri:** güvenlilik=ITT (en-az-1-doz 102); LOCF yalnızca ESS için; kilo-TEAE için LOCF/yok-veri-telafisi yok; 12-ay tamamlayıcı 68/102 (%66,7)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 akış + Fig 2 tüm-TEAE-histogramı (kilo-özel çubuk yok); Tablo 2 dipnot-c %2–%12 aralığı (hasta-düzeyi kg yok)

### V2. Nörolojik-endikasyon meta-düzeyi — pediatrik randomize karşı-kanıt-zeigen (NCT02611687 posted results, ClinicalTrials.gov API v2 JSON)

| Sonlanım | Plasebo | Pitolisant | Fark | p / CI | Kaynak |
|---|---|---|---|---|---|
| Kayıt-durumu | — | COMPLETED; n=110 (başlayan 72/38; güvenlilik-gerçek-tedavi 73/37) | — | — | API v2 statusModule + resultsSection |
| Birincil UNS-değişimi (8 hf, LS-mean SE) | −2,60 (SE 1,35) n=38 | −6,29 (SE 1,14) n=72 | −3,69 (ham LS-fark) | registry-p yok (makale: Lancet Neurol 2023) | outcomeMeasuresModule PRIMARY |
| Sekonder PDSS-değişimi (LS-mean SE) | −2,11 (SE 0,89) n=38 | −5,53 (SE 0,66) n=72 | −3,42 | — | outcomeMeasuresModule SECONDARY |
| Sekonder UNS-CTP (tip-1; LS-mean SE) | −1,12 (SE 0,64) n=29 | −2,88 (SE 0,44) n=61 | −1,76 | — | outcomeMeasuresModule SECONDARY |
| ★ **Kilo-AE (≥%5 eşiği): tabloda kilo-satırı YOK** | 0/37 raporlanan (eşik-altı veya sıfır) | 0/73 raporlanan (eşik-altı veya sıfır) | 0 | — | adverseEventsModule (eşik %5; headache 14/73 vs 3/37; insomnia 5/73 vs 1/37; kilo terimi listede yok) |
| Ölüm / ciddi-AE | 0/37, 0/37 | 0/73, 0/73 | 0 | — | adverseEventsModule |
| Birincil-sonlanım-sınıfı | UNS (uyku) | — | ağırlık-birincil DEĞİL | — | outcomesModule |

- Pediatrik-not: randomize çift-kör tasarıma RAĞMEN kilo ≥%5-AE-tablosuna giremedi; erişkin açık-etiket %7,8 ile zıt-yönlü-görünüm tasarım/endikasyon-bağımlıdır (yorum VERİDEN ÇIKARDIĞIMIZ'dadır, bu tablo yalnızca sayıdır).

### V3. RKCT-YOK + erken-terminasyon meta-düzeyi (registry + sayaçlar)

| Geçiş | Sayı | Kaynak |
|---|---|---|
| ★ **S1-dar meta-sayaç: pitolisant × weight 2020–2026** | **hitCount=10** (ID'ler yukarıda; başlık-taramasında dedicated H3-obezite kilo-birincil RKCT 0) | Europe PMC REST `TITLE_ABS:pitolisant AND TITLE_ABS:weight AND PUB_YEAR:[2020 TO 2026]` (2026-11-06) |
| Önceki RCT-filtreli dalga (meta-ankor) | hitCount=3, üçü de dedicated değil (derleme / umbrella-review / narkolepsi-PK) | va159-registry 2026-11-04 (yeniden-iddia yok) |
| Künye-doğrulama EXT_ID:31529094 | hitCount=1 (`inPMC=Y`, OA=Y, `hasSuppl=N`) | Europe PMC REST core (2026-11-06) |
| Künye-doğrulama EXT_ID:20881066 (Ali) | hitCount=1 (`inPMC=Y`, OA=N) | Europe PMC REST core (2026-11-06) |
| Künye-doğrulama EXT_ID:18698316 (Barak) | hitCount=1 (`inPMC=N`, `inEPMC=N`) | Europe PMC REST core (2026-11-06) |
| ★ **PWS Faz-3 NCT06366464 durumu** | **RECRUITING** (tahmini n=134); birincil PROMIS-SRI T-skoru Bazal–77. gün (uyku-birincil; ağırlık-birincil DEĞİL); sekonder hiperfaji HQ-CT + FSZQ (yalnızca sekonder); TEAE % Day-441'e kadar | ClinicalTrials.gov API v2 JSON (2026-11-06) |
| PWS site-düzeyi terminasyon | 1 site TERMINATED (Texas Valley Weslaco) + 4 site WITHDRAWN; geri-kalan RECRUITING; çalışma-düzeyi terminasyon YOK | NCT06366464 `contactsLocationsModule` (2026-11-06) |
| Harmony III NCT01399606 durumu | COMPLETED (102 ACTUAL); birincil TEAE-insidansı 12-ay (ağırlık-birincil DEĞİL) | ClinicalTrials.gov API v2 JSON (2026-11-06) |
| Pediatrik NCT02611687 durumu | COMPLETED (110 ACTUAL; çift-kör 8-hf + açık-uzatma); birincil UNS (uyku; ağırlık-birincil DEĞİL) | ClinicalTrials.gov API v2 JSON (2026-11-06) |
| NNC 38-1049 sorgusu (meta-ankor) | totalCount=0 | va159-registry 2026-11-04 (yeniden-koşulmadı) |
| Çalışma-düzeyi TERMINATED H3-obezite RKCT | 0 (bu taramada saptanmadı; tek TERMINATED site-düzeyidir, gerekçe registry'de ağırlık-etkinliği değildir) | S_K5c (2026-11-06) |

### V4. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Ali 2010 (PMID 20881066 / PMCID PMC2980955 / NCT00459992): `fullTextXML` bu tur HTTP-500; tasarım-meta (obez kadın, randomize çift-kör plasebo-kontrollü doz-aralıklı proof-of-concept) Europe PMC-core düzeyinde doğrulandı, ancak doz-etkisi (Fig 2A P-sayısı dahil) bu kayda ALINMADI (abstract-yasağı). Önceki Fig-çıkarım (va159-2019-diaz-bir-ligand-zinciri: Fig 2A P=0,78 null + Fig 4 iştah-null + Tablo 2 bazları) bu tur YENİDEN OKUNMADI — omurga-kilidi korundu.
- Barak 2008 (PMID 18698316): `inPMC=N`/`inEPMC=N`, kapalı-erişim; 12-haftalık çok-merkezli RKCT (n=281) olduğu registry/core düzeyinde bilinir, ancak Fig/Tab kilo-hücreleri aboneliksiz doğrulanamaz → abstract-sayıları (genel-null + post-hoc alt-grup) bu kayda ALINMADI (K12f tavanı).
- Plazzi 2025 PASS (PMID 39978240), Jiang 2024 FAERS (PMID 38174838): Fig/Tab kilo-sonlanımı bu kayıtta açılmadı (güncelleme-taraması 2026-11-04'te Fig-düzeyi dahil 0); abstract-yüzdeleri tabloya girmedi.
- Enerisant Faz-2 / bavisant programı: kilo-sonlanımlı Fig bu kayıta taşınmadı; program-durdurma gerekçesi registry-gerekçe-metni olmadan atfedilemez (spekülasyon YOK).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V1) 12-ay açık-etiketli pitolisant maruziyetinde (n=102) MedDRA "Weight increased" TEAE 8 hastada (%7,8) görülmüştür (Tablo 2: mono 3/48, ek-ilaç 5/54; ilişkili 7 hastada dipnot-aralığı %2–%12). Ortalama kilo/BMI-değişimi raporlanmamıştır. Kilo-verisi TEAE-sayımıdır, antropometrik-sonlanım değildir.
  - (V2) Aynı molekülün pediatrik randomize çift-kör denemesinde (n=110; UNS −6,29 vs −2,60; PDSS −5,53 vs −2,11) kilo-terimi ≥%5-AE-tablosuna GİRMEMİŞTİR (baş-ağrısı 14/73 vs 3/37 ve insomni 5/73 vs 1/37 varken). Yani nörolojik-endikasyonda kilo-sinyali GİZLİ-BİRİNCİL değil, tasarım-eşiği-altı/açık-etiket-konfounderlı TEAE-düzeyindedir.
  - (V3) 2020–2026 pitolisant × weight kesişiminde (hitCount=10) dedicated kilo-birincil H3-RKCT yoktur; tek prospektif PWS Faz-3 (NCT06366464, RECRUITING, n=134-tahmini) uyku-birincillidir (PROMIS-SRI Day-77), hiperfaji yalnızca sekonderdir (HQ-CT + FSZQ). Çalışma-düzeyi TERMINATED H3-obezite-RKCT yoktur; tek TERMINATED site-düzeyidir (1 + 4 WITHDRAWN) ve ağırlık-etkinlik-gerekçeli değildir.
  - Üç adversarial kol birlikte: (i) RKCT-YOK hükmü meta-düzeyde korunur, (ii) nörolojik-endikasyonda kilo-sinyali birincil-sonlanıma taşınamaz, (iii) erken-terminasyonla kaybolmuş pozitif-sinyal izi yoktur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - %7,8 bir insidans-oranıdır, etki-büyüklüğü değildir; kontrol-kolu olmadığı için pitolisantın kilo YAPTIĞI/YAPTIRMADIĞI, ortalama kaç-kg değiştirdiği, BMI'yi nasıl etkilediği ve doz-yanıt çıkarılamaz.
  - Mono vs ek-ilaç farkı (+3 puan) nedensel değildir (eş-ilaçlar + baz-farkları [74,8 vs 81,8 kg, p=0,223] + küçük-n).
  - Pediatrik ≥%5-tablo-yokluğu "pitolisant kiloyu etkilemez" DEMEK DEĞİLDİR (eşik-altı etki dışlanamaz; açık-uzatma kilo-tablosu bu kayıtta açılmadı).
  - PWS RECRUITING + site-TERMINATED "hiperfaji-sekonderi kilo-kanıtı olacak" DEMEK DEĞİLDİR (sonuç yayımlanmadı; hiperfaji kilo-değildir).
  - hitCount=10-sıfırı "H3 mekanizması etkisizdir" DEMEZ (yokluk-kanıtı değil, kayıt-düzeyi varlık-taramasıdır; ICTRP/EU-CTIS taranmadı).
- **Nedensellik etiketi (K6):** GÖZLEMSSEL-TEAE (V1: tek-kollu advers-olay sayımı; karşılaştırma yok, körleme yok, sürekli-antropometri yok) / REGISTRY-POSTED-RKCT (V2: randomize çift-kör uyku-sonlanımı nedenseldir, kilo-sorusuna taşınamaz) / META-SAYAÇ (V3: varlık-taraması, nedensellik testi değil) · **Gerekçe:** kilo-nedenselliği yalnızca plasebo-kontrollü seri-antropometrili tasarımdan gelir; bu sette o tasarım kilo-birincil olarak yoktur.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (V1 tek-kol; V3 sayaç) / V2'de ayrıştırıcı-veri: narkolepsi-obezite komorbiditesi yazar-tartışmasında açıktır; baz-ağırlık gruplar-arası dengesizdir (74,8 vs 81,8 kg) ve eş-ilaçlar (sodyum-oksibat, stimulan, antidepresan) kiloyu etkileyebilir → nedensel kilo-hükmü kurulamaz; kuramadığı şey kayıp-yönü değil alım-yönüdür.
- **İnsana çeviri mesafesi:** insan verisidir ancak nedensel çevrilemez; obezite-mekanizma zincirine "pitolisant kilo artırır/azaltır" iddiası olarak taşınamaz. Yalnızca "uzun-dönem tek-kollu kohortta kilo-artış TEAE-sıklığı + pediatrik RKCT'de ≥%5-eşik-altı + PWS'de uyku-birincil devam-eden" olarak taşınır.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Dauvilliers ve ark.: 12-ay pitolisantın genel güvenlilik/tolerabilite profilinin iyi olduğu, yeni advers-sinyal saptanmadığı, TEAE'lerin ilk-3-ayda yoğunlaşıp sonra azaldığı, monoterapinin ek-ilaca göre daha-iyi-tolere edildiği (tüm-TEAE p=0,003; ilişkili p=0,012) ve kilo-artışının en-sık TEAE'ler arasında (%7,8) yer aldığı. Pediatrik yazar-kapanışı (Lancet Neurol 2023): pitolisantın pediatrik narkolepside ESS/katapleksi-etkinliği (bu kayıt registry-sonucudur, yazar-cümlesi taşınmadı). PWS-sponsoru: EDS-birincil + hiperfaji-sekonder (registry-metni; sonuç-iddiası yok).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** kilo-sıklığı Tablo 2 ile uyumludur, ancak "iyi-tolere" hükmü kilo-özel ortalama-değişim olmadan yalnızca TEAE-sayımına dayanır; monoterapi-karşılaştırması kilo-satırı için test-edilmemiştir (p yalnızca toplam-TEAE içindir). PWS hiperfaji-sekonderi kilo-etkinliği DEĞİLDİR (HQ-CT/FSZQ anketi). Yazar-cümleleri VA-159 kanıtı sayılmadı (K1).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** açık-etiketli tek-kollu pragmatik tasarım (kontrol/randomizasyon/körleme yok → nedensellik yok); kilo için kör-antropometrist, standart-tartım-protokolü, seri-BMI/kg-tablosu, iştah/enerji-alımı ölçümü yok; eş-ilaç-serbestliği + %50'de eş-ilaç-artışı karıştırıcıdır; erken-bırakma %33,3 (çoğu ilk-3-ay, %19,6 yetersiz-yarar → sağkalım-yanlılığı); baz-BMI yok; baz-kg gruplar-arası dengesiz; CUP'tan geçişli 16 hastada titrasyon yok + daha-uzun maruziyet-heterojenliği; pediatrik AE-eşiği %5 (eşik-altı kilo gizler); PWS sonucu yayımlanmadı.
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım) kilo-TEAE için CI/p yok; doz-katmanlı analiz yok; çoklu-karşılaştırma-düzeltmesi yok (makalede "No type 1 error correction" beyanı); tedavi-ilişkili "Weight increased" satırında %13,8 yazımı ham 4/54 ile tutarsızdır (4/54=%7,4; payda olarak ilişkili-TEAE'li alt-küme kullanılmış olabilir — ham-sayı esas alındı, tutarsızlık not edildi); pediatrik registry-p'si posted-değil (makale-p'si taşınmadı); sayaç hitCount=10 küçük-sayıdır, filtre-duyarlılığı test-edilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Bioprojet çalışmayı finanse etmiş ve izlemiştir; 4 yazar Bioprojet-çalışanıdır (Lecomte I, Scart-Gres C, Lecomte JM, Schwartz JC); istatistik Ascopharm + bağımsız-uzman-incelemesi beyanlı, DSMB periyodik-incelemiş; PWS-sponsoru Harmony Biosciences (endüstri); pediatrik-sponsor Bioprojet. Endüstri-destekli çalışmalar olarak yorumlanmalıdır.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıt-dışıdır (K5-tek-kayıt kuralı); Harmony-12-ay kohortunun bağımsız-tekrarı bu-kayıtta yoktur; sorgu-dizeleri + EXT_ID-URL'ler + API-v2-kayıtları yukarıda verbatim verildi (S_K5a/b/c + S_K5-D); tam-tekrar için ICTRP/EU-CTIS eklenmesi veri-açığıdır; Ali-fullTextXML-500 bu-tur-tekrarlanabilirlik-borcudur.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine satır yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V1+V2+V3 Fig/meta-sayıları "H3-seçici antagonist/invers-agonist obez-insanda plaseboya-üstün kilo-kaybı üretir" + "nörolojik-endikasyonda gizli kilo-birincil sinyal vardır" + "erken-terminasyon pozitif-sinyali gizledi" formlarını bu-örneklemde TUTMAZ — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "H3 kilo-yapmaz/yaptırmaz" (ortalama-kg/BMI-farkı YOK); "endikasyon-karışması VA-159'da kapatıldı" (prospektif kilo-kohortuna taşınamaz); "PWS hiperfaji-sekonderi negatif olacak" (sonuç yok); "Ali/Barak çürütüldü" (iki-kayıt-da Fig-borcu; abstract-sayıları alınmadı — çürütme değil erteleme); "H3RKO/agonist-farmakolojisi çözüldü" (bu-kayıt hayvan-kolu içermez)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Barak 2008 tam-metin (kilo n/ort/SD + ITT/dropout tablosu; kütüphane-borcu) · Ali 2010 fullTextXML-500-tekrarı (Fig 2A/3/4 + Tablo 2; EPMC-borcu) · Plazzi 2025 PASS-finali (kilo-değişimi Fig/Tab-sonlanımı raporlanacak mı?) · NCT06366464 sonuç-posting'i (HQ-CT/FSZQ + ağırlık-ölçümü yayımlanınca)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) H3-seçici antagonist/invers-agonist ile obez-popülasyonda, kilo-birincil, yeterli-süreli (≥12 hf), mutlak-bazallı (K8), plasebo-kontrollü insan-RKCT açığı sürer + PWS hiperfaji-sekonderi kilo-ölçümüyle birlikte yayımlanma-borcu + pediatrik açık-uzatma kilo-tablosu-borcu. Bu açık "tez yanlış" demek değil; "saldırı-yüzeyi burası" demek. Kapatılmadan H37-modülatör hükmü korunur.

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:31529094&format=json&resultType=core
# hitCount=1 (2026-11-06) · Dauvilliers, DOI 10.1093/sleep/zsz174, PMCID PMC6802569, inPMC=Y, isOpenAccess=Y, hasSuppl=N

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6802569/fullTextXML
# Harmony III tam-metin (bu turda okundu)
# Table 1: de-novo 74.8 (SE 2.06) n=73 / maruz 81.8 (SE 4.01) n=29 / p=0.223
# Table 2: weight-increased 3/48 (6.3%) mono + 5/54 (9.3%) add-on; ilişkili 3 (6.3%) + 4 (13.8% printed; ham 4/54=7.4%); dipnot %2-12% BW
# Results: 104 dahil -> 102 tedavi -> 68 tamam; bırakma 34/102 (31/34 ilk-3-ay); 40mg 56/83 3.ay + 52/68 final; uyum %90
# Results: 58/102 (%56.9) TEAE, 168 olay; 92/168 (%54.8) ilk-3-ay; 21/168 (%12.5) son-3-ay (Fig 2)
# Results: ESS tamamlayıcı -4.6 +/-0.59 n=68; LOCF -4.0 +/-0.49 N=102; QTc 409->416 (67/68); BDI 4.1->3.8

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:pitolisant%20AND%20TITLE_ABS:weight%20AND%20PUB_YEAR:[2020%20TO%202026]&format=json&pageSize=25&resultType=core
# hitCount=10 (2026-11-06) · ID'ler: 42759347/42797407/38174838/42266437/35598693/34456229/41140453/32565240/31978866/35426627; dedicated kilo-birincil H3-RKCT 0

GET https://clinicaltrials.gov/api/v2/studies/NCT01399606
# Harmony III: COMPLETED, 102 ACTUAL, primary TEAE 12-ay (kilo-birincil değil)

GET https://clinicaltrials.gov/api/v2/studies/NCT02611687
# Pediatrik: COMPLETED, 110 ACTUAL (72/38 başlayan; güvenlilik 73/37); UNS -6.29 (SE 1.14) vs -2.60 (SE 1.35); PDSS -5.53 (SE 0.66) vs -2.11 (SE 0.89); AE>=5%: headache 14/73 vs 3/37, insomnia 5/73 vs 1/37; kilo-satırı YOK

GET https://clinicaltrials.gov/api/v2/studies/NCT06366464
# PWS Faz-3: RECRUITING, 134 ESTIMATED; primary PROMIS-SRI Day-77 (uyku); sekonder HQ-CT+FSZQ hiperfaji Day-77; siteler: 1 TERMINATED (Weslaco) + 4 WITHDRAWN, çalışma-düzeyi terminasyon YOK
```

(End of file — T444 VA-159 K5, 2026-11-06)
