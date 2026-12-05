# ÇALIŞMA KAYDI — va171-seri-avi (T415 VA-171: kesintisiz-psikotrop-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (psikotrop-reçete × obezite/BMI/kilo × zaman-serisi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.

## KÜNYE
- **Başlık:** Kesintisiz psikotrop-obezite reçete-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır (bu sorgunun Fig-hükmü için tam-metin Fig/Tab çıkarımı yapılmadı; Heald 2025 PMC12255610 açık-erişim ancak bu turda gövde/Fig açılmadı → TASLAK)
- **Supplement okundu mu:** uygulanmaz (aday suppl durumları VERİ'de not edildi, içerik okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T415 VA-171 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar arama-meta + özet düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** reçete-trend × kilo-serisi bağlam katmanı (mekanizma-dışı; kesin katman eşleşmesini ana oturum yapar)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (birey-düzey maruziyet-sonuç kohortları EKLEMLİ-trend SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core) + web tamamlayıcı (denendi, oran-sınırı); damga tarihi 2026-11-06
- **n:** ana sorgu 422 isabet; ilk 25 kayıt başlık-düzeyde tarandı
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(psychotropic OR antipsychotic OR antidepressant) AND TITLE_ABS:(trend OR prescription) AND TITLE_ABS:(obesity OR BMI OR weight)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 42874604, 40817129, 41274552, 39323217, 40801228, 40536599) + CITED-sıralı gürültü kontrolü + web tamamlayıcı denemesi
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) psikotrop/antipsikotik/antidepresan etiketi + reçete/trend + obezite/BMI/kilo eş-zamanlı ölçümü (ulusal-reçete-kaydı × ulusal-obezite-kaydı; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda/dönem) Fig/Tab/tam-metin-gövdeden, (c) birey-düzey reçete-maruziyeti + kilo-sonucu kohortları / kesitsel ITS-kolları EKLEMLİ-trend SAYILMAZ (AYRI sayılır)
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü (Fig açılmadı) + PMID Europe PMC doğrulaması (isOpenAccess, pubType, retraction bayrağı)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil — uygulanmaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 422 kayıt (2026-11-06 Europe PMC REST, core, pageSize=25) — ilk 25 başlık tek-tek okundu, üç-kavramı Fig/Tab-düzeyinde birleştiren eklemli-seri YOK | — | — | — | Europe PMC REST (hitCount=422) |
| Uygun eklemli-seri (≥2 zaman noktası + reçete-kaynağı + obezite-kaynağı + aynı-Fig/Tab dörtlüsü) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| En yakın aday-1 (birey-düzey ITS, ulusal trend DEĞİL) | — | Bazo-Alvarez ve ark. Lancet Psychiatry 2026;13(11):955-965 (PMID 42874604, doğrulanmış; firstPub 2026-11-01; OA=N; suppl=N; geri çekilme bayrağı YOK): CPRD Aurum, 01.01.2000–07.06.2023, 18-59 yaş SMI; ikinci oral SGA reçetesi ≤90 günde; birey-düzey kesintili-zaman-serisi (linear spline) HbA1c + kilo yörüngesi. Ulusal reçete-hacmi-serisi × ulusal obezite-serisi İÇERMEZ → AYRI | − | − | — | özet-düzeyi (tam-metin/Fig yok → TASLAK) |
| En yakın aday-2 (5-y kohort, trend DEĞİL) | — | Heald ve ark. Neurol Ther 2025;14:1657-1670 (PMID 40536599, doğrulanmış; PMCID PMC12255610; OA=Y; suppl=N; citedBy 2): n=17.570, ilk-tanı sonrası 5-y izlem; obezite-kategorisi kadın %30→%43, erkek %26→%39; %42 kilo-artırmadı. Birey-kohort, eklemli-trend DEĞİL → AYRI | +13 pp kadın; +13 pp erkek (kategori) | — | — | özet-düzeyi (Fig açılmadı → TASLAK) |
| En yakın aday-3 (BMI-z kohort, trend DEĞİL) | — | Genç-antidepresan BMI-z (PMID 41274552, doğrulanmış; firstPub 2025-11-21; OA kapalı; suppl=N): 11 ABD sistemi, 2010-2019, n=67.039 (5–<19,5 yaş); 12-ay BMI-z değişimi özet-düzeyde (sertralin ~0,10; sitalopram/essitalopram/fluoksetin ~0,18; bupropion negatif-yönlü). Ulusal reçete-serisi YOK → AYRI | — | — | — | özet-düzeyi (TASLAK) |
| En yakın aday-4 (günlük-kullanım yörüngesi, n=92, trend DEĞİL) | — | Trajectories daily use + weight FEP (PMID 39323217, doğrulanmış; PMCID PMC11457116; suppl=Y): n=92 ilk-epizod psikoz, 6-hafta hastane izlemi; risperidon n=57 / olanzapin n=29 başlangıç; %48 ilk-ilaçta kaldı. Popülasyon serisi DEĞİL → AYRI | 39/92 escalasyon (özet) | — | — | özet-düzeyi (TASLAK) |
| En yakın aday-5 (izlem-oranı kesiti, trend DEĞİL) | — | Cardiometabolic monitoring AU primary care 2011-2017 (PMID 40801228, doğrulanmış; PMCID PMC12397537; suppl=Y): insidan-antipsikotik ≤18 yaş; ≥1 parametre izlem %55,9; kilo %39,1; BMI %31,2. İzlem-oranı kesiti, kilo-serisi DEĞİL → AYRI | %55,9 / %39,1 / %31,2 (izlem) | — | — | özet-düzeyi (TASLAK) |
| En yakın aday-6 (inkretin-kilo kohortu, trend DEĞİL) | — | Incretin weight loss across SGA (PMID 40817129, doğrulanmış; PMCID PMC12634428; suppl=Y): Epic Cosmos 06.2021-12.2023, n=66.574, BMI-ort 39,5; inkretin-kolu −2,17 kg; ≥%5-kayıp OR ~1,71. Müdahale-kohortu, reçete-trend DEĞİL → AYRI | −2,17 kg (özet) | — | %95 GA özet-düzeyde | özet-düzeyi (TASLAK) |
| CITED-sıralı gürültü kontrolü | — | CITED-desc ilk 5: 27508501 (440 atıf, antidepresan-güvenlilik derlemesi), 14731058 (366, benzodiazepin-kognisyon), 28883731 (266, AIWG-yönetim), 19339356 (201, antidepresan-diyabet), 6133736 (171, benzodiazepin-bağımlılık) — VA-171 Fig-adayı DEĞİL | — | — | — | Europe PMC REST 2026-11-06 |
| İlk-25 dökümü (kaynak \| ID \| yıl \| başlık-kırpıntı) | — | 1 MED 42501649 2026 fetal-ultrasound (dışı) / 2 MED 42874604 2026 ITS-HbA1c+kilo (aday-1) / 3 PPR1323097 2026 NHANES-kesit (preprint) / 4 MED 42594759 2026 GLP-1-reçete safety-net / 5 MED 40536599 2025 Heald-5y (aday-2) / 6 MED 41378657 2025 obezite-farmakoterapi derleme / 7 MED 42623271 2026 paliperidon-6ay/3ay post-hoc / 8 MED 42834562 2026 histerektomi-enfeksiyon (dışı) / 9 MED 41727810 2026 liraglutid-vs-metformin psikiyatri / 10 MED 42568808 2026 vaka-sunumu (dışı) / 11 PPR1067886 2025 antidepresan-genetik (preprint) / 12 MED 42714565 2026 oksitosin-T3/T4 (dışı) / 13 MED 39662387 2025 REAP-BD LAI (trend-yok) / 14 MED 40817129 2025 inkretin-SGA (aday-6) / 15 MED 40801228 2025 izlem-oranı (aday-5) / 16 MED 42578538 2026 bipolar-reçete-trendi (kilo-serisi YOK → AYRI) / 17 MED 42722435 2026 CPAP-depresyon (dışı) / 18 MED 42869415 2026 oral-sıvı-BMI (dışı) / 19 MED 41274552 2025 BMI-z-genç (aday-3) / 20 MED 42392966 2026 UKU-SERS askeri (dışı) / 21 MED 40491244 2025 adjunctive-antidepresan Asya (trend-yok) / 22 MED 39323217 2024 günlük-yörünge (aday-4) / 23 MED 40830362 2025 farmakogenetik-GWAS (trend-yok) / 24 MED 38127310 2023 metformin-çocuk (müdahale) / 25 MED 42788194 2026 narkotik-trend Kore (konu-dışı) | — | — | — | Europe PMC REST 2026-11-06 |
| Tamamlayıcı web araması | — | `antipsychotic prescription trend obesity BMI time series` + `Lancet Psychiatry 2026 HbA1c weight antipsychotic ITS CPRD Aurum` — 2026-11-06 denendi, arama-altyapısı 429 oran-sınırı döndü (3 deneme: 2 deep + 1 fast) → web-kanıt YOK (yokluk-kanıtı değil, erişim-notu) | — | — | — | web 2026-11-06 |
| PMID doğrulama | 6/6 bulundu | 42874604, 40817129, 41274552, 39323217, 40801228, 40536599 — Europe PMC EXT_ID ile doğrulandı; pubType içinde retraction/retracted/withdrawal YOK (6/6); düzeltme bayrağı YOK | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (eklemli-seri yok; aday özet-sayılarına CI/güç hesaplanmadı — iddia üretilmiyor)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (reçete×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Aday-tekil K8'ler bu turda Fig/Tab'dan çıkarılmadı (TASLAK).
- **Doz–yanıt (K4):** uygulanmaz
- **Zaman seyri:** ≥2 zaman-noktalı reçete×obezite eş-serisi 25/422 + CITED-kontrol taramasında YOK. En yakın zaman-yapısı (aday-1 ITS, 2000-2023 birey-yörüngesi) ulusal-trend taşımaz.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama kısmi (25/422 başlık; 397 kayıt açılmadı → kapsam-dışı, TASLAK değil, yalnızca `taranmadı` notu)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) psikotrop-reçete × obezite/BMI/kilo eş-serisi YOK (0/25 taranan; 397 taranmadı). En yakın yapı (Bazo-Alvarez 2026 ITS, CPRD Aurum 2000-2023) gerçek bir birey-düzey kesintili-zaman-serisidir ancak ulusal reçete-hacmi-serisi × ulusal obezite-serisi dörtlüsünü taşımaz; Heald-5y / BMI-z-genç / günlük-yörünge / izlem-oranı / inkretin-kohortu birey-kohort veya kesit-oranlardır, trend×trend değildir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "psikotrop-kilo ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Bipolar-reçete-trendi (42578538) + ayrı kilo-kohortlarının yan-yana konması EKLEMLİ-seri olarak OKUNAMAZ. Aday-özet sayıları (Heald %30→%43, inkretin −2,17 kg, izlem %55,9) Fig-hükmü değildir (TASLAK).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: reçete-artışı ≠ maruziyet-artışı (doz/süre/kesinti bilinmeden yön iddia edilmez).
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)
- **Aleyhte-veri notu (AYRI-kanıtlar, TASLAK-düzey):** (a) Heald-5y obezite-kategorisi artışı (kadın %30→%43, erkek %26→%39) birey-kohort kilo-sinyalidir, reçete-trendle eklemli değildir; (b) inkretin-kohortu −2,17 kg kaybı SGA-kullananlarda kilo-dinamikleri olduğunu gösterir ama reçete-trend kanıtı değildir; (c) AU-izlem %55,9/%39,1 izlem-eksikliği kaydıdır, kilo-serisi değildir. Üçü de EKLEMLİ-seri-yokluğu hükmünü çürütmez, yalnızca ilişkinin ayrı-kanallarda izlendiğini gösterir.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Bazo-Alvarez ve ark.: erken glisemik-değişim zamanlaması + kilo-artışıyla paralellik sorusunu ITS ile ele alır (yazar iddiası; etki büyüklüğü bu kayıtta çıkarılmadı). Heald ve ark.: ilk-yıl antipsikotik-seçimi/polifarmasi 5-y kilo-artımını modüle eder (yazar iddiası). BMI-z-genç yazarları: başlatma/bağlılığın ilaç-bazında BMI-z etkisini hedef-deneme-öykünmesiyle kestirir (yazar iddiası). İnkretin-SGA yazarları: AIWG-beklenti kategorisine göre kilo-kaybı farkını kestirir (yazar iddiası).
- **Veriyle uyumlu mu:** değerlendirilemez (tam-metin/Fig açılmadı) · **Fark nerede:** özet-cümleler Fig-verisi yerine geçmez (D4/E3 tavan).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + başarısız web-tamamlayıcı (429); 397/422 kayıt açılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); hiçbir adayın Fig/Tab'ı açılmadı (gövde-sayıları D4 tavanda tutuldu); ITS-adayı OA-değil (Lancet Psychiatry) → Fig-doğrulama bu turda imkânsız.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); aday özet-sayılarına CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** aday COI'ları bu turda okunmadı (tam-metin açılmadı). Arama kaydının kendisi için fon beyanı yok.
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount (422) + PMID-doğrulamalar (6/6) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bazo-Alvarez JC ve ark. Lancet Psychiatry 2026;13:955-965 (PMID 42874604, DOI 10.1016/S2215-0366(26)00274-9, OA=N) — birey-ITS Fig/Tab K8 çıkarımı için BİRİNCİL ADAY (bu turda figürler açılmadı); Heald A ve ark. Neurol Ther 2025 (PMID 40536599, PMCID PMC12255610, açık-erişim) — 5-y Fig/Tab adayı; BMI-z-genç (PMID 41274552) — ilaç-bazında Fig adayı.
- **Açtığı veri açığı:** ulusal-reçete-kaydı (CPRD-Aurum/NHSBSA/Danimarka/MEPS) × ulusal-obezite-kaydı (HSE/NHANES) eş-serisi + aynı-Fig/Tab dörtlüsü YOK; bu açık kapatılmadan VA-171 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)
- **Arama kaydı (tekrar için):**
  - Sorgu (aynen): `TITLE_ABS:(psychotropic OR antipsychotic OR antidepressant) AND TITLE_ABS:(trend OR prescription) AND TITLE_ABS:(obesity OR BMI OR weight)`
  - REST (core, ilk-25): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(psychotropic%20OR%20antipsychotic%20OR%20antidepressant)%20AND%20TITLE_ABS:(trend%20OR%20prescription)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=core`
  - Damga: 2026-11-06; hitCount=422; CITED-desc kontrol aynı gün (gürültü kaydı yukarıda).
  - Doğrulama: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42874604&format=json&resultType=core` (+ 40817129 / 41274552 / 39323217 / 40801228 / 40536599).
