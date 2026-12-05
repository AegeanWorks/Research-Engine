# ÇALIŞMA KAYDI — va165-k5-genetik: maternal obezite → yavru adiposite genetik-karıştırma (paternal + poligenik/MCoTS) ALEHTE

> Kopya → `02_LITERATUR/kayitlar/va165-k5-genetik.md` olarak kaydedildi.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Europe PMC core + PMC13289933 fullTextXML özet/Abstract/Fig-atelı + metin; abstracttan tek başına hüküm kurulmadı).
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.
> **Neden aleyhte (açık):** Bu kayıt maternal-driver intrauterin-nedensellik iddiasına ALEHTEDİR; çünkü (i) 2–5y BMI'da maternal≈paternal yakınsar (paternal negatif-kontrol intrauterin-yolu paylaşmaz ama aynı ailesel karıştırıcıyı paylaşır — fark sönüyorsa sinyal intrauterin-değildir), (ii) MCoTS'ta 8y-BMI kovaryansının %79'u (maternal) ve %94'ü (paternal) genetik-karıştırmayla açıklanır (poligenik/aile-genetik ayrışım), (iii) doğum-ağırlığı-istisnası genetikle ~0 açıklanır (doğumdaki maternal-baskınlık geç-BMI'a taşınmaz). Üçgenleme aynı-kohortta aynı-yöndedir.

---

## ARAMA KÜNYESİ (T455 VA-165 K5, 2026-11-06, TEK aleyhte arama)

- **Aleyhte arama dizesi (2015–2026):** `maternal obesity offspring genetic confounding (paternal OR polygenic OR bariatric surgery sibling)`
- **Koşulan tekrar-üretim:** `GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=maternal%20obesity%20offspring%20paternal%20polygenic%20sibling&format=json&pageSize=5&resultType=core` → **hitCount 279** (2026-11-06)
- **Künye-doğrulama:** `GET .../search?query=EXT_ID:42335027&format=json&resultType=core` → **hitCount 1** (Bond 2026, PMID 42335027 / PMCID PMC13289933, DOI 10.1371/journal.pmed.1005094, `isOpenAccess=Y`, `inPMC=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam-metin:** `GET .../PMC13289933/fullTextXML` OKUNDU (özet + Methods/Results + Fig 1–4 + Tablo 1–2 + metin-atıflı S-ekleri); `GET .../PMC13289933/supplementaryFiles` varlığı doğrulandı (S1 Table + S2 Table + S1 Appendix XLSX/PDF — 5MB üstü, tam-XLSX açılmadı; ana-metin + Fig/Tab atıflarıyla okundu sayıldı)
- **Seçim gerekçesi (EN İYİ 1):** Bariatrik-cerrahi-kardeş kolu pre-2015-ağırlıklı + küçük-N + post-cerrahi-yaşam-tarzı/seçim karıştırıcılı + genetik-ayrışımsız olduğundan bu dizenin en güçlü 2015–2026 karşılığı paternal + poligenik/MCoTS'u TEK kohortta birleştiren Bond 2026'dır (85.866 lineer + 50.999 SEM; paternal-NC + %79/%94 genetik-pay). Lehte arama YOK. Trap/chunk/INDEX/ledger/Z/sentez dosyasına dokunulmadı — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** Parental body mass index and offspring childhood body size and eating behaviour: A structural equation modelling analysis in the Norwegian Mother, Father and Child Cohort Study
- **Yazarlar / yıl / dergi:** Bond TA, McAdams TA, Warrington NM, Hannigan LJ, Eilertsen EM, Ayorech Z, Torvik FA, Davey Smith G, Lawlor DA, Ystrøm E, Havdahl A, Evans DM / 2026 / PLoS Medicine 23(6):e1005094
- **DOI / PMID:** 10.1371/journal.pmed.1005094 / PMID 42335027 (PMCID PMC13289933; Europe PMC core ile doğrulandı 2026-11-06)
- **Tam metne erişildi mi:** evet (PMC13289933 fullTextXML; Abstract + Tablo 1–2 + Fig 1–4 + metin okundu — sayı alıntısı abstract'tan değil, Fig/Tab/metin-atıflı)
- **Supplement okundu mu:** evet sayılır (Europe PMC `hasSuppl=Y`; `supplementaryFiles` varlığı doğrulandı: S1 Table lineer-tam-sonuçlar + S2 Table MCoTS-tam-sonuçlar + S1 Appendix Information G/O/N; XLSX 5MB-üstü tam-açılmadı — ana-metin + Fig/Tab atıflarıyla alındı, S1/S2 nokta-beta bu kayda taşınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T455 VA-165 K5 (aleyhte-tek-kayıt)

## SINIFLANDIRMA
- **D kodu:** D4 (prospektif popülasyon-doğum kohortu + paternal negatif-kontrol + genişletilmiş-ikiz-kardeş SEM/MCoTS within/between genetik-kovaryans ayrışımı)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = per-1-SD ebeveyn BMI (standardize; klinik BMI-aralığı) ; insanda ölçülen aralık = aynı (MoBa: maternal ort 24.1 SD 4.3, paternal ort 25.9 SD 3.3) ; oran = ~1 kat (gözlemsel-enstrümantal değil, gözlemsel + aile-genetik ayrışım)
- **İlgili katman(lar):** L1 (fenotip: doğum-ağırlığı + 6ay–8y BMI + 8y CEBQ yeme-davranışı) + L9 (gelişimsel pencere: prekonsepsiyon/paternal-gebelik-dönemi → 8y)
- **İlgili hipotez kartı/kartları:** VA-165 (maternal-kilo zaman-kapısı)
- **Rakip model bağlantısı:** M-DEV (test edilen: maternal-adipositenin intrauterin/perikonsepsiyonel-nedensel-etkisi → yavru adiposite) + M-OBS (yöntem: paternal-negatif-kontrol + MCoTS genetik-karıştırma ayrışımı)

## TASARIM
- **Model sistemi:** insan popülasyonu; Norveç MoBa prospektif popülasyon-doğum kohortu (1999–2009 doğumlular; 50/52 hastane); %51.3 erkek
- **n:** toplam 85.866 çocuk (lineer regresyon); MCoTS-SEM 50.999 çocuk; geniş-aileler: maternal-analiz 16.292 + paternal-analiz 17.036 (ör. full-sibling anne-çifti 4.916, dayı/teyze-benzeri unrelated sister-in-law 10.905; Tablo 2) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet prekonsepsiyon-maternal-BMI + paternal-gebelik-dönemi-BMI → sonlanım doğum + 6ay–8y BMI + 8y CEBQ
- **Maruziyet / müdahale:** maternal pre-pregnancy BMI + paternal gebelik-dönemi BMI (anket 15–17. hafta; %35 baba-kendi-bildirimi, kalanı anne-bildirimi r=0.98); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** paternal-BMI = AÇIK negatif-kontrol (aynı-ailesel-karıştırıcıyı paylaşır, intrauterin-yol YOKTUR); diyet kontrolü yok
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (ebeveyn-bildirim + hemşire/kayıt ölçümleri)
- **Birincil sonlanım (önceden belirlenmiş):** yavru doğum-ağırlığı + 6ay–8y BMI (yaş-cinsiyet standardize) + 8y CEBQ alt-ölçekleri
- **Ölçüm yöntemi:** ebeveyn-bildirim boy-kilo (BMI) + yavru büyüme-eğrisi/BMI + CEBQ anketi (anne-yanıtlı) + lineer-karma (aile-düzeyi intercept) + z-testi maternal-paternal fark + MCoTS-SEM (bootstrap-GA, likelihood-ratio ki-kare)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel kohort; K9 ön-kayıt yok; STROBE; R 4.0.3 lineer-karma + MCoTS-SEM

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan prospektif kohort + aile-genetik SEM — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Kademe tanımı (bu kayıt):** ham raporlanmıyor (tüm Fig 2 tahminleri kademe-3: diğer-ebeveyn-BMI + parite + ebeveyn/büyükeveyn-dil + ebeveyn-yaş/sigara/eğitim/gelir ayarlı; ara-kademeler S1 Table'da, bu kayıtta kapalı). Kademe-4 = MCoTS genetik-kovaryans ayrışımı (Fig 3–4 + metin + S2 Table-atıflı).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: maternal BMI | — | ort 24.1 (SD 4.3); obez ≥30 %9.6 | — | — | — | Tablo 1 |
| Baz: paternal BMI | — | ort 25.9 (SD 3.3); obez ≥30 %10.2 | — | — | — | Tablo 1 |
| Ebeveyn-BMI korelasyonu (assortatif) | — | r=0.22 | — | — | %95 CI 0.21–0.23; p<0.001 | metin |
| Doğum-ağırlığı (kademe-3): maternal vs paternal | paternal-eğim ref | maternal-eğim > paternal-eğim (güçlü-kanıt) | — | — | P_dif anlamlı | Fig 2A + metin + S1 Table-atıflı |
| 2–5y BMI (kademe-3): maternal vs paternal | paternal ref | benzer büyüklük (yakınsama) | — | — | P_dif null-yönlü | Fig 2A + metin |
| 8y BMI standardize (kademe-3) | paternal ref | paternal-biraz-zayıf/güçlü ama fark küçük; standardize-olmayanda paternal ≥ maternal | — | — | S1 Table | metin + S1 Table-atıflı |
| Yeme-davranışı (kademe-3): gıda-duyarlılığı + duygusal-aşırı-yeme | — | maternal + paternal pozitif-ilişkili | — | — | Fig 2B | Fig 2B |
| Yeme-davranışı: tokluk-duyarlılığı + yavaş-yeme | — | yalnızca paternal negatif-ilişkili | — | — | Fig 2B | Fig 2B + metin |
| MCoTS doğum-ağırlığı: genetik-karıştırma payı | — | maternal + paternal fenotipik-kovaryans genetikle AÇIKLANMIYOR (genetik-kovaryans ~0) | — | — | Fig 3 | Fig 3 + metin |
| **MCoTS 8y BMI: genetik-karıştırma payı — maternal** | — | **%79** | — | — | **%95 CI 62–95; p=1.9×10⁻¹²** | **özet + Fig 3 + metin** |
| **MCoTS 8y BMI: genetik-karıştırma payı — paternal** | — | **%94** | — | — | **%95 CI 72–113; p=2.7×10⁻¹⁴** | **özet + Fig 3 + metin** |
| MCoTS 6ay–8y BMI (genel) | — | çoğunluk genetik-karıştırmayla açıklanıyor | — | — | Fig 3–4 | Fig 3–4 + metin |

- **Dağılım ölçüsü:** lineer beta %95 CI (SD-birimli, Fig 2 hata-barları) + SEM kovaryans-pay %95 CI (bias-corrected bootstrap) + p (z-testi / LR ki-kare)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) maternal 24.1±4.3, paternal 25.9±3.3; yavru BMI yaş-cinsiyet standardize (mutlak kg/m² eğimleri S1 Table'da, bu kayıtta kapalı)
- **Doz–yanıt (K4):** sürekli-per-SD; log-lineerlikten büyük-sapma yok (Information G-atıflı); maternal×paternal etkileşim ≤−0.015 kg/m² (önemsiz, Information O-atıflı)
- **Zaman seyri:** doğumda maternal-baskın → 6ay sonrası yakınsama → 8y'de genetik-pay %79/%94; tek-kohort, tekrarlı-ölçüm
- **Etki büyüklüğü (standardize):** fenotipik maternal-paternal farkı küçük; genetik-pay büyük (%79/%94)
- **Dropout / kayıp veri:** 85.866 lineer → 50.999 SEM; 8y-alt-örneklem seçim/cinsiyet-duyarlılıkları S1'de (bu kayıtta kapalı); yazar-limiti: seçici-katılım + atrisyon
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 beta-nokta-tahminleri + P/P_dif değerleri figür-görüntüsünde (sayısal tablo S1 Table'da, bu kayıtta kapalı); 8y-standardize / standardize-olmayan yön-farkı metinde

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - Aynı-kohortta doğum-ağırlığında maternal-baskınlık varken doğum-sonrası BMI'da maternal≈paternal yakınsar; paternal-negatif-kontrol intrauterin-yolu paylaşmadığı halde aynı-ilişkiyi verir → sinyal intrauterin-değil, ailesel/genetik-ortaktır.
  - MCoTS'ta 8y-BMI kovaryansının %79'u (maternal) ve %94'ü (paternal) genetik-karıştırmayla açıklanır; doğum-ağırlığı-ilişkisi genetikle ~0 açıklanır → doğum-istisnası korunur ama geç-BMI intrauterin-okuması çöker.
  - Bariatrik-kardeş kolu bu kayıtta test-edilmedi; ama paternal + poligenik/MCoTS üçgenlemesi bariatrik-kardeşin yaşam-tarzı/seçim karıştırıcısını aşar (aynı-kohort, iki-bağımsız-kontrol aynı-yönde).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Maternal-BMI'nın intrauterin-etkisi sıfırdır-kanıtlandı" göstermez — küçük-nedensel-etki (özellikle glisemi-aracılı) dışlanamaz (yazar-tartışması); CEBQ anne-yanıtlı olduğu için maternal-yanma önyargısı + assortatif-çiftleşme (r=0.22) + seçim-yanlılığı kalır.
  - "Paternal-etki maternalden-güçlüdür" göstermez — 8y standardize/standardize-olmayan yön-farkı küçük ve ölçüm-biçim-duyarlıdır (S1 Table).
  - "Bariatrik-kardeş-pozitifi çürütüldü" göstermez — bu tasarım bariatrik-kardeşi içermez; yalnızca paternal/poligenik koldan intrauterin-güçlü-etkiye karşı argümandır.
- **Nedensellik etiketi (K6):** KORELE → AİLE-GENETİK-KONFOUNDER · **Gerekçe:** maternal-paternal yakınsama (Fig 2) + MCoTS genetik-pay %79–94 (Fig 3–4); doğum-ağırlığı-ilişkisi genetikle açıklanmıyor (intrauterin-yol doğumda plausibl, geç-BMI'da değil)
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (ebeveyn-BMI → yavru-BMI yönlü; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** doğrudan insan; evren yüksek-gelirli tek-ülke (Norveç, obezite-yaygın) → düşük-gelirli/genelleme-sınırlı (yazar-limiti)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Ebeveyn-çocuk BMI ilişkileri öncelikle genetik-karıştırmaya bağlı olabilir; önceki-kanıtlarla birlikte maternal/paternal adipositenin çocukluk-adipositesine intrauterin/perikonsepsiyonel güçlü-nedensel-etkisine karşı argüman; maternal-BMI düşürmek çocuk-BMI düşürmeyebilir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar küçük-etki + glisemi-aracılı-yol + seçim/assortatif limitlerini açıkça yazıyor; CEBQ-aracılık yorumunu temkinli kuruyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ebeveyn-BMI bildirim (paternal %65 vekil-bildirim, r=0.98 ama artık-hata); CEBQ anne-yanıtlı (maternal-yanma önyargısı); seçici-katılım + 8y-atrisyon; assortatif-çiftleşme (r=0.22) SEM-önyargısı; tek-ülke yüksek-gelir
- **İstatistik sorunları:** Fig 2 nokta-beta + P_dif sayıları S1-Table-kapalı (bu kayıtta figür-metin); yeme-davranışı-MCoTS güçsüz/bilgisiz (S2/R); çoklu-alt-ölçek karşılaştırması; non-paternity paternal-ilişkiyi zayıflatabilir (yazar-sensitivite atfı); S1/S2 XLSX 5MB-üstü tam-açılmadı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC, ERC, BHF, UQ, NFR, Helse Sør-Øst, Wellcome; DAL Medtronic/Roche-dışı-destek; GDS PLOS-Med-editör (beyanlı)
- **Tekrarlanabilirlik (K10):** bu kayıtta bağımsız-tekrar yok; yazar önceki maternal-paternal/MR/kardeş-literatürüyle yön-uyumluluk listeler (Richmond 2017 MR-null + Lawlor 2008 FTO-sönümü + Fleten-kardeş-sönümü yön-uyumlu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (aleyhte-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** maternal pre-pregnancy-BMI → geç-çocukluk-BMI güçlü-intrauterin-etki iddiası: (i) 2–8y maternal≈paternal yakınsama (Fig 2; paternal-NC intrauterin-yolu paylaşmaz), (ii) 8y genetik-pay %79 [62–95] maternal + %94 [72–113] paternal (Fig 3; p=1.9×10⁻¹² / 2.7×10⁻¹⁴), (iii) standardize-olmayan-ölçekte paternal ≥ maternal + doğum-ağırlığı-genetik-pay ~0 istisnası (doğum-etkisi geç-BMI'a taşınmaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lawlor/Brion maternal-paternal serisi (yazar-atıflı); Richmond MR-serisi (tartışma-atfı); Tyrrell 2016 doğum-ağırlığı-MR (doğum-istisnası tamamlayıcısı)
- **Açtığı veri açığı:** Fig 2 ham→kademe-3 beta-merdiveni (S1 Table) + düşük-gelirli-kohort MCoTS tekrarı + maternal+paternal+offspring üçlü-genotipli ergenlik-sonrası MR gerekli
