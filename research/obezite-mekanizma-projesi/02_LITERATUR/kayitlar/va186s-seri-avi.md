# ÇALIŞMA KAYDI — va186s-seri-avi (T434 GERÇEK VA-186: kesintisiz-LA-akısı-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (serum-LA + OXLAM/9-HODE/13-HODE/4-HNE × trend/cohort × obesity/BMI/adiposity).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/INDEX/chunk/peer/trap'a dokunulmadı; H-kartı/omurga yeniden okunmadı.
> va186-*.md kayıtları açılmadı, okunmadı, atıf yapılmadı (va186s prefix çakışmayı önler).

---

## KÜNYE
- **Başlık:** Kesintisiz LA-akısı-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı; analit: serum-LA, OXLAM/9-HODE/13-HODE/4-HNE; beklenen iz — görevde verilen: LA/obesity 941 + OXLAM/insan 27)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (+ 3 kritik PMID'de `core` başlık/özet düzeyi); Fig/Tab açılmadı → bu kayıt **taslak-av, iddia üretmez**
- **Supplement okunmadı mı:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T434 VA-186s altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık + hitCount düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok (bu turda kurulmadı) ; oran = kurulamaz
- **İlgili katman(lar):** L2 (maruziyet-trendi / biyomonitoring: serum-LA + oksilipin) + L1 (insan kohort-avı) — kesin katman eşleşmesini ana oturum yapar
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (tek-noktalı kesitler + derlemeler + hayvan/hücre çalışmaları insan-obezite-serisi SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (`resultType=lite`, 3 sayfa cursor-ile) + 3 kritik PMID'de `core` doğrulama + web tamamlayıcı (denendi, kota-başarısızlığı); damga tarihi 2026-11-06
- **n:** ana sorgu **104 isabet** (Europe PMC REST, lite, `hitCount=104`); 75/104 başlık tek-tek tarandı (25 + 25 + 25, cursor-ile; kalan 29 başlık-düzeyinde taranmadı — limit olarak kayıtlı)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(linoleic OR OXLAM OR "9-HODE" OR "13-HODE") AND TITLE_ABS:(trend OR cohort) AND TITLE_ABS:(obesity OR BMI OR adiposity)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 42089153 Lai-UKBiobank / 37360299 Chen-CHNS / 41825739 Maki-Aegis) + retraction taraması (`hitCount=0`) + alt-sorgular (OXLAM-özel 158 / LA-trend-biyomonitoring 164)
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) serum-LA (dolaşan-LA) + OXLAM/9-HODE/13-HODE/4-HNE eş-ölçümü + ≥2 zaman-noktalı seri + obezite/BMI/adiposite eş-zamanlı ölçümü (aynı popülasyon, ulusal-kayıt/kohort/sentinel; ≥2 nokta Fig/Tab), (b) K8 (mutlak + baz + payda + dönem + n) Fig/Tab/tam-metin-gövdeden, (c) tek-noktalı kesit + derleme + hayvan/hücre + tek-matrisli-kesit + BMI-yalnızca-kovaryat seri SAYILMAZ; tekrarlı-serum-LA + DXA/kilo kohortu ayrı satırda izlenir
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü YAPILMADI (D4/E3 tavanı)
- **Kayıt (registry) no ve protokol uyumu:** uygulanamaz

### Av-sorguları (verbatim, tekrar-üretilebilir)
- **Q0 (görev sorgusu):** `TITLE_ABS:(linoleic OR OXLAM OR "9-HODE" OR "13-HODE") AND TITLE_ABS:(trend OR cohort) AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=104`** (`resultType=lite`, 3 sayfa: `*` → `AoIIP9x3MSg1MTU2NjMyMw==` → `AoIIP2EHfigzNjg0ODYwMg==` → `AoIIPwEFeyg0MjA4NTE5MA==`, 75/104 başlık tarandı). URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(linoleic%20OR%20OXLAM%20OR%20%229-HODE%22%20OR%20%2213-HODE%22)%20AND%20TITLE_ABS:(trend%20OR%20cohort)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20adiposity)&format=json&pageSize=25&resultType=lite`
- **Q1 (OXLAM/HODE-özel):** `(OXLAM OR "9-HODE" OR "13-HODE") AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=158`** (ilk-25 tarandı; eklemli OXLAM-obezite serisi YOK; en yakın Petersen-lipidom + Curtin-ferroptosis + Coker-Ultra + Heintz-CYP2B6-fare + Thompson-maternal-OXLAM + Evans-HepG2 buradan)
- **Q2 (LA-trend-biyomonitoring):** `(linoleic acid) AND TITLE_ABS:(trend OR biomonitoring OR NHANES) AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=164`** (ilk-25 tarandı; eklemli serum-LA-trend × obezite-serisi YOK; en yakın Petersen-NHANES-özeti + CARDIA-BMI-modifikasyon + Igra-İsveç-prospektif buradan)
- **PMID doğrulama (tekil `EXT_ID`, core):** 42089153 ✓ / 37360299 ✓ / 41825739 ✓ (her biri `hitCount=1` zincirinde doğrulandı; `inEPMC:Y/inPMC:Y` Lai + Chen açık, `hasSuppl:Y` Lai + Chen; Maki kapalı `inEPMC:N/inPMC:N`)
- **Retraction-iz:** `EXT_ID:42089153 OR EXT_ID:37360299 OR EXT_ID:41825739 OR EXT_ID:41025449 AND PUB_TYPE:"Retraction"` → **`hitCount=0`**
- **Web kanalı:** denendi 2026-11-06 (1 sorgu: `linoleic acid OXLAM 9-HODE 13-HODE trend cohort obesity BMI time series 2026`) → sağlayıcı kotası (`402 Exa free allowance exhausted` / `$10.02/$10.00`) → web-tamamlayıcı **yapılamadı**, başarısızlık kayıtlı. Av Europe PMC-birincildir.
- **Limit:** Başlık/özet düzeyi; tam-metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1). Q0'da 29 başlık taranmadı (uzun-kuyruk kaçırması mümkün). 4-HNE görev-sorgusunda YOK (analit-kapsam eksiği olarak kayıtlı; Q1/Q2'de 4-HNE-özel dize çalıştırılmadı).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 104 kayıt (2026-11-06 Europe PMC REST, lite, `hitCount=104`) — 75/104 başlık okundu (s.1: 1-25, s.2: 26-50, s.3: 51-75), üç-kavramı Fig/Tab düzeyinde birlikte taşıyan eklemli seri YOK | — | — | — | Europe PMC REST (hitCount=104, cursor `*` → `AoIIP9x3MSg1MTU2NjMyMw==` → `AoIIP2EHfigzNjg0ODYwMg==` → `AoIIPwEFeyg0MjA4NTE5MA==`) |
| Uygun LA-akısı-obezite/BMI zaman-serisi (≥2 nokta + eş-ölçüm) | beklenen ≥1 | 0 (sıfır) | — | — | — | bu kayıt (tarama) |
| En yakın aday-1: Lai-UKBiobank dolaşan-LA × adiposite [TASLAK — kapalı-hüküm, Fig açılmadı] | — | Lai ve ark. Br J Nutr 2026 (PMID 42089153, doğrulanmış; `inEPMC:Y/inPMC:Y`, PMCID PMC13311458 açık, `hasSuppl:Y`, citedBy 2, retraction `hitCount=0`). Kesitsel n=272587 (%54 kadın, ort-yaş 57) + longitudinal n=58335 (%51 kadın, ort-yaş 55). Dolaşan-LA × WC/kilo/FM prospektif-kohort; serum-LA-trend × obezite-prevalans EKLEMLİ-serisi DEĞİL, OXLAM kolu YOK | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK, hükme girmez) |
| En yakın aday-2: Chen-CHNS diyet-LA × overweight/obezite [TASLAK] | — | Chen ve ark. Front Nutr 2023 (PMID 37360299, doğrulanmış; PMCID PMC10285060 açık, `hasSuppl:Y`, citedBy 6). n=8742 (başlangıçta normal-kilo), medyan 7y izlem, 2753 insidans. Diyet-LA kohortu; serum-LA serisi DEĞİL, OXLAM YOK | — | — | — | Europe PMC core özet (Fig açılmadı → TASLAK) |
| Aday-3: Maki-Aegis serum-LA × inflamasyon [TASLAK] | — | Maki ve ark. J Nutr 2026 (PMID 41825739, doğrulanmış; kapalı, `inEPMC:N/inPMC:N`, citedBy 2). n=2133 (%63,3 kadın, ort-yaş 50,4, ort-BMI 29,2). Serum-LA × hs-CRP/glikoprotein-asetil/sICAM-1 kesiti; BMI yalnızca-kovaryat, seri DEĞİL | — | — | — | Europe PMC core özet (Fig açılmadı → TASLAK) |
| Aday-4: CARDIA BMI-modifikasyon [TASLAK] | — | Hullings ve ark. JAHA 2025 (PMID 41025449, açık, PMCID PMC12684625, `hasSuppl:Y`). Diyet-kalitesi × dolaşan-metabolit, BMI-modifikasyonlu; LA-serisi DEĞİL, oksilipin-eş-seri YOK | — | — | — | Q0 s.1 lite başlık (derin-doğrulama yapılmadı) |
| Aday-5: İsveç PUFA-biomarker prospektif [TASLAK] | — | Igra ve ark. Am J Clin Nutr 2025 (PMID 40044394, açık). Çocukluk/ergenlik diyet-PUFA-biomarker × genç-erişkin kardiyometabolik-risk prospektifi; adiposite-sonlanım dolaylı, OXLAM YOK | — | — | — | Q0 s.1 lite başlık |
| OXLAM kolu adayları [TASLAK — hepsi seri-DEĞİL] | — | Petersen 2026 J Lipid Res (PMID 41456639, açık): obezite/insülin-direnzi × insan plazma-lipidomu (kesit-lipidom). Curtin 2026 Science (PMID 42721252, açık): yağsız-adiposit oksilipin × ferroptosis-kanser (fare-ağırlıklı + insan-hücresi). Coker 2026 Mil Med (PMID 41525801, açık): Yukon-Ultra akut-oksilipin-yanıtı (tek-yarış, n-küçük). Heintz 2022 PLoS One (PMID 36520866, açık): insan-CYP2B6 × fare-diyet-obezite (hayvan). Thompson 2022 Int J Mol Sci (PMID 35054892, açık): maternal-umbilikal OXLAM × infant-büyüme. Evans 2024 PLEFA (PMID 39142221, kapalı): 9-HODE/9-HOTrE × HepG2-mitokondri (hücre) | — | — | — | Q1 lite (158'in ilk-25'i; hepsi ayrı-satır) |
| Derlemeler (seri DEĞİL) | — | Misheva 2022 Metabolites (OXLAM × NAFLD/obezite/T2D derlemesi). Chen 2026 Front Endocrinol umbrella-derleme (lipid-biomarker × T2D). Akhgarjand 2024 Front Nutr (CLA-supplement × lipid sistematik-derleme) | — | — | — | başlık (derleme; birincil seri değil) |
| Hayvan/hücre/vekil (seri DEĞİL) | — | Yukarıda Heintz-fare + Evans-HepG2 + Vaittinen 2022 FADS1 × LA-diyeti-adipoz-inflamasyon (PMID 35701670, RCT-aday) + Kaji 2024 4-hidroksi-YA × 3T3-L1 (PMID 38834535, hücre) + Zhu 2021 LA-oksilipin × hava-kirliliği-değişimi (PMID 34089746, çevre-vekil) | — | — | — | başlık (AYRI) |
| OXLAM-özel alt-sorgu | — | `(OXLAM OR "9-HODE" OR "13-HODE") AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=158`** (ilk-25 tarandı). Eklemli popülasyon-serisi YOK | — | — | — | Europe PMC REST lite 2026-11-06 |
| LA-trend-biyomonitoring alt-sorgu | — | `(linoleic acid) AND TITLE_ABS:(trend OR biomonitoring OR NHANES) AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=164`** (ilk-25 tarandı, gürültülü: immünoterapi/BMI + jinekoloji + sirkadiyen-kesitler). Eklemli serum-LA-trend × obezite-prevalans serisi YOK | — | — | — | Europe PMC REST lite 2026-11-06 |
| Web tamamlayıcı | — | 1 sorgu denendi 2026-11-06 → kota-başarısızlığı (`402`); eklemli seri web'de de YOK (kota-notuyla) | — | — | — | websearch 2026-11-06 |
| PMID doğrulama | 3/3 bulundu | 42089153, 37360299, 41825739 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (retraction-taraması `hitCount=0`) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanamaz (ortak seri yok; seri-1 oranlarına CI hesaplanmadı — iddia üretilmiyor)
- **Baz değer ve mutlak ölçek (K8):** Ortak (LA×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Serum-LA-tekil K8 bu turda kurulmadı (matriks+yöntem+dönem+n dörtlüsü Fig'den çıkarılmadı). Obezite-tekil K8 bu kayda taşınmadı (önceki-tur Fig-alıntısı bu turda yeniden-iddia yazılmadı → D4 tavanı).
- **Doz–yanıt (K4):** uygulanmaz (eklemli seri yok). NOT: Lai-özetindeki LA-kantil-gradyanları + Chen-özetindeki LA-kartil-HR'ları doz-yanıt DEĞİLDİR (kapalı, TASLAK, biri dolaşan-biri diyet).
- **Zaman seyri:** ≥2 zaman-noktalı serum-LA/OXLAM-obezite/BMI eş-serisi 104 + Q1-158 + Q2-164 taramasında YOK. En yakın zaman-izi: Lai'de kesitsel + longitudinal-tekrar (n=58335 yıllık-değişim; ulusal-trend serisi DEĞİL) + Chen'de 7y-diyet-kohortu (biyomonitoring-seri DEĞİL) + Igra'da çocukluk→genç-erişkin prospektifi (LA-seri DEĞİL).
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %72 ana-sorgu (75/104 başlık) + Q1 ilk-25/158 + Q2 ilk-25/164 + 3 PMID-doğrulama; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir; Q0'da 29 başlık taranmadı
- **Raporlanan ama tabloda olmayan / yalnızca özet-düzeyinde kalan iz (K1 gereği tablo-dışı, hükümsüz):** Lai-özetinde en-yüksek-LA-kantili × WC −11,04 cm + kilo −11,77 kg + FM −7,87 kg + non-LA-n-6 × WC +1,46 cm beyanı + Chen-özetinde n-6-PUFA HR 1,13 + LA HR 1,11 (Q4/Q1, marjinal-pozitif) + Maki-özetinde LA × hs-CRP/glikoprotein-asetil/sICAM-1 invers-korelasyon (r −0,049/−0,455) beyanı — tümü özet-izdir; Fig-doğrulanmadan etki-kanıtı sayılmaz. Fig-çıkarımı yapacak kişi tam-metin Tab/Fig'den N, bazal BMI/kilo, Δkg/ΔBMI, izlem-süresi, ayar-kümesini çıksın.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) serum-LA/OXLAM-obezite/BMI eş-serisi YOK. En yakın kayıtlar gerçek eş-seri değildir: Lai-UKBiobank (kesitsel n=272587 + longitudinal n=58335) dolaşan-LA × adiposite prospektif-kohortudur (ulusal-biyomonitoring serisi DEĞİL, OXLAM YOK); Chen-CHNS (n=8742, 2753 insidans) diyet-LA kohortudur (serum-seri DEĞİL); Maki-Aegis (n=2133) serum-LA × inflamasyon kesitidir (BMI-yalnızca-kovaryat); OXLAM-kanadı lipidom-kesitleri + fare/hücre + akut-egzersiz yanıtlarından ibarettir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "LA-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Q0 `hitCount=104` / Q1 `158` / Q2 `164` "kilo-sinyali" DEĞİLDİR (çoğu kesit/derleme/hayvan/preprint + başlık-dışı linoleik-geçişi taşır). Lai'deki −11-kg-farklar popülasyon-etki-kanıtı olarak OKUNAMAZ (kapalı, TASLAK, tek-kohort). Chen'deki HR-1,11'ler serum-LA-kanıtı olarak OKUNAMAZ (diyet-ölçümü, TASLAK). Maki'deki invers-korelasyonlar OXLAM-yolu-kanıtı olarak OKUNAMAZ (kesitsel, kapalı, TASLAK).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: obezite → serum-LA-seyreltme/depo-etkisi + kilo-değişimi → oksilipin-mobilizasyonu + diyet-LA ↔ adiposite-diyeti karışması yönü bulandırır; veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Lai ve ark.: yüksek-dolaşan-LA düşük-WC/kilo/FM-ile-ilişkili + non-LA-n-6 ters-yönlü iddiası (kesitsel + longitudinal; özet-düzeyi). Chen ve ark.: yüksek-diyet-MUFA düşük-obezite-riski + diyet-LA/n-6 marjinal-yüksek-risk iddiası (kohort; özet-düzeyi). Maki ve ark.: dolaşan-n-6/LA proinflamatuar-değil, ters-ilişkili iddiası (kesit; özet-düzeyi). Curtin ve ark.: yağsız-adiposit-oksilipin ferroptosis-aracılı meme-kanseri-kısıtlaması iddiası (fare-ağırlıklı; başlık-düzeyi). Misheva ve ark.: oksilipinler NAFLD/obezite/T2D'de rol-oynar iddiası (derleme; başlık-düzeyi).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Lai-yönü kendi-özetinde tutarlıdır ancak eş-seri kolu taşımadığı için eklemli-ölçekte okunamaz. Chen-yönü kendi-kohortunda tutarlıdır ancak serum-matrisine taşınamaz. Maki-yönü kendi-kesitinde tutarlıdır ancak BMI-serisi değildir. Diğer üç iddia kapalı/hayvan/derleme-metindir (Fig-görülmedi) ve bu kayıtta hükme girmez; yazar-iddiaları doğrulanmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Aleyhte-veri (dolu — makası/iddiaları zayıflatan her satır):**
  1. Lai-ters-yönü (TASLAK-özet): en-yüksek-LA-kantili × WC −11,04 cm + kilo −11,77 kg + FM −7,87 kg — beklenen LA-obesojen-yönün TERSİNE dolaşan-LA × düşük-adiposite; VA-186 LA-akısı-kırılma-beklentisini zayıflatır (kohort, seri DEĞİL).
  2. Chen-yön-çelişkisi (TASLAK-özet): diyet-LA HR 1,11 (marjinal-pozitif) × n-6 HR 1,13 — Lai-dolaşan-tersi ile AYNI-yönde-değil; dolaşan-vs-diyet ayrışması + Çin-popülasyonu-özgüllüğü uyarısı (kohort, serum DEĞİL).
  3. Maki-tavanı (TASLAK-özet): serum-LA × hs-CRP/glikoprotein-asetil/sICAM-1 invers-korelasyon (r −0,05/−0,46) — proinflamatuar-LA→OXLAM-yolu beklentisinin TERSİNE iz (kesit).
  4. Petersen-NHANES notu (başlık-düzeyi, PMID PMC6818845 — abstract-kayıt): plazma-LA × az-adiposite + düşük-metabolik-sendrom — Lai-ters-yönünü destekleyen ikinci-kesit; seri yerine konamaz.
  5. CARDIA-tavanı (başlık-düzeyi, PMID 41025449): BMI diyet-kalitesi × metabolit-ilişkisini modifiye-eder — LA-etkisi BMI-tabakalı, popülasyon-trend-kanıtı DEĞİL.
  6. OXLAM-boşluğu: Q1-158'de insan-OXLAM × obezite EKLEMLİ-serisi YOK; en-yakın insan-izleri lipidom-kesiti (Petersen-41456639) + maternal-OXLAM × infant-büyüme (Thompson-35054892) + akut-Ultra-yanıtı (Coker-41525801) — hiçbiri ≥2-noktalı eş-seri DEĞİL.
  7. Hayvan/hücre-tavanı: Curtin-ferroptosis + Heintz-CYP2B6-fare + Evans-HepG2-9-HODE + Kaji-3T3-L1-4-hidroksi + Vaittinen-FADS1-RCT insan-serisi yerine konamaz.
  8. Matriks-tavanı: serum-LA tek-ölçüm ulusal-yıllık-trend yerine konamaz; açlık/diyet-günü/esterifikasyon-fraksiyonu (fosfolipid vs total) + yaş/cinsiyet/SES tabakalanması dışlanamaz (Fig-açılmadan taşınmaz).
  9. Kesit-derleme-tavanı: Misheva-2022 + Chen-2026-umbrella + Akhgarjand-CLA-derlemesi trend taşımaz; atıf-sayıları (Wu-FORCE 247 / Yammine-EPIC 28) kanıt-ağırlığı DEĞİLDİR.
  10. Atanmış-dize gürültüsü: `hitCount=104` kanıt-sayısı DEĞİLDİR; ilk-75'in çoğu diyabet/KV/uyku/kanser-sonlanımlı veya kesit/derleme/hayvan/preprint + `TITLE_ABS` tam-metindeki serileri kaçırır; 29 başlık taranmadı; 4-HNE görev-dizesinde YOK.
  11. Önceki-tur-makas notu (hükme girmez): LA-artarken-obezite-artar türü ekolojik-makas bu turda kurulmadı (çift-seri YOK); tek-kol-trendler eklemli-kanıt DEĞİL.
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + 3 core-özet; tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Q1-158/Q2-164'ün ilk-25'i tarandı (uzun-kuyruk kaçmış olabilir); websearch-API 402 nedeniyle genel-web tamamlayıcı yapılamadı.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); seri-1 oranlarına CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (tarama kaydı; Lai FARI/OmegaQuant-destekli, Maki Lilly/IU-destekli, detayı Fig-açılmadan taşınmadı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + `hitCount`lar (104 / 158 / 164) + sayfa-2/3 cursor-izleri + 3 PMID-doğrulama + 1 retraction-izi (`hitCount=0`) + web-402-izi bu kayıttadır; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).
- **Omurga kilidi:** H-kartı/iddia-defteri/ledger/Z/sentez/INDEX/chunk yeniden okunmadı/yazılmadı; önceki-tur Fig-sayıları bu turda yeniden-iddia olarak yazılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız popülasyon-prevalans tahminlerine karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lai HTM ve ark. Br J Nutr 2026 (PMID 42089153, PMCID PMC13311458 + suppl — dolaşan-LA × WC/kilo/FM Tab/Fig-doğrulaması için ADAY, kohort); Chen W ve ark. Front Nutr 2023 (PMID 37360299, PMCID PMC10285060 + suppl — diyet-LA × obezite-insidans Tab/Fig için ADAY, kohort); Maki KC ve ark. J Nutr 2026 (PMID 41825739, kapalı — serum-LA × inflamasyon Tab/Fig için ADAY, kesit); Hullings AG ve ark. JAHA 2025 (PMID 41025449, PMCID PMC12684625 + suppl — CARDIA Tab/Fig için ADAY, BMI-modifikasyon teyidi); Petersen MC ve ark. J Lipid Res 2026 (PMID 41456639 — insan-lipidom Tab/Fig için ADAY, OXLAM-kolu).
- **Açtığı veri açığı:** serum-LA (dolaşan-LA, yöntem+dönem+n dörtlülü) + OXLAM/9-HODE/13-HODE/4-HNE eş-ölçümlü, ≥2 zaman-noktalı, matriks+yöntem+dönem+n dörtlülü ulusal/kohort/sentinel eş-seri YOK; tekrarlı-serum-LA + DXA/kilo prospektif-kohortu ayrıca YOK; bu açık kapatılmadan VA-186 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

- **Birim:** tarama kaydı (Fig-doğrulanmadı → TASLAK; önceki-tur alıntısı yok, D4 tavanı) · **Evren:** Europe PMC atanmış-dize 104 (75/104 başlık tarandı, 3 sayfa) + alt-sorgular (OXLAM-özel 25/158 + LA-trend ilk-25/164) + 3 PMID hedef-doğrulama · **Dönüm:** eklemli-seri YOK (D4/E3 tavanı, abstract-hüküm YOK)
- **Arama damgası:** TEK atanmış-sorgu (yukarıda verbatim) + s.2/s.3 cursor-izleri + 3 EXT_ID-doğrulama + 1 retraction-izi (`hitCount=0`) + web-402-izi, 2026-11-06
- **Arama kaydı dosyada:** KÜNYE + TASARIM + VERİ (hitCount/cursor/URL-iz) + web-402-izi bu dosyadadır; harici ledger/Z/sentez/INDEX'e yazılmadı

[Europe PMC tekrar-üretim URL'si (sayfa-1)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(linoleic%20OR%20OXLAM%20OR%20%229-HODE%22%20OR%20%2213-HODE%22)%20AND%20TITLE_ABS:(trend%20OR%20cohort)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20adiposity)&format=json&pageSize=25&resultType=lite)
