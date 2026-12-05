# ÇALIŞMA KAYDI ŞABLONU

> Karşı-kanıt kaydı (va162-k5b) — TASLAK: tam metne erişilemedi (abonelik-dışı), yalnızca abstract + Europe PMC core; Fig/Tab doğrulanmadan iddia ÜRETMEZ. Yine de abstract-taki ayrıştırma (ilaç NULL 0.97 vs tedavi-edilmemiş-enfeksiyon 1.09 + diskordant-sibling doğrulaması) endikasyon-karıştırmanın yönünü ve büyüklüğünü gösterdiği için taslak-kanıt olarak saklanır.
> Europe PMC sorgusu (2026-11-04): TITLE_ABS:(antibiotic*) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(indication OR confounding OR sibling OR "negative control") — bu kayıt sorgu-kümesinden seçildi ve PMID/DOI Europe PMC core-kayıt ile doğrulandı.

---

## KÜNYE
- **Başlık:** Maternal infection and antibiotic use in pregnancy and the risk of childhood obesity in offspring: a birth cohort study
- **Yazarlar / yıl / dergi:** Li DK, Chen H, Ferber J, Odouli R / 2020 / Int J Obes (Lond) 44:771–780
- **DOI / PMID:** 10.1038/s41366-019-0501-2 / PMID 31804609 (Europe PMC core-kayıt ile doğrulandı 2026-11-04; inEPMC N, hasPDF N)
- **Tam metne erişildi mi:** hayır (Nature abonelik-preview + Europe PMC abstract; tam-metİN Fig/Tab görülmedi → kayıt TASLAK, iddia üretmez)
- **Supplement okundu mu:** hayır (Europe PMC hasSuppl N)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va162-k5b (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** D4 (öneri; KPNC 145393 çiftlik doğum-kohortu + propensity-skor + diskordant-sibling doğrulamalı — tam-metin görülmeden kod önerisi)
- **E kodu:** E1 (öneri) · **Gerekçe:** kullanılan doz = gebelikte maternal antibiyotik (zamanlama + geniş-spektrum + doz-sayısı alt-analizli, abstract) ; insanda ölçülen aralık = aynı kohort içi gözlenen aralık ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: CDC-BMI obezite, çocuk-başına ~5 tekrar-ölçüm) + L8 (maternal antibiyotik/enfeksiyon maruziyeti)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; maternal-antibiyotik → çocuk-obezite nedensel kartına ALEHTE taslak-veri)
- **Rakip model bağlantısı:** M-MB (maternal-antibiyotik-mikrobiyota nedensel modeline ALEHTE taslak; enfeksiyon-yükü lehine)

## TASARIM
- **Model sistemi:** insan popülasyonu; Kaiser Permanente Northern California (KPNC) üyeleri; 145393 anne-çocuk çifti; EMR-tabanlı maternal enfeksiyon + antibiyotik + longitudinal çocuk antropometrisi
- **n:** toplam 145393 çift ; çocuk-başına ortalama 5 BMI ölçümü (tekrarlı-ölçüm mixed-effects lojistik) ; diskordant-sibling alt-kohortu (n abstract'ta sayı-tablosuz, yalnızca "confirmed" cümlesi) ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** doğum-kohortu + çocukluk-boyu izlem (yaş-aralığı abstract'ta sayı-tablosuz; tam-metinde Fig/Tab gerekli)
- **Maruziyet / müdahale:** gebelikte maternal enfeksiyon (tedavili/tedavisiz ayrımlı; GBS-pozitif/negatif ayrımlı) + maternal antibiyotik kullanımı (zamanlama + geniş-spektrum + doz-yanıt alt-analizli)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kontrol = enfeksiyonsuz-anneler (enfeksiyon-analizinde) + enfeksiyon-kontrollü propensity-skor (antibiyotik-analizinde); konfounder-kontrol = propensity-skor metodolojisi (abstract)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (gözlemsel EMR)
- **Birincil sonlanım (önceden belirlenmiş):** çocukluk-obezitesi (CDC BMI-kriterli, tekrarlı-ölçüm) — tam-metin protokol-uyumu görülmedi (K9 değerlendirilemedi)
- **Ölçüm yöntemi:** KPNC EMR antropometrisi (ölçüm-cihazı/protokol detayı tam-metinde; abstract'ta yok)
- **Kayıt (registry) no ve protokol uyumu:** bilinmiyor (taslak; K9 — tam-metin + protokol gerekli)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (insan; tam-metin görülmedi)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş — uygulanamaz
- [ ] Işık döngüsü / beslenme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — bilinmiyor (taslak)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan kohortu; tam-metin görülmedi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Maternal antibiyotik → çocuk-obezite (enfeksiyon-kontrollü, propensity-skor, ayarlı) | enfeksiyon-kontrollü referans | OR 0.97 | — | — | %95 GA 0.92–1.01 (null) | Abstract (tam-metin Fig/Tab YOK — taslak) |
| Zamanlama-alt-analizi (antibiyotik) | — | ilişki YOK (sayı-tablosuz) | — | — | null | Abstract |
| Geniş-spektrum-alt-analizi (antibiyotik) | — | ilişki YOK (sayı-tablosuz) | — | — | null | Abstract |
| Doz-yanıt (antibiyotik kurs-sayısı) | — | ilişki YOK (sayı-tablosuz) | — | — | null | Abstract |
| Tedavi-edilmemiş maternal enfeksiyon → çocuk-obezite (enfeksiyonsuz-annelere karşı) | enfeksiyonsuz referans | OR 1.09 | — | +%9 | %95 GA 1.03–1.16 | Abstract |
| GBS-pozitif enfeksiyon → çocuk-obezite | — | OR 1.16 (sayı-tablosuz GA) | — | +%16 | abstract | Abstract |
| GBS-negatif enfeksiyon → çocuk-obezite | — | OR 1.08 (sayı-tablosuz GA) | — | +%8 | abstract | Abstract |
| Diskordant-sibling doğrulaması | — | tutarlı-bulgular (sayı-tablosuz, yalnızca "consistent findings" cümlesi) | — | — | — | Abstract |

- **Dağılım ölçüsü:** %95 GA (OR); tekrarlı-ölçüm mixed-effects lojistik (abstract)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bilinmiyor (taslak — prevalans/ort-BMI abstract'ta yok; tam-metin Tab 1 gerekli)
- **Doz–yanıt (K4):** abstract "no dose-response relationship" yazar (basamak-sayıları tam-metinde)
- **Zaman seyri:** abstract "no association with timing of use" yazar (trimester-sayıları tam-metinde)
- **Etki büyüklüğü (standardize):** antibiyotik 0.97 null-bantta; enfeksiyon 1.09 küçük-pozitif (taslak-ölçekte %9 relatif)
- **Dropout / kayıp veri:** bilinmiyor (taslak; EMR-kayıp/atfı tam-metinde)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** TÜMÜ — bu kayıt yalnızca abstract-sayılarına dayanır; tam-metin Tab 1–3 + Fig (propensity-dağılımı, enfeksiyon-tipleri, sibling-tablosu) görülmeden VERİ-tablosu tamamlanamaz

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (taslak-sınırlı):** Abstract-taslak düzeyinde bile ayrıştırma TEMİZ: enfeksiyon-kontrolünden SONRA ilaç-etkisi NULL (0.97, GA 1'i kapsıyor; zaman/geniş-spektrum/doz da null) → ilaç-sinyali enfeksiyonla karışmış. Buna karşılık TEDAVİ-EDİLMEMİŞ enfeksiyon (ilaçsız) tek-başına POZİTİF (1.09, GA 1'in üstünde; GBS+ 1.16 > GBS− 1.08) → risk enfeksiyon-yükünde, ilaçta değil. Diskordant-sibling "consistent" cümlesi genetik/intrauterin/ev-paylaşımını dışlama yönünde (sayı-tablosuz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Tam-metin görülmeden "ilaç etkisizdir KANITLANDI" okunamaz (taslak; GA üst-sınırı 1.01 sınırda-null, güç/denklik-testi yok). Enfeksiyon 1.09 da küçük-etki + rezidüel-karıştırma (maternal-BMI, SES, bakım-arama) dışlanmadı. GBS 1.16/1.08 GA'sız → karşılaştırma yapılamaz.
- **Nedensellik etiketi (K6):** KORELE (taslak) · **Gerekçe:** tam-metin + Fig/Tab + sibling-sayıları görülmedi; abstract-ayrıştırma endikasyon-karıştırma lehine ama kanıt-değeri taslak-tavanında
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (taslak; enfeksiyon-şiddeti/bakım-arama ayrışmadı)
- **İnsana çeviri mesafesi:** doğrudan insan (KPNC sigortalı-popülasyonu); çeviri-mesafesi düşük ama evren-temsili + ölçüm-protokolü tam-metinde doğrulanmalı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "It is maternal infection, NOT antibiotic use, during pregnancy that is associated with increased risk of childhood obesity. While use of antibiotics should always be judicious, in the context of preventing childhood obesity, the focus should be on reducing maternal infections during pregnancy."
- **Veriyle uyumlu mu:** kısmen (taslak-değerlendirme) · **Fark nerede:** abstract-sayılarıyla yön-uyumlu (0.97 null vs 1.09 pozitif), ama tam-metin Fig/Tab + sibling-sayıları + propensity-dengesi görülmeden "NOT antibiotic" kesin-dili taslakta doğrulanamaz

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar (taslak):** TAM-METİN YOK (en-büyük-sınırlılık); enfeksiyon-tanımı/antibiyotik-endikasyon-eşleşmesi, propensity-değişken-listesi, EMR-ölçüm-protokolü, kayıp-veri-ele-alışı bilinmiyor; GBS-tarama-pratiği (evrensel-tarama dönemi) karıştırıcısı tam-metinde bakılmalı
- **İstatistik sorunları (taslak):** tekrarlı-ölçüm korelasyon-yapısı + propensity-spesifikasyonu + sibling-n/GAsı + çoklu-alt-grup (zaman/spektrum/doz) düzeltmesi bilinmiyor; 0.97 GA 0.92–1.01 sınırda-null → denklik/non-inferiority çerçevesi yok
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Kaiser Permanente Center for Effectiveness & Safety Research (abstract-ack); COI yok beyanı (tam-metin COI-formu görülmedi)
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu kayıt değildir; yön-uyumu: Jess 2019 prenatal-genel-null (0.99–1.11 bandı) + Leong 2020 sibling-sabit-etki-null (0.95/1.02/0.91) ile aynı-null-kutupta; Ohler 2022 medyasyon (enfeksiyon aIRR 1.050, antibiyotik-aracılığı anlamsız) ile enfeksiyon-lehine-uyumlu (tam-metin karşılaştırması gerekli)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (sentez ekibi satır eşleştirecek — taslak, deftere işlenmedi)
- **Bu çalışmanın zayıflattığı iddia(lar) (taslak-düzeyde):** maternal-antibiyotik → çocuk-obezite nedensel-artış iddiası: (i) enfeksiyon-kontrollü antibiyotik OR 0.97 (0.92–1.01) null + zaman/geniş-spektrum/doz null (Abstract), (ii) tedavi-edilmemiş-enfeksiyon 1.09 (1.03–1.16), GBS+ 1.16 (Abstract) → risk ilaçta değil enfeksiyonda; tam-metin Fig/Tab + sibling-sayılarıyla GÜÇLENDİRİLMELİ
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Li et al. 2016 Lancet Diabetes Endocrinol (infancy-enfeksiyon/antibiyotik longitudinal kohort — aynı-ekibin önceki-analizi, Discussion-atıflı); Cocoros et al. 2013 Ann Epidemiol (hastane-enfeksiyonu → Danimarkalı-asker-obezite); Ohler & Braddock 2022 IJO medyasyon (61k Medicaid, enfeksiyon aIRR 1.050 vs antibiyotik 1.013 — bu taslağın tam-metin-tamamlayıcısı)
- **Açtığı veri açığı:** tam-metin + Fig/Tab + sibling-sayıları + propensity-denge-tablosu + enfeksiyon-tip/şiddet-kırılımı temini gerekli; temin-edilmeden iddia-defterine İŞLENMEMELİ
