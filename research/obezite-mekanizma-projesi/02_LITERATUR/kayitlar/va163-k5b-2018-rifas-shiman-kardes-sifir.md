# ÇALIŞMA KAYDI — va163-k5b Rifas-Shiman kardeş-içi-sıfır

> Karşı-kanıt zinciri kaydı (va163-k5b): Between-family POZİTİF (+0,13 SD) → within-family TAMAMEN NULL (+0,04, GA sıfırı kapsar) → gözlenen sezaryen-BMI-z ilişkisi paylaşılan-ailesel karıştırıcıdır; sibling-attenuasyonun en-temiz ayrışımı.
> Europe PMC sorgusu (damga 2026-11-04): TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(indication OR confounding OR "maternal obesity") — bu kayıt sorgu-kümesinden seçildi; PMID/DOI Europe PMC core-kayıt ile doğrulandı (PMID 29889944 / PMCID PMC6142919).
> Sibling-pair önceliği: bu kayıt within/between-ayrışımlı diskordant-kardeş tasarımının PRİMER kaydıdır (16.140 kardeş / 8.070 anne; Tablo 1–2).

---

## KÜNYE
- **Başlık:** Association of Cesarean Delivery With Body Mass Index z Score at Age 5 Years
- **Yazarlar / yıl / dergi:** Rifas-Shiman SL, Gillman MW, Hawkins SS, Oken E, Taveras EM, Kleinman KP / 2018 / JAMA Pediatrics 172(8):777–779
- **DOI / PMID:** 10.1001/jamapediatrics.2018.0674 / PMID 29889944 (PMCID PMC6142919; Europe PMC core-kayıt ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin; Tablo 1–2 doğrulandı — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** hayır (Europe PMC hasSuppl N — ek-dosya yok; tam-metin Tablo 1–2 + model-denklemi okundu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va163-k5b (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** D4 önerisi (Linked CENTURY EHR-doğum-sertifikası linkage + within/between-ayrışımlı lineer-karma model; 5-yaş tekrarlı — ana oturum hükmeder; GUIDELINE §3.1)
- **E kodu:** E1 önerisi · **Gerekçe:** kullanılan doz = sezaryen (ikili, doğum-sertifikası) ; insanda ölçülen aralık = kohort-içi %19,9 sezaryen ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: 5-yaş BMI-z)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; sezaryen → çocukluk-BMI-z nedensel kartına ALEHTE veri)
- **Rakip model bağlantısı:** M-OBS (gözlemsel; between-vs-within ayrışımı konfounder-testidir; maternal-BMI-ölçülmemiş-karıştırıcı between'de kalır)

## TASARIM
- **Model sistemi:** insan popülasyonu; Linked CENTURY (Atrius Harvard Vanguard Doğu-Massachusetts well-child EHR + Massachusetts doğum-sertifikası, 1987–2003 doğumlu singleton kardeşler); %49,2 kız; %23,6 non-white-anne
- **n:** toplam 16.140 kardeş (8.070 anne) ; sezaryen 3.204 [%19,9] ; aile-ortalama: ikisi-vajinal 11.910 [%73,8], diskordant 2.052 [%12,7], ikisi-sezaryen 2.178 [%13,5] ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** doğum 1987–2003 → 5-yaş (≥5–<6) taraması; tek-tarama sonlanımı
- **Maruziyet / müdahale:** sezaryen (doğum-sertifikası, ikili: sezaryen vs vajinal)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** vajinal-doğum = AÇIK referans (within + between modellerde ref)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (klinik-ölçüm + sertifika-kaydı, kör-değil)
- **Birincil sonlanım (önceden belirlenmiş):** yaş-cinsiyet BMI-z (CDC-referansı, sürekli) — 5-yaş well-child hemşire-ölçümü
- **Ölçüm yöntemi:** well-child boy-kilo → BMI → CDC-z (ölçüm-hatası düşük)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel linkage; K9 ön-kayıt yok; tek-lineer-karma model Yij=α+βwXij+βdX̄i+vi+eij (PROC GLIMMIX SAS 9.4); maternal-yaş/parite/ırk + çocuk-yaş/cinsiyet/doğum-yılı ayarlı (K9 uyumsuzluğu yok — protokol yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan EHR-linkage — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: 5-yaş BMI-z | — | ort 0,48 (SD 1,00) | — | — | — | Tablo 1 |
| Aile-sezaryen-dağılımı BMI-z | ikisi-vajinal 0,45 (SD 0,99; n=11.910) | diskordant 0,51 (SD 1,04; n=2.052); ikisi-sezaryen 0,63 (SD 0,99; n=2.178) | +0,06 / +0,18 | — | — | Tablo 1 |
| **Within-family βw ayarlı (birincil-karşı-kanıt)** | **vajinal-kardeş ref** | **+0,04** | **+0,04 SD** | — | **%95 GA −0,04–0,11 (null)** | **Tablo 2** |
| Additional-between βd ayarlı | aile-ort ref | +0,13 | +0,13 SD | — | %95 GA 0,04–0,22 | Tablo 2 |
| Within-family βw ham | vajinal-kardeş ref | +0,02 | +0,02 SD | — | %95 GA −0,05–0,09 (null) | Tablo 2 |
| Additional-between βd ham | aile-ort ref | +0,15 | +0,15 SD | — | %95 GA 0,06–0,24 | Tablo 2 |
| Ayrıştırmasız toplam-etki ayarlı | vajinal ref 0 | +0,13 | +0,13 SD | — | %95 GA 0,08–0,17 | metin (Tablo 2 notu) |
| Maruziyet prevalansı | vajinal %80,1 | sezaryen %19,9 (3.204/16.140) | — | — | — | Tablo 1 |

- **Dağılım ölçüsü:** %95 GA (lineer-karma, aile-kümelenmeli); tanımlayıcıda SD (Tablo 1)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) BMI-z ort 0,48; between-etki +0,13 SD küçük-mutlak; within-etki +0,04 SD null-bantta
- **Doz–yanıt (K4):** uygulanamaz (ikili maruziyet, 1 seviye)
- **Zaman seyri:** tek-tarama (5-yaş); zaman-boyutu yok
- **Etki büyüklüğü (standardize):** within +0,04 SD vs between +0,13 SD → within/between-oranı ~0,31 (sönüm %69)
- **Dropout / kayıp veri:** 5-yaş-ölçümü-olmayanlar analitik-dışı (Linked-CENTURY akışı); kovaryet-eksik bildirimi yok; ITT yok (gözlemsel)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (2 Tablo); model-denklemi metinde (βw vs βd ayrışımı); duyarlılık-tablosu yok

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı-örneklemde toplam-etki +0,13 iken aile-içine inince +0,04'e buharlaşıyor (GA −0,04–0,11); ek-between +0,13 ANLAMLI kalıyor. Klasik konfounder-örüntüsü: sinyal aileler-ARASINDA taşınıyor, kardeşler-ARASINDA taşınmıyor. Ham→ayarlı within değişmiyor (0,02→0,04) → ölçülen-kovaryetler değil, ölçülmemiş-ailesel faktörler (maternal-BMI dahil, yazarın kendisi) sinyali açıklıyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Sezaryen etkisizdir-kanıtlandı" göstermiyor — within-GA −0,04–0,11 küçük-etkiyi dışlamaz (güç-sınırlı: diskordant yalnızca %12,7). "Korur" göstermiyor (βw-pozitif null-bantta). Maternal-BMI YOKLUĞU en-kritik-eksik → between-pozitifin ne-kadarı BMI-karışması bu veride ayrışmadı (Hawkins 2019 aynı-ekip FE-null ile tamamlanır).
- **Nedensellik etiketi (K6):** KORELE (öneri — ana oturum hükmeder) · **Gerekçe:** within-null + between-pozitif ayrışımı; endikasyon + maternal-BMI ayrışmadı ama ailesel-karıştırıcı ZORUNLU-açıklama olur
- **Ters nedensellik kontrolü (K7):** uygulanamaz (doğum-maruziyeti → 5-yaş tarama; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** doğrudan insan; evren tek-sağlık-sistemi (Doğu-MA, sigortalı) + 1987–2003 doğumlular → güncel-kohortlara + sigortasızlara genelleme-sınırlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "We found that, within families, cesarean delivery was not associated with higher BMI z score at age 5 years. This null finding suggests that confounding by unmeasured variables, such as maternal BMI and sociocultural factors, accounts for observed associations between cesarean delivery and BMI z score in some earlier studies."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar nedensellik KURMUYOR; elektif/acil-ayrımı + maternal-prepregnancy-BMI yokluğunu + sigortalı-evreni açıkça limit olarak yazıyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** maternal/prepregnancy-BMI YOK (en kritik eksik — between-pozitifin BMI-karışması test-edilemedi); elektif/acil + endikasyon + peripartum-antibiyotik YOK (doğum-sertifikası ikili-kayıt); sigorta-seçilimi (Doğu-MA tek-sistem).
- **İstatistik sorunlar:** diskordant-güç sınırlı (2.052/16.140, %12,7) → within-GA geniş; çoklu-duyarlılık yok (tek-model mektubu — Research Letter).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH R00-HD068506 + CDC 200-2008-M-26882; çıkar-çatışması beyanı yok.
- **Tekrarlanabilirlik (K10):** aynı-ekibin Hawkins 2019 FE-null (2-yaş/5-yaş, N=55.058/43.894) + Ahlqvist 2019 kardeş-FE-null ile yön-tutarlı; Yuan 2016 ters-yönlü (bu seride P1, PMID 27599167).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** sezaryen → 5-yaş BMI-z nedensel-artış iddiası: (i) within-FE +0,04 (−0,04–0,11) null (Tablo 2), (ii) between-ek +0,13 (0,04–0,22) anlamlı → sinyal ailesel, (iii) ayrıştırmasız +0,13 (0,08–0,17) within'a indirgenince buharlaşıyor
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hawkins SS vd. 2019 Child Obes (aynı-ekip FE-null, PMID 30883194); Yuan C vd. 2016 JAMA Pediatr (ters-yönlü within-pozitif, PMID 27599167); Martín-Calvo N vd. 2020 JECH SUN-within-family (341 diskordant, bu dizide sıradaki aday)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) maternal-BMI + elektif/acil-endikasyon + peripartum-antibiyotik-ayarlı diskordant-kardeş tekrarı gerekli

---

*Endikasyon işleme özeti (tahmin-başı): maternal-yaş/parite/ırk + çocuk-yaş/cinsiyet/doğum-yılı ayarlı lineer-karma within/between-ayrışımı; MATERNAL-BMI YOK (en kritik eksik — between-pozitifin BMI-karışması test-edilemedi, yazar-uyarılı); elektif/acil + endikasyon + peripartum-antibiyotik YOK; between-pozitifin within'da buharlaşması paylaşılmamış-ailesel (genetik + ev-çevresi + maternal-BMI) karıştırıcıyı işaretler. Vajinal-doğum referansı açıktır. Elektif/acil ayrımı YOKTUR (sertifika ikili-kayıt).*
