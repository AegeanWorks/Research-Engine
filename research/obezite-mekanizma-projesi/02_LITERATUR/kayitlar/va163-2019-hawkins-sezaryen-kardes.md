# ÇALIŞMA KAYDI — va163 Hawkins sezaryen-kardeş

> Karşı-kanıt zinciri kaydı (va163): between-family POZİTİF (sezaryen-BMI-z +0,08; obezite-OR 1,26) → family-fixed-effects'te TAMAMEN NULL'a sönümleniyor (β −0,03; OR 1,23 GA-geniş-null) → paylaşılan-aile karıştırıcısı.
> Europe PMC sorgusu (damga 2026-11-04): TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI OR overweight) AND TITLE_ABS:(child* OR offspring) AND TITLE_ABS:(prospective OR cohort OR longitudinal) — bu kayıt sorgu-kümesinden seçildi; PMID/DOI Europe PMC core-kayıt ile doğrulandı.
> Sibling-pair önceliği: üç-kademeli tasarım (full-GEE → sibling-GEE → sibling-FE) + 5-yaş tekrarı içerir.

---

## KÜNYE
- **Başlık:** Examining Associations between Perinatal and Postnatal Risk Factors for Childhood Obesity Using Sibling Comparisons
- **Yazarlar / yıl / dergi:** Hawkins SS, Baum CF, Rifas-Shiman SL, Oken E, Taveras EM / 2019 / Childhood Obesity 15(4):254–261
- **DOI / PMID:** 10.1089/chi.2018.0335 / PMID 30883194 (PMCID PMC6622557; Europe PMC core-kayıt ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin; Tablo 1–3 doğrulandı — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** evet (Supp Tables S1–S3: 5-yaş sosyal-patern + 5-yaş üç-kademeli tahminler; Europe PMC hasSuppl Y)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va163 (literatür okuma alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** D4 önerisi (EHR-doğum-sertifikası linkage + sibling family-fixed-effects; 2-yaş + 5-yaş tekrarlı — ana oturum hükmeder; GUIDELINE §3.1)
- **E kodu:** E1 önerisi · **Gerekçe:** kullanılan doz = sezaryen (ikili, hastane-kayıtlı) ; insanda ölçülen aralık = kohort-içi %23,5 sezaryen ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: 2-yaş/5-yaş BMI-z + obezite)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; sezaryen → çocukluk-obezitesi nedensel kartına ALEHTE veri)
- **Rakip model bağlantısı:** M-OBS (gözlemsel; between-vs-within ayrışımı konfounder-testidir)

## TASARIM
- **Model sistemi:** insan popülasyonu; Linked CENTURY (Atrius Health Doğu-Massachusetts well-child EHR + Massachusetts doğum-sertifikası linkage, 1987–2006 doğumlular); kardeşler ortak-aile-tanımlayıcıyla eşleşti (biyolojik-olmayan-kardeş-kalıntısı yazar-uyarılı, küçük-oran)
- **n:** toplam 2-yaş N=55.058 (sezaryen-analizi N=54.980; sezaryen 12.941 [%23,5]; obezite 3.231 [%5,9]) ; sibling-alt-örnek N=21.439 (sezaryen 4.380 [%20,4]) ; **FE-diskordant: 1.008 set / 2.263 birey** ; 5-yaş N=43.894 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** well-child 2-yaş (≥2–<3) + 5-yaş (≥5–<6) taramaları; maruziyet doğumda, sonlanım yıllar-sonra
- **Maruziyet / müdahale:** sezaryen (hastane-kayıtlı, ikili: sezaryen vs değil)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** vajinal-doğum (sezaryen-olmayan) = AÇIK referans
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (klinik-ölçüm standart-protokol ama kör-değil)
- **Birincil sonlanım (önceden belirlenmiş):** yaş-cinsiyet BMI-z (CDC-büyüme-eğrisi, sürekli) + ikili-obezite (≥95. persentil)
- **Ölçüm yöntemi:** well-child hemşire-ölçümü (0,25 lb + dik-boy, yazılı-protokol) → BMI → CDC-z/persentil (ölçüm-hatası düşük)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel linkage; K9 ön-kayıt yok; Stata 15.1 GEE + FE

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan EHR-linkage — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: 2-yaş obezite / BMI-z | — | %5,9 (3.231); BMI-z −0,13±1,19 | — | — | — | Tablo 1 |
| Maruziyet prevalansı | vajinal %76,5 | sezaryen %23,5 (sibling-alt-örnekte %20,4) | — | — | — | Tablo 1 |
| **BMI-z, 2-yaş full-GEE ayarlı (N=54.980)** | **vajinal ref** | **β +0,08** | **+0,08 SD** | — | **%95 GA 0,06–0,10** | **Tablo 3** |
| BMI-z, 2-yaş sibling-GEE (N=21.439) | vajinal ref | β +0,08 | +0,08 SD | — | %95 GA 0,04–0,13 | Tablo 3 |
| **BMI-z, 2-yaş sibling-FE (N=21.439)** | **vajinal-kardeş ref** | **β −0,03** | **−0,03 SD** | — | **%95 GA −0,11–0,04 (null)** | **Tablo 3** |
| **Obezite-OR, 2-yaş full-GEE** | **vajinal ref 1,00** | **OR 1,26** | — | **+%26** | **%95 GA 1,16–1,37** | **Tablo 3** |
| Obezite-OR, 2-yaş sibling-GEE | vajinal ref | OR 1,33 | — | +%33 | %95 GA 1,16–1,54 | Tablo 3 |
| **Obezite-OR, 2-yaş sibling-FE (1.008 diskordant-set)** | **vajinal-kardeş ref** | **OR 1,23** | — | — | **%95 GA 0,87–1,74 (null)** | **Tablo 3** |
| 5-yaş tekrarı (Supp): between BMI-z/obezite | vajinal ref | sezaryen-pozitif (2-yaşla aynı-yön) | — | — | anlamlı (Supp Table S3) | Supp Table S3 |
| 5-yaş sibling-FE | vajinal-kardeş ref | null (emzirme + sezaryen + GDM hepsi null; sigara BMI-z null, obezite-azaltıcı) | — | — | Supp Table S3 | Supp Table S3 |
| Eş-zamanlı dört-maruziyet FE (2-yaş): emzirme / sigara / GDM | — | emzirme-FE −0,04 (null); sigara-FE −0,00 (null); GDM-FE −0,02 (null) | — | — | Tablo 3 | Tablo 3 |

- **Dağılım ölçüsü:** %95 GA (GEE-kümelenmiş + FE); tanımlayıcıda SD (Tablo 1)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 2-yaş obezite %5,9 → 5-yaş %12+; between-etki küçük-mutlak (+0,08 SD ≈ BMI-z'nin %7'si)
- **Doz–yanıt (K4):** uygulanamaz (ikili maruziyet, 1 seviye)
- **Zaman seyri:** 2-yaş + 5-yaş AYNI patern (between-pozitif → within-null); tutarlılık-zaman-boyutu
- **Etki büyüklüğü (standardize):** between +0,08 SD; FE −0,03 SD (null-bandı); FE-OR 1,23 ama GA 0,87–1,74 (güç-sınırlı)
- **Dropout / kayıp veri:** maruziyet-bazında N-farklı (sezaryen 1987+, sigara 1992+, GDM 1996+); FE yalnızca diskordant-sonlanımlı setlere dayanır (1.008/21.439) → güç-düşüşü yazar-tartışmalı; < %0,2 kovaryet-eksik kodlanarak tutuldu
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (üç Tablo + S-tablolar); Tablo 2 sosyal-patern (sezaryen maternal-yaş/eğitimle artış yönlü, obezite ters-yönlü) — sayı-hücreleri bu kayda alınmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Between-tahminler full-örnek + sibling-örnekte AYNI büyüklükte (β +0,08/+0,08; OR 1,26/1,33) → ölçülmüş-kovaryetler değil, ölçülmemiş-aile-içi faktörler sinyali taşıyor olmalı; FE'ye geçince BMI-z −0,03'e + obezite-OR GA-geniş-null'a sönümleniyor; 5-yaşta AYNI patern tekrarlanıyor. Klasik sibling-konfounder-örüntüsü.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Sezaryen 5-yaşta da etkisizdir-kanıtlandı" göstermiyor — FE-gücü diskordant-setle sınırlı (OR-GA 0,87–1,74 gerçek-etkiyi dışlamaz); "korur" göstermiyor (β-negatif null-bantta). Maternal-BMI YOKLUĞU en-kritik-eksik → between-pozitifin ne-kadarı BMI-karışması bilinemez (Ahlqvist S11'deki %15–16-sönüm burada test-edilemedi).
- **Nedensellik etiketi (K6):** KORELE (öneri — ana oturum hükmeder) · **Gerekçe:** within-null + between-pozitif ayrışımı; endikasyon + maternal-BMI ayrışmadı
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (doğum-maruziyeti → yıllar-sonra tarama; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** doğrudan insan; evren tek-sağlık-sistemi (Doğu-MA) + kardeşli-ailelere koşullu → genel-popülasyona genelleme-sınırlı; bazı-kardeşler non-biyolojik olabilir (genetik-kontrol kısmi)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Our findings suggest that unmeasured genetic, environmental, and familial factors are likely confounding associations between breastfeeding, cesarean delivery, prenatal smoking, and GDM with childhood obesity in observational studies."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar nedensellik KURMUYOR; güç-sınırlılığını + non-biyolojik-kardeş + self-report-sigara + maternal-BMI-yokluğunu açıkça limit olarak yazıyor; önceki Rifas-Shiman-2018 within-null bulgusunu doğrulayan-yönde konumlandırıyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** maternal/prepregnancy-BMI YOK (doğum-sertifikası döneminde kayıtsız — en kritik eksik); elektif/acil + endikasyon + peripartum-antibiyotik YOK (hastane-ikili-kayıt); emzirme yalnızca-başlatma (süre yok); maternal-sigara self-report (düşük-ölçüm); non-biyolojik-kardeş-kalıntısı.
- **İstatistik sorunlar:** FE-gücü diskordant-setle sınırlı (2-yaş obezite-FE 1.008 set → OR-GA 0,87–1,74); GEE-robust-SE ama çoklu-maruziyet düzeltmesi yok; FE-kovaryet-seti between'den farklı (ırk-düştü, kardeş-sırası-eklendi).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIDDK P30-DK092924 + K24-DK105989; yazar-çıkar-beyanı yok.
- **Tekrarlanabilirlik (K10):** 5-yaş-tekrarıaynı-örneklemde yön-tutarlı; Rifas-Shiman 2018 (aynı-ekip, within-null) + Ahlqvist 2019 (bu seride P2, FE-null) ile yön-tutarlı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** sezaryen → 2/5-yaş obezitesi nedensel-artış iddiası: (i) BMI-z-FE −0,03 (−0,11–0,04) null (Tablo 3), (ii) obezite-FE OR 1,23 (0,87–1,74) null, (iii) between-pozitifin sibling-örnekte aynen-korunup FE'de-buharlaşması konfounder-örüntüsü; 5-yaşta aynı (Supp Table S3)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Rifas-Shiman SL vd. 2018 JAMA Pediatr (sezaryen-BMI-z within/between, PMID 30073274, Discussion [29]); Yuan 2016 (bu seride P1, tartışma [28] — ters-yönlü); Martín-Calvo 2020 JECH SUN-within-family (341 diskordant, bu kayda alınmadı — sıradaki aday)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) maternal-BMI + endikasyon/elektif-acil + peripartum-antibiyotik-ayarlı diskordant-kardeş tekrarı gerekli

---

*Endikasyon işleme özeti (tahmin-başı): between-GEE çocuk-cinsiyeti + maternal-ırk/eğitim/yaş/medeni-durum + hane-çocuk-sayısı + doğum-yılı + aile-kümelenmesi ayarlı; MATERNAL-BMI YOK (en kritik eksik — between-pozitifin BMI-karışması test-edilemedi); elektif/acil + endikasyon + peripartum-antibiyotik YOK; sibling-FE ölçülmemiş-genetik/çevresel/ailesel faktörleri sabitler (non-biyolojik-kardeş-kalıntısıyla kısmi). Vajinal-doğum referansı açıktır. Elektif/acil ayrımı YOKTUR (doğum-sertifikası ikili-kayıt).*
