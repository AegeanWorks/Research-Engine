# S01.09 K5b ARAMA KAYDI — Sonlandırılmış / yayımlanmamış fruktoz envanteri (TUR-283, Dalga-B)

`#s019` `#fruktoz` `#K5b` `#absence-holding` `#NCT03500484`

> S01.09 Dalga-B K5b envanteri, tek-görev arama kaydı (2026-11-04). Kural: figürler + supplementler kanıt, abstract asla kanıt değil.
> Abstract-düzeyi kalan her veri "TASLAK" işaretlidir ve iddia üretmez. Registry kayıtları: outcomes posted vs none ayrımı registry'den okunur, abstracttan değil.
> Kayıt tarihi / kaydeden: 2026-11-04 / K5b arama ajanı · Plan: `01_SORULAR/tur-283-fruktoz-matriks-s01-9-PLAN.md` (K5b satırı; Dalga-B ayrı geçiş, adversarial brifingli)
> Şablon ilkeleri: `99_SABLONLAR/calisma-kaydi.md` (VERİ sayıları ayrı, YAZAR İDDİASI ayrı, K1).

---

## ARAMA KÜNYESİ

- **Tam sorgu dizesi (tek, değiştirilmeden — görev dizesi):**
  `TITLE_ABS:(fructose OR HFCS) AND TITLE_ABS:(terminated OR discontinued OR unpublished OR "no results")`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2013-01-01 TO 2026-12-31]` (2013–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=...&format=json&pageSize=25&resultType=core`
- **hitCount:** **10085** (`resultType=core`; filtreli sorgunun gerçek sayısı; ilk 25 istendi, 25 döndü — tamamı tarandı)
- **Dondurulan:** 25/25 başlık tarandı; aşağıda S01.09-relevansa göre 25 adayın tamamı elenme-notuyla listelendi (GLP-1×fruktoz sonlandırma adayı: 0)
- **Tekrar-üretim URL'si (GET):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(fructose%20OR%20HFCS)%20AND%20TITLE_ABS:(terminated%20OR%20discontinued%20OR%20unpublished%20OR%20%22no%20results%22)%20AND%20FIRST_PDATE:%5B2013-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core`
- **Uyarı (sorgu-genişliği):** İkinci küme (`terminated OR discontinued OR unpublished OR "no results"`) TITLE_ABS'ta çok gevşek eşleşir; `hitCount=10085` beklenen ~20–50 aralığının ~200–500 katıdır. İlk sayfa başlık-ızgarası tamamen ızgara-dışıdır (aşağıda kanıt). Tam-10085 taraması bu kayıtta YAPILMADI → yokluk-hükmü **absence-holding** olarak kaydedildi, null ile karışmaz.

---

## REGISTRY VERDICT — NCT03500484 (çekirdek çıktı; TEK GLP-1×fruktoz sonlandırma kaydı)

- **Başlık:** Effect of Liraglutide on Neural Responses to High Fructose Corn Syrup in Individuals With Obesity
- **Registry:** ClinicalTrials.gov `NCT03500484` (Yale, org ID 2000022407) · API v2 `2026-11-04` çekildi
- **Statü:** **TERMINATED**
- **Neden (whyStopped, verbatim):** "The study was initially paused due to COVID restrictions and then when able to resume, there was no longer funding."
- **Tarihler (registry, API):** start 2018-06-06 (actual) · primaryCompletion 2020-06-25 (actual) · completion 2020-06-25 (actual) · firstSubmit 2018-04-09 · firstPost 2018-04-18 · **resultsFirstSubmit 2023-03-09 · resultsFirstSubmitQc 2024-07-12 · resultsFirstPost 2024-07-16 · lastUpdatePost 2024-07-16 · statusVerified 2024-07**
- **Tasarım (registry):** obez kol EXPERIMENTAL liraglutid 12 hafta (0.6 mg 1 hf → 1.2 mg 1 hf → 1.8 mg 1 hf → 2.4 mg 1 hf → 3.0 mg 12. hf'ye kadar, günlük SC) + zayıf kol NO_INTERVENTION referans (plasebo kolu YOK; tek-kör paralel olarak kayıtlı L4 notu registry arm-tiposunda doğrulanmaz — körleme registry'de belirtilmemiş)
- **Sonuç girişi (registry — outcomes posted vs none):** **POSTED** (`hasResults=true`; `resultsFirstPostDate=2024-07-16`). Görev-önermesindeki "no results posted" ifadesi **GÜNCEL DEĞİL — DÜZELTME:** tabular sonuçlar 2024-07-16'da post edilmiştir; yayımlanmamış olan **hakemli tam-metin makaledir**, registry-tablosu değil. Ayrım bağlayıcıdır.
- **Akış sayıları (registry participantFlow, POSTED):** başlayan obez 8 + zayıf 5 = **13** · tamamlayan obez **4** + zayıf **5** = 9 · tamamlayamayan obez **4** (adverse event 2 + physician decision 1 + COVID-taraması/izlem-kaybı 1), zayıf 0
- **Birincil sonlanımlar (registry outcomeMeasures, POSTED — ikili sayım, CBF artışı var/yok):**
  - P1 (1. hafta, obez vs zayıf; kaudat+putamen+insula CBF artışı): obez denom 8 → artış **8** / artış-yok 0; zayıf denom 5 → artış 0 / artış-yok **5**
  - P2 (1. hafta vs 12. hafta, yalnızca obez; talamusta artış; denom 4): 1. haftada artış **0**; 12. haftada artış **4** (registry kesiti burada biter; tam sınıf tablosu API'de devam eder)
- **Advers olaylar (registry, POSTED, 12–16 hf penceresi):** ölüm obez 0/8, zayıf 0/5; ciddi 0/8, 0/5; diğer (non-serious) obez **3/8**, zayıf 0/5 → GI yan etki+sarkoidoz tanısı 1/8; enjeksiyon-bölgesi döküntüsü 2/8 (NON_SYSTEMATIC_ASSESSMENT)
- **Doküman:** Prot_SAP PDF (`Prot_SAP_000.pdf`, 991418 bayt, tarih 2021-01-06, yükleme 2024-01-03) registry'de mevcut
- **Yayın durumu:** hakemli tam-metin **YOK** (PubMed'de NCT03500484'e bağlı tam-metin bulunamadı 2026-11-04; L4 kaydı `2026-s01-09-L4-glp1-fruktoz-istah.md` K1 ile mutabık). Tek çıktı: ADA 2020 kongre özeti **145-OR** (DOI 10.2337/db20-145-OR, PMID yok) → **TASLAK**, iddia üretmez. Bkz. YAZAR İDDİASI bölümü.
- **Registry verdict (tek cümle):** **NCT03500484 TERMINATED (whyStopped: COVID-duraklaması + fon-bitti; statusVerified 2024-07); tabular sonuçlar ClinicalTrials.gov'da POSTED (resultsFirstPost 2024-07-16, n=13 başlayan, 9 tamamlayan); hakemli tam-metin yayımlanmamış (tek çıktı 145-OR özeti, TASLAK).**

---

## ADAY LİSTESİ (25/25; ilk sayfa — S01.09-relevans sırası YOK, döndüğü sırayla; GLP-1×fruktoz sonlandırma adayı 0)

| # | Yıl · Kaynak:ID | Başlık (kısaltılmış) | Neden elendi / not |
|---|---|---|---|
| 1 | 2026 · MED:42860729 | Low-protein + HFCS diet, mouse muscle/bone pilot | Sonlandırma/yayımlanmama kaydı DEĞİL; kemirici diyet-pilota; GLP-1 YOK |
| 2 | 2026 · PPR:PPR1274639 | Intermittent HFCS, hippocampal degeneration (preprint) | Preprint; sonlandırılmış-klinik DEĞİL; GLP-1 YOK |
| 3 | 2026 · MED:41739777 | HFCS in popular snacks: perceptions/labeling | Tüketici-anketi; termination-dışı; GLP-1 YOK |
| 4 | 2026 · MED:41760319 | HFCS under energy restriction, female mice | Kemirici; sonlandırma-dışı; GLP-1 YOK |
| 5 | 2026 · MED:41657461 | Adolescent fructose → adult cardiac dysfunction | Kemirici-histon; sonlandırma-dışı; GLP-1 YOK |
| 6 | 2025 · MED:41202090 | HFCS liver/heart damage + hazelnut (in vivo) | Kemirici; sonlandırma-dışı; GLP-1 YOK |
| 7 | 2025 · MED:41383338 | HFCS liver injury/glucose SR | Sistematik-derleme; sonlandırılmış-çalışma envanteri DEĞİL; GLP-1 YOK |
| 8 | 2025 · MED:41315901 | Chronic HFCS, aging rat brain | Kemirici; sonlandırma-dışı; GLP-1 YOK |
| 9 | 2026 · MED:42817581 | K17 hair-follicle S100A1 psoriasis | Izgara-dışı (fruktoz-ilgisiz; sorgu-gürültüsü); GLP-1 YOK |
| 10 | 2025 · MED:40435451 | HFCS hypothalamic function/gene expression | Mekanistik; sonlandırma-dışı; GLP-1 YOK |
| 11 | 2026 · MED:42796954 | Healthy Food Corners spatial nudges | Tüketici-mekân; ızgara-dışı; GLP-1 YOK |
| 12 | 2025 · MED:40135583 | HFCS vs sucrose asthma risk (Black youth) | Epi-kohort; sonlandırma-dışı; GLP-1 YOK |
| 13 | 2025 · MED:39985299 | Fructose macrophage/microglia ghrelin-receptor | Hücre/molekül; sonlandırma-dışı; GLP-1 YOK |
| 14 | 2025 · MED:39821796 | Boric acid vs fructose embryonic damage | Kemirici-toks; sonlandırma-dışı; GLP-1 YOK |
| 15 | 2026 · MED:41613570 | HFCS for negative energy balance in sheep | Veteriner; sonlandırma-dışı; GLP-1 YOK |
| 16 | 2026 · PPR:PPR1274076 | Household food security, conflict setting | Gıda-güvenliği; ızgara-dışı; GLP-1 YOK |
| 17 | 2026 · MED:42431852 | Ultrafast semiconductor lasers frequency combs | Tamamen ızgara-dışı (fizik; sorgu-gürültüsü); GLP-1 YOK |
| 18 | 2025 · MED:40573122 | Goat whey vs HFCS hepatic steatosis (murine) | Kemirici; sonlandırma-dışı; GLP-1 YOK |
| 19 | 2024 · MED:39324875 | HFCS in broiler diets | Kanatlı-besleme; sonlandırma-dışı; GLP-1 YOK |
| 20 | 2025 · PPR:PPR1001804 | Goat whey vs HFCS (preprint-çifti) | #18'in preprinti; sonlandırma-dışı; GLP-1 YOK |
| 21 | 2026 · MED:42870848 | Food safety complaint triage model | Gıda-güvenliği-modeli; ızgara-dışı; GLP-1 YOK |
| 22 | 2026 · MED:42226406 | TFA deposition HFO-1234yf China | Atmosfer-kimyası; ızgara-dışı; GLP-1 YOK |
| 23 | 2026 · MED:42080537 | 1H NMR sugar adulteration | Analitik-kimya; sonlandırma-dışı; GLP-1 YOK |
| 24 | 2026 · PPR:PPR1256820 | Financial distress ANN models | Finans; tamamen ızgara-dışı; GLP-1 YOK |
| 25 | 2026 · MED:41593816 | Micronutrient practices Ethiopia | Beslenme-epidemiyolojisi; sonlandırma-dışı; GLP-1 YOK |

> Not: İkinci-küme terimi (`terminated/discontinued/unpublished/"no results"`) bu 25 başlığın hiçbirinde geçmez; eşleşme (varsa) özet-içi genel ifadelerdendir (örn. bırakma/ara-verme cümleleri). Hiçbir kayıtta GLP-1 ajanı (liraglutid/semaglutid/tirzepatid/GLP-1) + fruktoz/HFCS sonlandırma kombinasyonu YOK. Tam-10085 taraması yapılmadı; bu 25'lik pencere **absence-holding** üretir, null üretmez.

---

## FİGÜR-SEVİYESİ NOTU (bağlayıcı kural uygulaması)

- **Kanıt sayılan:** NCT03500484 registry POSTED tabloları (participantFlow + outcomeMeasures ikili sayımları + adverseEvents) — registry kayıtları "outcomes posted vs none" ayrımıdır; figür-eşdeğeri tabular kanıttır, abstract değildir.
- **Kanıt sayılmayan:** 145-OR kongre özeti sayıları (-1080 kcal/gün, putamen-suskunluğu, ACC/vmPFC artışı) — özet-düzeyi TASLAK; Fig/Tab doğrulaması yok; iddia üretmez (L4 K1 ile mutabık).
- **Europe PMC 25'liği:** başlık-seviyesi eleme; hiçbirinin Fig/Suppl'ı açılmadı (relevans yok; açmak K-T7 tekrar-tuzağı olur). Figür borcu YOK — çünkü aday YOK.
- **Tam-metin erişimi:** bu K5b kaydı için tam-metin Fig doğrulaması gereken makale çıkmadı; NCT03500484'te yayımlanmış tam-metin yok (erişilecek Fig yok).

---

## VERİ ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Europe PMC K5b sorgu hitCount (2013–2026, core) | — | 10085 | — | — | — | Europe PMC REST JSON `hitCount` 2026-11-04 |
| İlk-sayfa taranan / ilgili GLP-1×fruktoz sonlandırma adayı | 25 tarandı | 0 ilgili | — | — | — | Yukarıdaki 25'lik tablo (başlık-seviyesi) |
| NCT03500484 registry statüsü | — | TERMINATED | — | — | statusVerified 2024-07 | ClinicalTrials.gov API v2 statusModule |
| NCT03500484 resultsFirstPost / lastUpdatePost | — | 2024-07-16 / 2024-07-16 | — | — | resultsFirstSubmit 2023-03-09, QC 2024-07-12 | ClinicalTrials.gov API v2 statusModule |
| NCT03500484 başlayan (obez+zayıf) | zayıf 5 | obez 8 (toplam 13) | — | — | — | Registry participantFlow POSTED |
| NCT03500484 tamamlayan | zayıf 5/5 | obez 4/8 | obez drop 4/8 (%50) | — | neden: AE 2 + hekim 1 + COVID 1 | Registry participantFlow POSTED |
| NCT03500484 P1: kaudat+putamen+insula CBF artışı (1. hf) | zayıf: artış 0/5, yok 5/5 | obez: artış 8/8, yok 0/8 | — | — | ikili sayım; p YOK | Registry outcomeMeasures POSTED |
| NCT03500484 P2: talamus artışı 1. hf → 12. hf (yalnız obez, denom 4) | 1. hf artış 0/4 | 12. hf artış 4/4 | — | — | ikili sayım; p YOK | Registry outcomeMeasures POSTED |
| NCT03500484 non-serious AE | zayıf 0/5 | obez 3/8 (GI+sarkoidoz 1, enjeksiyon-döküntü 2) | — | — | ölüm/ciddi 0 | Registry adverseEvents POSTED |
| NCT03500484 hakemli tam-metin yayın | — | 0 (tek çıktı 145-OR özeti, TASLAK) | — | — | PMID yok | PubMed/Europe PMC 2026-11-04 |

- **Dağılım ölçüsü:** registry ikili sayımları (artış var/yok); ort±SD YOK; SEM→SD çevrimi uygulanamaz.
- **Doz–yanıt (K4):** tek doz-kolu (titrasyonlu 3.0 mg hedef); monotonluk değerlendirilemez.
- **Zaman seyri:** P1 tek-nokta (1. hf); P2 1. hf→12. hf (yalnız tamamlayan obez n=4).
- **Dropout / kayıp veri:** obez %50 (4/8); ITT/per-protocol registry'de belirtilmemiş; n=4'lük P2 пера-naif okunur.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (registry-tablosu dışında Fig yok; 145-OR Fig'i TASLAK).

---

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** (i) K5b sorgusu `hitCount=10085` ile pratikte taranamaz-genişliktedir; ilk-25 pencere GLP-1×fruktoz sonlandırma adayı içermez. (ii) GLP-1×fruktoz sorusundaki TEK sonlandırma kaydı NCT03500484'tür; TERMINATED + registry-tablosu POSTED (2024-07-16) + hakemli tam-metin YOK üçlüsü aynı anda doğrudur. (iii) Registry POSTED sayımları mekanizma-kanıtı değildir (ikili CBF var/yok, n=13→9, plasebosuz, glukoz-kontrollü kol yok).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) "10085 kayıt tarandı, başka sonlandırma yok" GÖSTERMEDİ — yalnızca ilk-25 tarandı; kalan 10060 taranmadı (absence-holding, null değil). (ii) "Registry POSTED → mekanizma kapandı" GÖSTERMEDİ — POSTED olan ikili CBF sayımlarıdır; wanting+intake-birlikteliği, glukoz-özgüllüğü, bulantı-penceresi ayrıştırması YOK. (iii) "145-OR -1080 kcal / putamen-suskunluğu kanıttır" GÖSTERMEDİ — özet-düzeyi TASLAK. (iv) Bu envanter GLP-1-altı fruktoz-challenge boşluğunu KAPATMAZ; Ö3 tavanını (yokluk-hükmü) korur.
- **Nedensellik etiketi (K6):** KORELE (registry P1/P2 için bile) · **Gerekçe:** plasebo kolu yok; glukoz-kontrollü içecek kolu yok; bulantı-penceresi ve kilo-kaybı aracılığı dışlanmadı; n=4'lük P2 güçsüz.
- **Ters nedensellik (K7):** uygulanabilir — daha az yiyen/kilo veren daha az cue-yanıtı verir; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** insan verisi; ancak fruktoz-özgüllüğü için çeviri mesafesi sonsuz (glukoz-kontrollü test yok).

---

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*

- **145-OR özetinde ne iddia ediliyor:** GLP-1a'nın gıda/şeker alımı azaltması, impuls-kontrol devrelerini güçlendirip düzensiz ödül yanıtını baskılayan nöral mekanizmayla ilişkili olabilir (obezde HFCS'ye putamen yanıtı sönüp ACC/vmPFC yanıtı belirirken; günlük alım -1080 kcal, şeker >%50 azalma — tümü özet-düzeyi).
- **Veriyle uyumu:** değerlendirilemez (TASLAK) · **Fark nerede:** iddia mekanizma-nedensellik dili taşır; veri registry-ikili-sayımları + öz-bildirim alım özetidir; plasebo/glukoz-kontrol/bulantı-ayrıştırması hiçbirinde yok.

---

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** NCT03500484 TERMINATED + n=13→9 + plasebosuz + zayıf-kol müdahalesiz referans (yaş/BMI-karışımlı); K5b sorgusu aşırı-geniş (10085) → ilk-25 pencere seçim-yanlışı taşır (relevance-rank gürültüsü).
- **İstatistik sorunları:** registry ikili sayımlarında CI/p YOK; çoklu-karşılaştırma YOK; n=4'lük P2'de güç analizi YOK; Europe PMC `hitCount` tek-sayıdır, dağılım vermez.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NCT03500484 akademik (Yale); 145-OR ADA-özeti; K5b 25'liğinde sponsorluk taraması yapılmadı (relevans yok).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar YOK; fruktoz-kolu hiç tekrarlanmadı (tek girişim TERMINATED); registry-tablosu tek-kaynak.

---

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; bu dosya envanterdir, iddia-defterine iddia YAZILMADI)
- **Bu çalışmanın zayıflattığı iddia(lar):** — ("GLP-1 fruktoz-iştahını özgül baskılar" iddiası test-edilmemiş statüsünde kalır; Ö3 yokluk-hükmü tavanı korunur)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** — (K5b 25'liğinden okuma-listesine makale çıkmadı; tek borç: NCT03500484 Prot_SAP PDF'i `Prot_SAP_000.pdf` — Stage-3'te protokol-uyumu K9 için açılabilir)
- **Açtığı veri açığı:** glukoz-kontrollü (izoglisemik / glukoza-eşleşmiş içecek kollu) GLP-1 fruktoz-cue RKÇ'si yok (VA-05 kapalı; VA-borç yeni numara Stage-3'te diskteki max'tan alınır — planda rezerve edilmedi); K5b tam-10085 taraması yapılmadı (yöntem-borcu: daraltılmış `GLP-1 × terminated × fructose` kesişimi ayrı geçişte, bu dosyanın tek-sorgu kuralını bozmadan Stage-3'te).

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(fructose OR HFCS)
         AND TITLE_ABS:(terminated OR discontinued OR unpublished OR "no results")
         AND FIRST_PDATE:[2013-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core
# hitCount=10085 (2026-11-04, resultType=core)
# TOP-25 başlık taraması: 0 GLP-1×fruktoz sonlandırma adayı (tam liste yukarıda)

GET https://clinicaltrials.gov/api/v2/studies/NCT03500484 (Accept: application/json)
# overallStatus=TERMINATED; whyStopped=COVID-duraklaması + fon-bitti
# resultsFirstPostDate=2024-07-16; hasResults=true (POSTED tabular)
# participantFlow: başlayan 13 (obez 8 + zayıf 5), tamamlayan 9 (obez 4 + zayıf 5)
# hakemli tam-metin: YOK (tek çıktı ADA 2020 145-OR, DOI 10.2337/db20-145-OR, TASLAK)
```
