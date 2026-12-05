# VA-175 Ad-36 SEROPREVALANS-TRENDİ — TEK ARAMA-DİZESİ KAYDI

## KÜNYE
- **Kayıt:** `va175-ad36-seroprevalans.md`
- **Tarih / tur:** 2026-11-04 / VA-175 seroprevalans (tek arama-dizesi görevi)
- **Kapsam:** Ad-36 seroprevalans-trendi + eklemli-seri varlığı taraması; defter/ledger/Z-skoru/senteze dokunulmadı
- **Atanmış sorgu (verbatim):** `TITLE_ABS:(adenovirus-36 OR "Ad-36" OR "adenovirus 36") AND TITLE_ABS:(trend OR "time series" OR seroprevalence OR NHANES OR serum) AND TITLE_ABS:(obesity OR "body weight" OR BMI OR prevalence)`
- **Kaynak:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), `resultType=core`, 2026-11-04 + web tamamlayıcı (özet-düzeyi)
- **Dönen / isabit:** **55** (tam dize, `hitCount=55`); ilk 25 başlık/özet tarandı
- **Tam metne erişildi mi:** hayır — REST özet + başlık düzeyi; Fig/Tab açılmadı → ilgili sayılar **TASLAK + K12f** bayraklı
- **Supplement okundu mu:** hayır
- **Kaydeden:** VA-175 seroprevalans taraması

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/kayıt; bu dosya etki tahmini üretmez; sayılar alıntıdır)
- **E kodu:** E4-karşılığı YOK — atanmış dizede ≥2-noktalı Ad-36 serum-seroprevalans serisi taşıyan Fig/Tab adayı YOK; tek-noktalı kesitsel seroprevalanslar VAR ancak trend-değil
- **İlgili katman(lar):** L2 (maruziyet-trendi / serum seroprevalans)
- **İlgili hipotez kartı/kartları:** H-kartı omurgası yeniden okunmadı (kilitli); zincir çakışırsa mevcut iddia-no'ya bağlanır, bu turda ikinci iddia yazılmadı
- **Rakip model bağlantısı:** yok (seroprevalans-trend kaydı; model testi değil)
- **K1:** Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi

## TASARIM
- **Model sistemi:** Literatür taraması; Ad-36 seroprevalans zaman-serisi (trend / time-series / NHANES / serum) + aynı-popülasyonda Ad-36×obezite eklemli-analiz arandı.
- **n:** Tarama n = 55 başlık/özet (ilk 25 tarandı); Fig/Tab düzeyine inen Ad-36 serum-trend adayı = 0; solunum-sürveyans AYRI trend = 1 (A1, aşağıda).
- **Süre / dönem:** Sorguda tarih filtresi yok; AYRI adayın dönemi 2019 → 2023-36. hafta (genel adenovirüs aktivitesi, Ad-36-tiplemesiz).
- **Maruziyet / müdahale:** yok (gözlemsel tarama).
- **Kontrol grubu:** yok.
- **Randomizasyon / körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** Ad-36 Fig-trend (seroprevalans-% + baz + dönem + n) + EKLEMLİ-analiz (aynı-popülasyonda seroprevalans-trendi × obezite sonlanımını birlikte modelleyen, Fig/Tab-düzeyinde iki-serili analiz) var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması; adaylarda PMID `EXT_ID` doğrulama + retraction (`PUB_TYPE:"Retraction"`) taraması; Fig/Tab dörtlü (seroprevalans-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç) kontrolü.
- **Kayıt no / protokol uyumu:** VA-175; **OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı.**
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan seroprevalansların veya genel-adenovirüs aktivite-serisinin yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu (§VERİ son satır).

## VERİ
| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **55 isabet** | Europe PMC REST, 2026-11-04, `resultType=core` |
| İlk-pencere taraması | 25 başlık/özet | aynı gün |
| Fig/Tab düzeyine inen Ad-36 serum-trend adayı | **0 (bulunamadı)** | sorgu-iz aşağıda |
| Solunum-sürveyans trendi (Ad-36-tiplemesiz → AYRI) | **1** | aşağıda (A1) |
| Aynı-popülasyonda Ad-36×obezite joint-trend adayı | **0 (bulunamadı)** | ayrı-satır, eklemli≠ayrı kuralı |

**Sorgu-iz (2026-11-04):** `TITLE_ABS:(adenovirus-36 OR "Ad-36" OR "adenovirus 36") AND TITLE_ABS:(trend OR "time series" OR seroprevalence OR NHANES OR serum) AND TITLE_ABS:(obesity OR "body weight" OR BMI OR prevalence)` → `hitCount=55`; ilk-25 listesi (PMID | yıl): 40136420|2025, 40701399|2025, 39823713|2025, 36377995|2022, 37336969|2023, 38932214|2024, 33581595|2021, 37885386|2023, 36016261|2022, 30659258|2020, 32303633|2020, 32065825|2019, 37078357|2023, 30496137|2018, 32910885|2021, 29907627|2018, 28455139|2017, 39038912|2024, 25720551|2015, 24324491|2013, 42038241|2026, 32593301|2020, (1 kayıtsız-preprint yinelenmesi)|2020, 20010727|2011, 19593728|2010. İlk-25'in 24'ü tek-noktalı kesitsel/vaka-kontrol/hayvan-modeli; zaman-serisi taşıyan tek başlık A1'dir (aşağıda).

**A1 — Genel-adenovirüs aktivite trendi (Ad-36-tiplemesiz → AYRI, trend-dörtlüsünün matriks+etken ayağı tutmaz):**
- **Künye:** Kang HM ve ark., J Korean Med Sci. 2024. **PMID 39038912**, PMCID uyumlu (`inEPMC=Y`, `inPMC=Y`).
- **Doğrulama:** Europe PMC REST `EXT_ID:39038912 AND SRC:MED` → kayıt döndü (`inEPMC=Y`, `inPMC=Y`); `EXT_ID:39038912 AND PUB_TYPE:"Retraction"` → `hitCount=0`; `PUB_TYPE:"Retraction" AND TITLE_ABS:(adenovirus-36)` → `hitCount=0` (geri-çekme yok).
- **Tasarım/n/dönem:** Kore Solunum Entegre Sürveyansı 2019 → 2023-36. hafta; solunum-örneği saptanma-oranı serisi; baskın serotipler HAdV-1/HAdV-2 (pandemi-içi) ve HAdV-3 (pandemi-sonrası); Ad-36 antikor-serolojisi yok, obezite sonlanımı yok. **[TASLAK + K12f: başlık/özet düzeyi; Fig/Tab açılmadı]**
- **K8 (mutlak + baz + dönem + n) [TASLAK + K12f]:** Ortalama saptanma-oranı 2019'da **%8,2** (baz) → 2020–2022'de **%6,1** → 2023'te (36. haftaya-kadar) **%14,3** (34. haftada pik **%42,2**); 0–12 yaşta pandemi-içi ortalama %9,5'ten 2023'te 0–6 yaşta %61,6 / 7–12 yaşta %57,1 pik. n (örnek-sayısı) özet-düzeyinde verilmedi → baz + dönem var, n YOK.
- **Erişim:** REST özet erişildi (`abstractText`); tam-met Fig açılmadı.
- **Neden AYRI:** Etken genel-adenovirüs (Ad-36 değil) + matriks solunum-sürveyansı (serum-seroprevalans değil) + obezite-kaynağı yok + örtüşme-penceresi yok → dörtlünün 4 ayağından hiçbiri Ad-36×obezite eklemli-trendi kurmaz.

**EKLEMLİ-satır (ayrı tutulur):**
- Aynı-popülasyonda Ad-36-seroprevalans-trendi × obezite sonlanımını birlikte modelleyen, Fig/Tab-düzeyinde iki-serili analiz (seroprevalans-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç dörtlülü): **bu 25'lik pencerede 0 — bulunamadı.**
- Not (AYRI-karıştırma uyarısı): Tek-noktalı Ad-36 seroprevalans + obezite kesitsel-assosiasyonları (örn. PMID 40136420 Meksika erişkin 2025; PMID 30496137 Hispanik-genç 2018; PMID 38932214 Meksika-genç 2024 %57,17 seropozitif, obezde %59 / normalde %55) zaman-serisi taşımadığı için eklemli-trend sayılmaz → AYRI'da kalır. Boyuna-çift-serolojili kohort-tipi (çocukluk→erişkin çift-ölçüm) bu dizenin ilk-25'inde Fig/Tab-trend olarak dönmedi; dönse bile atanmış-dize dışı kalır (K1).

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- **Ne gösteriyor:** Atanmış dize 55 dönüyor; Fig/Tab dörtlüsünü taşıyan **Ad-36 serum-trendi YOK** (bu pencerede bulunamadı); tek-noktalı seroprevalanslar VAR ancak trend-değil. AYRI-trend (A1) genel-adenovirüs solunum-aktivitesidir, Ad-36-serolojisi değildir.
- **Ne göstermiyor:** Aynı-popülasyonda Ad-36×obezite **eklemli-trend YOK** (bulunamadı); seroprevalans-varlığı veya genel-adenovirüs dalgası obezite-etkisi demek değildir.
- **Nedensellik etiketi (K6):** Trend için `hüküm yok` (trend-adayı yokluğunda K6 işletilemez); AYRI-solunum-trendi için `tanımlayıcı-seri`.
- **Ters nedensellik (K7):** Trend kaydı yokluğunda uygulanamaz; tek-noktalı kesitsel seroprevalanslar birey-içi boyuna-değişimi vermez.
- **K7 hesabı:** yok (türetilecek yazar-eğimi bulunamadı).
- **İnsana çeviri mesafesi:** Ad-36 serolojisinde ELISA/SNA-duyarlılık farkı (ELISA ~2× duyarlı) ve etnisite/yaş heterojenliği karşılaştırmayı kısıtlar — ancak bu, trend-yokluğunu değiştirmez.

## YAZAR İDDİASI
- **A1 (Kang 2024):** 2019 %8,2 → pandemi-içi %6,1 düşüş, 2023 yazında %14,3'e sıçrama (0–12 yaşta pik); NPI'ların solunum-virüs paternini bozduğu, sürekli-sürveyans gerektiği (Ad-36/obezite iddiası taşımaz).
- **Veriyle uyumlu mu:** A1 yönü (pandemi-içi düşüş + 2023-yazı piki, HAdV-1/2/3 baskınlığı) özet düzeyinde uyumlu; Ad-36'ya genellenemez (tip kanıtı yok) → eklemli-trend iddiası kurulamaz.
- **Tek-nokta yazarları (AYRI, iddia-değil-not):** 40136420 (Meksika erişkin, Ad-36 + inflamasyon/oksidatif-den dengesizliği, BMI'dan-bağımsız) ve 38932214 (Meksika-genç, obezde seropozitiflikte glukoz-düşürücü etki, β=−10,44) kesitsel-assosiasyondur, trend-değildir.

## ZAYIFLIKLAR
- **Metodolojik:** `TITLE_ABS` sorgusu tam-metinde geçen serileri kaçırır; ilk-25 dışı 30 kayıt açılmadı (kapsam-dışı, TASLAK değil); Fig/Tab yalnızca başlık/özet düzeyinde kontrol edildi; A1 Fig görseli doğrulanamadı (**TASLAK + K12f**).
- **İstatistik:** `hitCount=55` sorgu-anlık izdir, gün-içi değişebilir; sayfa-2 `page=` parametresi aynı-25'i döndürdü (cursorMark-paginasyon denenmedi, ilk-pencere kuralı korundu); A1'de örnek-n özet-düzeyinde yok (K8 n-ayağı eksik).
- **Tasarım:** Tekrarlı-kesitsel/sürveyans → birey-içi trend ve nedensellik kurulamaz; genel-adenovirüs aktivitesi Ad-36-seroprevalansına vekil olamaz (serotip-uyumsuzluğu).
- **Finansman / çıkar çatışması (K11):** taranmadı (tek arama kaydı).
- **Tekrarlanabilirlik (K10):** Sorgu-dizesi + tarih + `hitCount` + PMID `EXT_ID` + retraction-`hitCount=0` verildi; Europe PMC REST ile tekrarlanabilir.
- **Omurga kilidi:** H-kartı omurgası yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (bulunamadı-kaydı; trend alıntısı yok; VA-175 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (atanmış-dizede Fig/Tab-trend adayı dönmedi; K12f kalkınca A1 Fig görsel-doğrulaması eklemli-hükmü değiştirmez — Ad-36-dışı).
- **Açtığı veri açığı:** VA-175 falsifikatörüne not: Ad-36 serum-seroprevalans-trendi YOK (makas: sorgu-iz 55 isabet / ilk-25 tarandı → bulunamadı; AYRI-solunum-trendi 2019 %8,2 → 2020–22 %6,1 → 2023 %14,3, Ad-36-tiplemesiz); aynı-popülasyonda Ad-36×obezite **eklemli-trend YOK**. H-omurgasına dokunulmadı.
