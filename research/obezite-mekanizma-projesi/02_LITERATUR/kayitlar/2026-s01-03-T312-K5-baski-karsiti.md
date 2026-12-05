# ÇALIŞMA KAYDI — S01.3 T312 K5 ADVERSARİAL KARŞI-KANIT AVCI (baskı-üst-sınırı hipotezine karşı, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı yalnızca tam-metin XML'den alınan Fig/metin-düzeyi hücrelerden yazıldı; abstract/web-düzeyinden taşınan her sayı kaynağıyla işaretlendi ve Fig-borcu listelendi. Sayı UYDURULMADI.
> **K5 brifi:** Hedef hipotez "GLP-1-baskısı 2021-23 NHANES dilimini anlamlı kirletir (trend-hükümleri şüpheli)" — bu kayıt SADECE (a) uptake-tahminlerini AŞAĞI ÇEKEN en güçlü kanıtı ve (b) baskıyı SIFIRLAYAN mekanik argümanı toplar. Lehte bulgular bu kayda YAZILMADI (lehte taraf `2026-s01-03-T312-L1-uptake.md`'de).
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.3 turu T312 K5 — ADVERSARİAL karşı-kanıt avı: (a) uptake-tahminlerini aşağı çeken kanıt (öz-bildirim-abartısı, reçete-vs-kullanım farkı, düşük-uyum/persistans, doz-kısıtları, tedarik-kısıtları) + (b) baskıyı sıfırlayan mekanik argüman (kilo-etkisi popülasyon-önemsiz, zamanlama-uyumsuzluğu)
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.3, T312-K5
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (2 PMC tam-metin XML okundu: PMC13646385 + PMC13529306; diğer adaylar abstract/web-düzeyi → kayıt o adaylar için **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T312-K5

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama) + K5-avı
- **İlgili hipotez kartı/kartları:** S01.3 baskı-üst-sınırı hipotezi ("GLP-1-baskısı 2021-23 NHANES dilimini anlamlı kirletir"); kart no bu dosyada verilmedi
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`) + web (FDA/CDC/KFF/Prime) ; insan/hayvan/hücre yok (literatür taraması)
- **n:** aday havuzları V1'de koldan-kola (hitCount'lar V1 tablosunda; örn. A1=531, A2=1530, A3=503, A4=1114, A5=1142, yıl-filtreli üçlü 2318/1286/284); yıl aralığı 2021-2026 (yıl-filtreli kollarda), damga 2026-11-04 ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** ADVERSARİAL arama dizeleri, aynen (V1 tablosunda tam URL + sorgu metni)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'ları al; (2) uptake'i AŞAĞI çeken en güçlü adayları öne çıkar (öz-bildirim-abartısı, reçete-vs-kullanım farkı, düşük-uyum/persistans, doz-kısıtları, tedarik-kısıtları); (3) baskıyı SIFIRLAYAN mekanik argümanı kur (kilo-etkisi popülasyon-önemsiz + zamanlama-uyumsuzluğu); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma; (5) lehte bulguları bu kayda YAZMA
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=10-25`, `format=json`; sıralama K5-relevans sırası (ABD-persistans/klaim > tedarik-kısıtı > geri-alım > yöntem-farkı); web'de FDA/CDC/KFF/Prime birincil sayfaları
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen tekrarlanabilir)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| K5a-A1 persistans (dar) | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(semaglutide%20OR%20tirzepatide)%20AND%20TITLE_ABS:(discontinuation%20OR%20persistence)&format=json&pageSize=10&resultType=core` <br> Sorgu: `TITLE_ABS:(semaglutide OR tirzepatide) AND TITLE_ABS:(discontinuation OR persistence)` | 2026-11-04 | yıl filtresi YOK | **531** |
| K5a-A2 tedarik/erişim/maliyet | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(GLP-1%20OR%20semaglutide%20OR%20tirzepatide)%20AND%20TITLE_ABS:(shortage%20OR%20access%20OR%20coverage%20OR%20cost)&format=json&pageSize=10&resultType=core` <br> Sorgu: `TITLE_ABS:(GLP-1 OR semaglutide OR tirzepatide) AND TITLE_ABS:(shortage OR access OR coverage OR cost)` | 2026-11-04 | yıl filtresi YOK | **1530** |
| K5b-A3 geri-alım/gerçek-dünya | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(semaglutide%20OR%20tirzepatide)%20AND%20TITLE_ABS:(weight%20regain%20OR%20discontinuation%20OR%20real-world%20effectiveness)&format=json&pageSize=10&resultType=core` <br> Sorgu: `TITLE_ABS:(semaglutide OR tirzepatide) AND TITLE_ABS:(weight regain OR discontinuation OR real-world effectiveness)` | 2026-11-04 | yıl filtresi YOK | **503** |
| K5-A4 NHANES/popülasyon | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(GLP-1%20OR%20semaglutide)%20AND%20TITLE_ABS:(NHANES%20OR%20national%20survey%20OR%20population%20trend%20OR%20obesity%20prevalence)&format=json&pageSize=10&resultType=core` <br> Sorgu: `TITLE_ABS:(GLP-1 OR semaglutide) AND TITLE_ABS:(NHANES OR national survey OR population trend OR obesity prevalence)` | 2026-11-04 | yıl filtresi YOK | **1114** |
| K5a-A5 persistans-geniş (yıllı) | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(persistence%20AND%20semaglutide%20AND%20obesity)%20AND%20PUB_YEAR:[2023%20TO%202026]&format=json&pageSize=12&resultType=core` <br> Sorgu: `(persistence AND semaglutide AND obesity) AND PUB_YEAR:[2023 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2023 TO 2026]` | **1142** |
| K5a-A6 persistans+gerçek-dünya (yıllı) | Sorgu: `TITLE_ABS:(GLP-1 OR semaglutide OR tirzepatide) AND TITLE_ABS:(discontinuation OR persistence OR adherence OR "real-world") AND PUB_YEAR:[2021 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2021 TO 2026]` | **2318** |
| K5a-A7 tedarik (yıllı) | Sorgu: `TITLE_ABS:(GLP-1 OR semaglutide OR tirzepatide) AND TITLE_ABS:(shortage OR supply OR access OR cost OR coverage) AND PUB_YEAR:[2021 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2021 TO 2026]` | **1286** |
| K5b-A8 NHANES-trend (yıllı) | Sorgu: `TITLE_ABS:(GLP-1 OR semaglutide OR tirzepatide) AND TITLE_ABS:(NHANES OR prevalence OR "body mass index" OR obesity trend) AND PUB_YEAR:[2021 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2021 TO 2026]` | **284** |
| K5a-A9 soyut-arama (sıfır) | Sorgu: `ABSTRACT:(GLP-1 discontinuation one-year OR persistence twelve-month obesity) AND PUB_YEAR:[2023 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2023 TO 2026]` | **0** (sıfır-vuruş; duyarlılık notu) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** V3'teki iki tam-metin XML çapası aşağıda (Fig-düzeyi); diğer adaylardan Fig-sayısı ALINMADI (Fig-borcu, V6).

### V2. Aday eleme (K5-relevans sırasıyla; başlık/özet/web-düzeyi, Fig-borcu hükmündedir)

| # | PMID / PMC | Yıl / dergi / tip | K5 hükmü (başlık/özet/web-düzeyi) |
|---|---|---|---|
| C1 ★ | 42575714 / PMC13646385 | 2026 / Diabetes Obes Metab (Gibble vd.) / Birincil araştırma (ABD ticari-klaim+EHR, tirzepatid) — **tam-metin XML okundu** | **Persistans-tavanı çapası (Fig-düzeyi, V3):** 6-ayda adherent %55 / persistent %68 → başlatıcıların ~1/3-1/2'si 6-ayda DÜŞER; kilo-verisi yalnızca persistans-alt-kümede (seçim-yanlılığı) |
| C2 ★ | — / PMC13529306 (PMID 42673571) | 2026 / (geri-alım meta-analizi) — **tam-metin XML özet-bölümü okundu** | **Sıfırlama çapası (Fig-düzeyi, V3):** kesinti-sonrası geri-alım 1,04 kg/ay; %50-geri-alım ~7,5 ay; tabana-dönüş ~15 ay → nokta-prevalans BMI on-drug nadiri DEĞİL geri-alım halini ölçer |
| C3 ★ | 41760563 / PMC12948758 | 2026 / JMCP (Meyer vd.) / Birincil araştırma (MassHealth Medicaid, n=7.493; abstract-düzeyi) | 6-ay persistans %60,8 + adherans %60,1 → ~%40 6-ayda DÜŞER; ≥%5-kayıp %86,5 YALNIZCA yüksek-persistans-alt-kümede (abstract; Fig-borcu) |
| C4 ★ | web (Prime Therapeutics 2025) | 2025 / Prime Therapeutics raporu (19 ticari-plan, N=23.025) / web-düzeyi | **1-yıl persistans 2021'de %33,2 → 2024'te %62,6**; 2021-22 başlatıcılarında ~2/3 BIRAKIR; 2-yılda %85 bırakır (2024 analizi) → NHANES-penceresi başlatıcıları EN-DÜŞÜK-persistans kohortudur (web; Fig-borcu değil, web-hücresi) |
| C5 ★ | web (Rodriguez, JAMA Network Open 2025, doi:10.1001/jamanetworkopen.2024.57349) | 2025 / JAMA Network Open / kohort N=125.474 (EHR; web/özet-düzeyi) | Diyabetsizde 1-yıl bırakma %64,8; diyabetlide %46,5 → kilo-endikasyonluların bırakması ANLAMLI yüksek (web; Fig-borcu) |
| C6 ★ | web (FDA karar-memorandumları) | 2024-12-19 tirzepatid + 2025-02-21 semaglutid / FDA | Tirzepatid kıtlığı 15-Ara-2022→02-Eki-2024 (çözüm-hükmü 19-Ara-2024); semaglutid Wegovy Mar-2022 / Ozempic Ağu-2022→21-Şub-2025 → **NHANES-penceresinin TAMAMI kıtlık-altında** (web; Fig-borcu değil, regülasyon-hücresi) |
| C7 ★ | web (FDA onay-kronolojisi) | FDA / Drugs@FDA | Wegovy 04-Haz-2021; Mounjaro 13-May-2022 (diyabet); **Zepbound 08-Kas-2023 (kilo-endikasyonu NHANES-penceresi KAPANDIKTAN SONRA)** → tirzepatid-kilo-maruziyeti pencerede ≈ yalnızca off-label/kıtlık-dönemi (web; regülasyon-hücresi) |
| C8 ★ | web (CDC SR01-066 + DEMO_L) | CDC / NHANES | NHANES saha-dönemi **Ağu-2021→Ağu-2023**; n-görüşme 11.933 / n-muayene 8.860 → C7 ile kesişim zamanlama-uyumsuzluğunun çatısı (web; tasarım-hücresi) |
| C9 ★ | web (KFF Mayıs-2024) | 2024 / KFF Tracking Poll (n=1.479, MoSE ±3pp; ever-user alt-grup n=189, ±9pp) | Ever-use %12 / current-use %6 (öz-bildirim) → reçete-dosyası prevalansıyla (L1-B2 MEPS %0,79, 2021-22) YÖNTEM-FARKI ~15× mertebesi; öz-bildirim YUKARI-yanlı uptake-girdisidir (web; Fig-borcu) |
| C10 | 42897121 / — | 2026 / (sema-başlatma-davranışları, 1-yıl persistans) / başlık-düzeyi | Erken-bırakma/1-yıl-persistans sinyali → Fig-borcu (sayı YOK) |
| C11 | 42957437 / — | 2026 / (erken-trajektori + uzun-dönem persistans, popülasyon-kohortu) / başlık-düzeyi | Trajektori-koşullu persistans → Fig-borcu (sayı YOK) |
| C12 | 42433615 / PMC13353216 | 2026 / (LLM-kürasyon: reçete-kayıtları-ötesi başlatma/persistans/kompaunding) / başlık-düzeyi | Reçete-kayıtları başlatmayı/persistansı YANLIŞ-ölçer + kompaunding-kayıtdışı → her İKİ yönlü ölçüm-hatası; net etki Fig-borcu (sayı YOK) |
| C13 | 42854961 / — | 2026 / (Polonya tirzepatid kohortu, yüksek-cep-maliyeti) / başlık-düzeyi | Doz-eskalasyon/maliyet-kısıtı sinyali → doz-kısıtı kolu Fig-borcu (sayı YOK) |

- **Konu-dışı gürültü (kural gereği kayıt açılmadı, sayı YOK):** A2/A4 havuzlarının çoğunluğu K5-dışıdır — örn. maliyet-etkililik modellemeleri (İran-2026), Avustralya-sübvansiyon serileri, pediatrik-vaka serileri, uyku/depresyon-alt-grup çalışmaları, bariatrik-kıyaslamalar. Bu kayıtlar K5 Fig-borcu DIŞIDIR (konu-dışı eleme, Fig-borcu değil).
- **Duyarlılık tavanı:** TEK veritabanı (Europe PMC) + TEK tarih (2026-11-04); A9 soyut-araması 0 vuruş verdi (terim-kısıtı, yokluk kanıtı DEĞİL). Kıtlık/onay/saha-tarihleri Europe PMC-dışıdır (FDA/CDC birincil sayfaları, web-hücresi olarak ayrı işaretlendi).

### V3. Fig-seviyesi mini-ekstraksiyonlar (tam-metin XML okundu; sayı UYDURULMADI)

**V3a. C1 Gibble-2026 (PMID 42575714, PMC13646385; tam-metin XML: özet + Yöntem §2.1-2.3 dilimleri okundu)**

- **Kaynak-evren (Yöntem, aynen):** Healthcare Integrated Research Database (HIRD), Carelon Research idari-klaim veritabanı; ~80M ticari-sigortalı birey; tıbbi+eczane hakları entegre ticari-planlar (formüler-kademe, ön-onay, basamak-tedavisi, maliyet-paylaşımı). Çalışma-dönemi 08-Kas-2022→31-Ara-2024; tirzepatid-başlatma (Zepbound) tanımlama-dönemi 08-Kas-2023→30-Haz-2024; indeks-tarih ilk-tirzepatid-klaimi; bazal 12-ay pre-indeks; takip 6-ay post-indeks. Dahil: ≥18y + tanımlama-döneminde ≥1 tirzepatid-klaimi + ≥12-ay pre/≥6-ay post kesintisiz-kayıt. Hariç: pre-indekste T2D-tanısı veya HbA1c ≥%6,5 veya antidiyabetik-klaimi (metformin hariç) + kasıtsız-kilo-değişimi koşulları.
- **Persistans/adherans (Özet §, Fig-düzeyi):**
  - Toplam başlatıcı **N=22.512** (ortalama-yaş 46, %73 kadın).
  - Adherent (PDC ≥%80): **%55 (n=12.292)**.
  - Persistent (6-ay takipte): **%68 (n=15.208)**.
  - Bazalde ≥1 obezite-ilişkili-komplikasyon: **%91 (n=20.554)** (dislipidemi/hipertansiyon/anksiyete en-sık).
- **Kilo-sonlanımı (Özet §, Fig-düzeyi; seçim-kısıtlı):**
  - Pre/post-ölçümü MEVCUT persistans-alt-kümede ortalama-kilo-azalması **%10,5 (n=808)** + kardiyometabolik-risk-faktörlerinde sayısal-azalmalar; GLP-naiv alt-grupta **%12,0**.
  - **Seçim-notu (K5-kritik):** kilo-hücresi paydası 808/15.208 ≈ %5,3 persistans-kümenin; kilo-etkisi YALNIZCA ölçümü-olan-persistans-kümeden gelir (genelleme Fig-borcu).
- **Kaynak:** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13646385/fullTextXML` (141.920 bayt; özet + §2.1-2.3 dilimleri aynen okundu; Fig/Tab-hücre detayları + ek-Tablo S2/S1 bu kayda TAŞINMADI → Fig-borcu).
- **K5-kullanımı:** 6-ayda bile ~1/3 non-persistent + ~1/2 non-adherent (ticari-sigortalı, ön-onaylı evrende); 2021-22 başlatıcılarında bu oranlar DAHA-KÖTÜDÜR (C4); kilo-etkisi seçimli-alt-kümedendir.

**V3b. C2 Geri-alım meta-analizi (PMID 42673571, PMC13529306; tam-metin XML özet-bölümü okundu, 77.841 bayt)**

- **Tasarım (Özet-Yöntem, aynen):** kesinti-sonrası kilo-değişimini bildiren çalışmaların yayınlanmış zaman-noktası toplu-verisinden Bayes-hiyerarşik-longitudinal yeniden-analiz; model: kesintideki-kilo-kaybı + aylık-geri-alım-hızı + %50-geri-alım-süresi + tabana-dönüş-süresi; meta-regresyon: ilaç-tipi, başlangıç-kayıp-büyüklüğü, davranışsal-destek; >52-hafta tahminleri DOĞRUSAL-ekstrapolasyon varsayımı.
- **Sonuçlar (Özet-Sonuç §, Fig-düzeyi):**
  - Dahil: **6 çalışma, 10 müdahale-kolu, 1.776 katılımcı**; gözlenen-takip **4→52 hafta**.
  - Kesintide tahmini-kilo-kaybı: **15,35 kg (%95 CrI 11,18–19,60)**.
  - Geri-alım-hızı: **1,04 kg/ay (%95 CrI 0,80–1,29)**.
  - %50-geri-alım-projeksiyonu: **7,50 ay (%95 CrI 5,05–10,57)**; tabana-dönüş: **15,00 ay (%95 CrI 10,10–21,13)**.
  - Tirzepatid sayısal-daha-hızlı (düzeltilmemiş); düzeltmede net ilaç-farkı YOK; büyük-başlangıç-kaybı daha-hızlı-geri-alımla yönsel (CrI sıfırı-kapsar); davranışsal-destek daha-yavaş-geri-alımla yönsel (belirsiz).
- **Kaynak:** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13529306/fullTextXML` (özet-dilimi aynen okundu; Fig-eğrileri + Tab-k scarce detayları bu kayda TAŞINMADI → Fig-borcu).
- **K5-kullanımı:** bırakma-norm iken (C4-C5) geri-alım ~1 kg/ay → NHANES-nokta-BMI'si on-drug-nadiri DEĞİL, bırakma-sonrası-geri-alım karmasıdır; >52-hafta kısmı EKSTRAPOLASYON (yazar-uyarısı aynen korundu).

### V4. Metin/web-düzeyi kritik sayılar (abstract/web-düzeyi; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

**V4a. Persistans/adherans — uptake'i AŞAĞI çeken kol ★:**

| Aday | Sonlanım (kaynak aynen) | Yön | Yıl-yöntem | Kaynak |
|---|---|---|---|---|
| C3 Meyer-2026 (Medicaid) | 6-ay persistans **%60,8** + adherans (PDC≥%80) **%60,1** (N=7.493); ≥%5-kayıp **%86,5** YALNIZCA persistans-alt-kümede | ~%40 6-ayda düşer | 2024-temmuz/aralık başlatıcılar, klaim | Abstract (Results) |
| C4 Prime-2025 (ticari) | 1-yıl persistans **%33,2 (2021) → %34,1 (2022) → %40,4 (2023) → %62,6 (2024)**; sema **%33,2/%34,1/%40,0/%62,7**; tirze **%64,0 (2023)/%62,6 (2024)** (N=23.025; kadın %76,7, ort-yaş 46,3); adherent-aralığı %30,2→%55,5; ort-PDC 2022'de 52,4 (SS 32,9) | NHANES-penceresi = EN-DÜŞÜK-persistans | 2021→2024 klaim, 60-gün-boşluk-tanımı | Web (prime-therapeutics.com raporu) |
| C4-devam 2-yıl | 2-yılda GLP-1-bırakma **%85**; haftalık-sema alt-grupta 2-yılda persistans **~1/4** (2024-07 analizi) | bırakma-norm | klaim | Web (Prime/MRx duyurusu) |
| C5 Rodriguez-JAMA-2025 | 1-yıl bırakma **diyabetsiz %64,8 (%95 CI 64,4-65,2)** vs diyabetli **%46,5 (46,2-46,9)** (N=125.474; kadın %65,4); 1-yıl re-inisiyasyon diyabetsiz **%36,3** vs diyabetli %47,3; %1-kayıp→bırakma-hazardı ~%3,1-3,3 AZALIR; GI- advers → HR ~1,19-1,38 ARTAR | kilo-endikasyonu DAHA-ÇOK-bırakır | 2018-23 EHR, Kaplan-Meier+Cox | Web/özet (doi:10.1001/jamanetworkopen.2024.57349) |

**V4b. Tedarik + onay + saha-takvimi — baskıyı SIFIRLAYAN kol ★:**

| Aday | Sonlanım (kaynak aynen) | K5-hükmü | Kaynak |
|---|---|---|---|
| C6-kıtlık-tirze | Tirzepatid-enjeksiyon kıtlığı **15-Ara-2022'de listeye-girdi → 02-Eki-2024'te çözüldü-hükmü (19-Ara-2024 deklaratuvar-emir)** | NHANES-penceresi kıtlık-içi | Web (FDA CDER kıtlık-memorandumu) |
| C6-kıtlık-sema | Semaglutid-enjeksiyon kıtlığı **Wegovy Mar-2022 / Ozempic Ağu-2022 → 21-Şub-2025'te çözüldü-hükmü** | NHANES-penceresi kıtlık-içi | Web (FDA deklaratuvar-emir 21-Şub-2025) |
| C7-onay | **Wegovy 04-Haz-2021** (kilo); **Mounjaro 13-May-2022** (diyabet); **Zepbound 08-Kas-2023** (kilo) | kilo-tirzepatid onayı pencere-SONRASI | Web (FDA basın + Drugs@FDA kronolojisi) |
| C8-saha | NHANES saha-dönemi **Ağu-2021→Ağu-2023**; görüşme **11.933** / muayene **8.860** | C7-ile-kesişim = uyumsuzluk-çatısı | Web (CDC SR01-066 + DEMO_L) |
| C9-yöntem-farkı | KFF öz-bildirim **ever-use %12 / current-use %6** (May-2024, n=1.479, MoSE ±3pp; ever-user n=189, ±9pp) vs reçete-dosyası prevalansı (L1-B2 MEPS %0,79, 2021-22) | öz-bildirim YUKARI-yanlı; uptake-girdisi reçete-çapalı olmalı | Web (KFF raporu + metodoloji) |

- **Dağılım ölçüsü:** V4'te Fig/Tab-dağılım YOK (abstract/web-düzeyi; kural gereği boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** bu dosyada açılmadı (Fig-borcu)
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** C4: 2021→2024 yıllık-persistans; C6: 2022→2025 kıtlık-penceresi; C7-C8: 2021-06→2023-11 onay/saha-kesişimi; C2: 4→52-hafta gözlenen + >52-hafta ekstrapolasyon
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; sayı yok)
- **Dropout / kayıp veri:** — (Fig-borcu; C1'de kilo-hücresi 808/15.208 seçim-notu V3a'da)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** C3/C4/C5'in trend-Fig sayıları YOK (Fig-borcu, V6); C10-C13'ün TÜM Fig/Tab detayları YOK (Fig-borcu, V6).

### V5. KARŞILAŞTIRMA işareti (baskı-hesabını AŞAĞI/SIFIRA çeken aritmetik) ★

- ★ **Birinci girdi (uptake) AŞAĞI-sınırı:** reçete-çapalı prevalans (L1-B2 MEPS %0,79, 2021-22; Fig-borcu) öz-bildirim-ever-use'tan (KFF %12 ever / %6 current, 2024; web) MERTEBECE-küçüktür; fark YÖNTEM-FARKIDIR (dönemsel-reçete-prevalansı vs ≤3-yıllık-öz-bildirim + diyabet-ağırlıklı-örneklem), çelişki değildir. Baskı-hesabı öz-bildirimle kurulursa YUKARI-yanlıdır → reçete-çapası ZORUNLU (K5-hükmü).
- ★ **Persistans-çarpanı (NHANES-penceresi):** 2021-22 başlatıcılarında 1-yıl persistans ~1/3 (C4: %33,2/%34,1) + diyabetsiz-bırakma %64,8 (C5) + 6-ay non-persistans ~%32-40 (C1-C3) → pencerede "başlatmış-olma" ≠ "ölçüm-anında-maruz". Nokta-BMI üzerinde taşınan etkili-maruz ≈ uptake × persistans × doz-idamesi < uptake (üç-çarpan da <1).
- ★ **Geri-alım-sıfırlayıcı:** bırakma-norm iken geri-alım 1,04 kg/ay (C2, Fig-düzeyi); %50-geri-alım 7,5 ay + tabana-dönüş 15 ay → MEC-ölçümü on-drug-nadiri DEĞİL, bırakma-sonrası-geri-alım karmasıdır. >52-hafta kısmı EKSTRAPOLASYON (yazar-uyarısı).
- ★ **Zamanlama-sıfırlayıcı (mekanik):** Zepbound-kilo-onayı (08-Kas-2023) NHANES-saha-kapanışından (Ağu-2023) SONRADIR (C7-C8) → tirzepatid-kilo-maruziyeti pencerede ≈ off-label-Mounjaro (May-2022+) + deneme/kompaunding ile sınırlı; Wegovy (Haz-2021) pencerenin TAMAMINDA kıtlık-altındadır (Mar-2022→Şub-2025; C6). Yani en-güçlü-iki-kilo-ajanının ETKİN-pencere-içi-maruziyeti ≈ sıfır-civarıdır.
- ★ **Seçim-sıfırlayıcı:** kilo-etkisi YALNIZCA ölçümü-olan-persistans-alt-kümeden gelir (C1: 808/15.208; C3: %86,5 yüksek-persistans-alt-kümede) → RCT-%15-21 etkisi popülasyona TAŞINAMAZ; popülasyon-ortalama-BMI etkisi mertebe-küçüktür (kesin-sayı bu kayda YAZILMADI — baskı-hesabı Stage-3'e borç).
- **Erişim-sürtünmesi (tavan-düzeltmesi):** L1-B1'de deneyenlerin ~yarısı erişemedi + L1-B8'de uygunların ~%84'ünde klaim YOK (L1-dosyasından yöntem-notu; bu kayda sayı TAŞINMADI) + C13 doz-eskalasyon/maliyet-sinyali (Fig-borcu) → uptake-tavanı fiyat/kapsama/kıtlık-kısıtlıdır.

### V6. Fig-borcu (tam-metinsizler — sayı YOK hükmünde, hüküm TASLAK)

- C3 (PMID 41760563 / PMC12948758): %60,8/%60,1 + %86,5-alt-küme Tablo/Fig-hücreleri (n-paydaları, PDC-dağılımı, PA-resertifikasyon-paydası) → Stage-3'e borç (bu dosyaya sayı YAZILMADI; özet-sayıları V4a'da web/abstract-düzeyi işaretlidir).
- C4 (Prime-2025 raporu + 2024-07 2-yıl analizi): 23.025'lik Tablo-2/Fig-1 hücreleri (yıllık-persistans CI'ları, PDC-ort/SS, Kaplan-Meier medyan-gün 143-gün bandı) → web-hücresi borcu (rapor-PDF Fig-doğrulaması Stage-3'e).
- C5 (Rodriguez-JAMA-2025): %64,8/%46,5 Kaplan-Meier + Cox-HR Tablo-hücreleri (gelir/GI-etkileşimleri) → birincil-kayıt Fig-borcu.
- C6-C9 (FDA/CDC/KFF web-hücreleri): karar-memorandum-PDF sayfa-satırları + SR01-066 Tablo-hücreleri + KFF metodoloji-tablosu (n/MoSE) → Stage-3'te sayfa-satır-çapası borcu (URL'ler V4b'de aynen korundu).
- C10 (PMID 42897121): erken-bırakma + 1-yıl-persistans Fig/Tab → borç.
- C11 (PMID 42957437): erken-trajektori + uzun-dönem-persistans Fig → borç.
- C12 (PMID 42433615 / PMC13353216): reçete-ötesi başlatma/persistans/kompaunding Fig → borç (iki-yönlü-hata işareti).
- C13 (PMID 42854961): doz-eskalasyon/cep-maliyeti Tablo → borç.
- V3-kalıntı: C1 ek-Tablo S1/S2 + Fig-eğrileri (formüler-kademe/ön-onay kırılımları, EHR-ağırlık-eğrileri); C2 Fig-eğrileri + meta-regresyon-Tablosu (ilaç-katsayıları, destek-etkisi) → borç.
- L1-dosyası RCT-birincilleri (STEP-1/SURMOUNT-1): bu K5-dizilerinde YAKALANAMAZ (dilim-kısıtı, yokluk kanıtı değil) → lehte-tarafa AİTTİR, bu kayda YAZILMADI.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V3a) Fig-düzeyinde kanıt (C1): ABD ticari-sigortalı tirzepatid-başlatıcılarında 6-ayda adherent %55 (12.292/22.512) + persistent %68 (15.208/22.512) → başlatıcıların ~1/3-1/2'si 6-ayda DÜŞER; kilo-hücresi yalnızca 808 persistans-ölçümlüde (%10,5; GLP-naiv %12,0) → popülasyon-genellemesi seçim-yanlıdır.
  - (V3b) Fig-düzeyinde kanıt (C2): kesinti-sonrası geri-alım 1,04 kg/ay (CrI 0,80-1,29); %50-geri-alım 7,5 ay + tabana-dönüş 15 ay (6 çalışma/10 kol/1.776 katılımcı; gözlenen 4-52 hafta, sonrası ekstrapolasyon) → bırakma-norm iken nokta-BMI geri-alım-karmasıdır.
  - (V4a) Web/abstract-düzeyinde kanıt: 2021-22 başlatıcılarında 1-yıl persistans ~1/3 (C4 %33,2/%34,1) + diyabetsiz-bırakma %64,8 (C5) + Medicaid-6-ay ~%60 (C3) → NHANES-penceresi başlatıcıları EN-DÜŞÜK-persistans kohortudur.
  - (V4b) Web-düzeyinde kanıt: NHANES-sahası (Ağu-2021→Ağu-2023) kıtlık-penceresinin (Wegovy Mar-2022→Şub-2025; tirzepatid Ara-2022→Eki-2024) TAMAMEN İÇİNDE + Zepbound-kilo-onayı (08-Kas-2023) saha-kapanışından SONRA → tirzepatid-kilo-maruziyeti pencere-içi ≈ sıfır-civarı.
  - (V4b) Web-düzeyinde kanıt: öz-bildirim-ever-use (KFF %12/%6) reçete-prevalansından (MEPS-benzeri %1-altı) MERTEBECE-büyük → uptake-girdisi öz-bildirimle kurulamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - C1'deki %68-persistans "2021-23 NHANES-penceresi persistansıdır" DEMEK DEĞİLDİR (C1 indeksi Kas-2023→Haz-2024 Zepbound-dönemidir; 2021-22 persistansı C4'te ~%33'tür — dönem-karıştırması YASAK).
  - C3'teki %86,5-≥%5-kayıp "popülasyon-etkisidir" DEMEK DEĞİLDİR (yüksek-persistans-alt-kümedir; payda-karıştırması YASAK).
  - C2'deki 15-ay-tabana-dönüş "gözlenen-veridir" DEMEK DEĞİLDİR (>52-hafta EKSTRAPOLASYONDUR; yazar-uyarısı aynen geçerli).
  - Kıtlık-varlığı "hiç-kimse-alamadı" DEMEK DEĞİLDİR (kıtlık = talep>arz dönemidir; erişen-azınlık vardır ama popülasyon-ortalaması mertebe-küçüktür).
  - KFF-%12-ever-use "2021-23 NHANES-ever-use'udur" DEMEK DEĞİLDİR (2024 anketi, farklı-evren/yöntem; geriye-uygulama YASAK).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. C1/C3-C5 GÖZLEMSEL klaim/EHR kohortlarıdır (müdahale yok); C2 toplu-veri yeniden-analizidir (bireysel-nedensellik yok); C6-C9 regülasyon/gözetim kayıtlarıdır.
- **Ters nedensellik (K7):** uygulanabilir değil (C5'te kilo-kaybı↔bırakma ilişkisi çift-yönlüdür: %1-kayıp bırakma-hazardını ~%3 AZALTIR → az-kaybeden-bırakır seçimidir, ilaç-etkisizliği kanıtı DEĞİL; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** ABD ticari/Medicaid/EHR evrenlerinde ÖLÇÜLMÜŞ klaim + öz-bildirim (ABD-dışı geçerlik YOK); nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik/kesitsel/klaim-verisi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - C1 (Gibble-2026, Conclusions): 6-ayda adherent+persistent profili "olumlu"; persistans-kullanıcılarında klinik-anlamlı-kilo-azalması + kardiyometabolik-iyileşme.
  - C2 (geri-alım-meta, Conclusions): kesinti-sonrası geri-alım hızlı + klinik-anlamlı; >52-hafta tahminleri dikkatle-yorumlanmalı; erken-izlem/bakım-planı önerilir.
  - C4 (Prime-2025): 1-yıl-persistans 2021→2024 ~2× (tedarik-çözülmesi + doz-eskalasyon/yan-etki-yönetimi olası-açıklamalar); 2021-22 düşük-persistansı güncel-durumu YANSITMAZ.
  - C3/C5 yazar-idiaası detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract/web'den iddia taşınmadı).
- **Veriyle uyumlu mu:** C1-C2 için kısmen-uyumlu (Fig-sayıları iddia yönüyle aynı yönde; bağımsız doğrulama YOK) · **Fark nerede:** C3/C4/C5/C10-C13 için Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama ADVERSARİAL-tasarımlıdır (lehte-tarama DEĞİL); havuzlar K5-relevans-sırasıyla kesildi, konu-dışı çoğunluk elendi (V2). TEK veritabanı (Europe PMC) + TEK tarih (2026-11-04); A9-sıfırı terim-kısıtıdır.
  - C1 ticari-sigortalı + ön-onaylı evrendir (genel-popülasyona genellenemez; 2021-22'ye geriye-uygulanamaz — indeksi Kas-2023+).
  - C3 Medicaid-tek-eyer (MassHealth) + PA-resertifikasyon-alt-kümesi (seçim-yanlı); C5 EHR-düzenli-bakım koşullu (bakıma-erişen-alt-küme).
  - C2 toplu-veri + doğrusal-ekstrapolasyon (>52-hafta); ilaç-farkı/destek-etkisi CrI'ları sıfırı-kapsar.
  - C4/C6-C9 web-hücreleridir (rapor/memorandum/basın); Fig/Tab-denetimi Stage-3'e borç.
  - Kıtlık-kararları üretici-verisine-dayalıdır (talep>arz-hükmü); saha-dağılım-sürtünmesi (toptancı/eczane) ulusal-hükümle KARIŞTIRILMAMALI (FDA-memorandumu uyarısı aynen).
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — C1-C2 dışı adaylarda bu dosyada açılmadı; Fig-borcu)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** C1: Carelon Research (ticari-veri) + yazar-bağlantıları Fig-borcuyla bakılacak; C4: Prime Therapeutics/MagellanRx (ödeme-kuruluşu); C6-C9: FDA/CDC/KFF birincil-kaynakları (çıkar-beyanı bu dosyada çıkarılmadı, Fig-borcuyla bakılacak); C2: hakemli-meta (fonlama bu dosyada çıkarılmadı)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var **kısmen** (C1-C5 AYNI yönü verir: bırakma YÜKSEK + pencere-başı EN-YÜKSEK; C6-C8 AYNI yönü verir: pencere kıtlık-içi + Zepbound pencere-sonrası; ama mutlak-persistans-% yönteme-göre %33↔%68 aralığındadır — tek-sayı tekrarı YOK) ; etki büyüklüğü tekrarda — (popülasyon-ortalama-BMI baskı-sayısı bu dosyada ÜRETİLMEDİ, Stage-3 borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; K5 tarama dosyası lehte-iddia yazmaz; yalnızca KÖTÜLEŞTİRME yönü V5'te)
- **Bu çalışmanın zayıflattığı iddia(lar):** S01.3 baskı-üst-sınırı hipotezinin YUKARI-versiyonları (yüksek-uptake × RCT-etkisi × tam-persistans varsayan baskı-hesapları): (i) öz-bildirim-uptake girdileri (V4b-yöntem-farkı); (ii) 2021-22'ye güncel-persistans taşıyan hesaplar (V4a-dönem-karıştırması); (iii) on-drug-nadiri nokta-BMI'ye eşitleyen hesaplar (V3b-geri-alım); (iv) Zepbound-maruziyetini pencere-içine yazan hesaplar (V4b-zamanlama) — satır-no bu dosyada VERİLMEDİ (Stage-3 çelişki-kaydına borç)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 persistans-doğrulama): C3 Meyer-2026 Tablo/Fig (%60,8/%60,1 paydaları + PDC-dağılımı); C5 Rodriguez-JAMA-2025 Tablo/Fig (KM-eğrileri + Cox-HR'ları); C4 Prime-PDF Tablo-2/Fig-1 (yıllık-CI'lar + medyan-gün).
  - Öncelik-2 (Stage-3 geri-alım-doğrulama): C2 meta Fig-eğrileri + meta-regresyon-Tablosu (ilaç-katsayıları).
  - Öncelik-3 (Stage-3 yöntem-farkı): KFF-May-2024 metodoloji-tablosu (n=1.479/MoSE) + MEPS-B2-Tablosu (L1-dosyasından) + C12 LLM-kürasyon Fig'i (reçete-ötesi-hata iki-yönü).
  - Öncelik-4 (doz-kısıtı): C13 Polonya-kohort Tablosu (doz-eskalasyon/cep-maliyeti) + C10/C11 1-yıl-Fig'leri.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) NHANES-2021-23-ölçüm-anında GLP-1-maruziyet prevalansı (reçete + doz-idamesi + persistans-ayarlı, kıtlık-dönemi) + bırakma-sonrası-geri-alım-düzeltilmiş popülasyon-BMI-baskısı + öz-bildirim-vs-reçete köprü-katsayısı — baskı-hesabı ARALIK + yöntem-çiftiyle kurulur; tek-nokta baskı-sayısı bu K5-dilimiyle ÜRETİLMEDİ ve Stage-3 Fig-doğrulamasına (C1+C2 çapaları + C3-C5 Tabloları) devredildi.

(End of file — T312-K5, 2026-11-04, adversarIAL; lehte-bulgu YOK)
