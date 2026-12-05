# ÇALIŞMA KAYDI — va163-k5a Rifas-Shiman sibling-null

> Karşı-kanıt zinciri kaydı (va163-k5a): within/between-ayrışımlı sibling-tasarım; havuzlanmış POZİTİF (+0,13) within-family'de TAMAMEN NULL'a sönümleniyor (+0,04, GA sıfırı kapsıyor) → gözlenen ilişki aile-arası karıştırıcıdır.
> Europe PMC sorgusu (damga 2026-11-04): TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling) — bu kayıt sorgu-kümesinden seçildi; PMID/DOI Europe PMC core-kayıt ile doğrulandı.
> Sibling-pair önceliği: between-within ayrışım modeli (βw + βd) içeren TEK CS-odaklı kısa rapordur; Hawkins 2019 (FE, ayrı kayıt) ile aynı veri-havuzu farklı analizdir.

---

## KÜNYE
- **Başlık:** Association of Cesarean Delivery With Body Mass Index z Score at Age 5 Years
- **Yazarlar / yıl / dergi:** Rifas-Shiman SL, Gillman MW, Hawkins SS, Oken E, Taveras EM, Kleinman KP / 2018 / JAMA Pediatrics 172(8):777–779 (research letter)
- **DOI / PMID:** 10.1001/jamapediatrics.2018.0674 / PMID 29889944 (PMCID PMC6142919; Europe PMC core-kayıt ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin; Tablo 1–2 doğrulandı — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** hayır — yok (Europe PMC hasSuppl N; research-letter formatı, ek dosya yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va163-k5a (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** D4 önerisi (EHR + doğum-sertifikası linkage sibling-kohortu; between-within ayrışım modeli; maruziyet doğum-sertifikası, sonlanım well-child EHR — ana oturum hükmeder; GUIDELINE §3.1)
- **E kodu:** E1 önerisi · **Gerekçe:** kullanılan doz = sezaryen (ikili, hastane-kayıtlı) ; insanda ölçülen aralık = kohort-içi %19,9 sezaryen ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: 5-yaş BMI-z)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; sezaryen → çocukluk-obezitesi nedensel kartına ALEHTE veri)
- **Rakip model bağlantısı:** M-OBS (gözlemsel; within-vs-between ayrışımı konfounder-testidir)

## TASARIM
- **Model sistemi:** insan popülasyonu; Linked CENTURY (Atrius Harvard Vanguard Doğu-Massachusetts well-child EHR + Massachusetts doğum-sertifikası linkage, 1987–2003 doğumlu sibblingler); sigortalı popülasyon
- **n:** toplam 16.140 kardeş + 8.070 anne (sezaryen 3.204 [%19,9]) ; aile-dağılımı: iki-kardeş-vajinal 11.910 (%73,8) ; diskordant 2.052 (%12,7) ; iki-kardeş-sezaryen 2.178 (%13,5) ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** maruziyet doğumda (1987–2003), sonlanım 5–<6 yaş well-child taraması
- **Maruziyet / müdahale:** sezaryen (doğum-sertifikası, ikili: evet/hayır)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** vajinal-doğum = AÇIK referans
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (idari kayıt + klinik ölçüm)
- **Birincil sonlanım (önceden belirlenmiş):** 5-yaş CDC yaş-cinsiyet BMI-z skoru (sürekli)
- **Ölüm yöntemi düzeltmesi — Ölçüm yöntemi:** EHR boy-kilo → BMI kg/m² → CDC referans-z
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel linkage; K9 ön-kayıt yok

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan linkage-kohortu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI-z ort (aile-tipi) | iki-vajinal 0,45 (SD 0,99; n=11.910) | diskordant 0,51 (1,04); iki-sezaryen 0,63 (0,99) | +0,06 / +0,18 | — | — | Tablo 1 |
| Ayrışımsız ayarlı fark (sezaryen vs vajinal) | vajinal ref | +0,13 | +0,13 z | — | %95 GA 0,08–0,17 | Tablo 2 |
| **Within-family ayarlı βw (birincil-karşı)** | **aile-içi vajinal-kardeş ref** | **+0,04** | **+0,04 z** | — | **%95 GA −0,04–0,11 (NULL)** | **Tablo 2** |
| Between-family ek ayarlı βd | — | +0,13 | +0,13 z | — | %95 GA 0,04–0,22 | Tablo 2 |
| Within-family ham βw | aile-içi ref | +0,02 | — | — | %95 GA −0,05–0,09 (NULL) | Tablo 2 |
| Between-family ek ham βd | — | +0,15 | — | — | %95 GA 0,06–0,24 | Tablo 2 |

- **Dağılım ölçüsü:** %95 GA (aile-kümelenmesine göre düzeltilmiş lineer-karma model PROC GLIMMIX; kovaryet: maternal-yaş, parite, ırk/etnisite + çocuk-yaşı, cinsiyet, doğum-yılı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) kohort-ort BMI-z 0,48 (SD 1,00); ham aile-tipi gradyanı 0,45 → 0,51 → 0,63
- **Doz–yanıt (K4):** uygulanamaz (ikili maruziyet; 1 doz-seviyesi)
- **Zaman seyri:** tek-tarama (5–<6 yaş)
- **Etki büyüklüğü (standardize):** within-family +0,04 z (≈sıfır); between-ek +0,13 z
- **Dropout / kayıp veri:** EHR-tabanlı; dahil = 5-yaş well-child + linkli-doğum-sertifikası olanlar; seçim-yanlılığı IPW'siz (research-letter, sayısız)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (iki tablo tam)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Ayrışımsız model POZİTİF (+0,13, GA 0,08–0,17) iken etkinin TAMAMI aile-arası bileşende (βd +0,13); aile-içi bileşen sıfırla örtüşüyor (+0,04, GA −0,04–0,11). Yani sezaryenli-çocuklar daha kilolu GÖRÜNÜYOR ama sezaryenli-KARDEŞ vajinal-kardeşten farklı DEĞİL → sinyal paylaşılan-aile faktörüdür, doğum-şeklinin kendisi değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Sezaryen korur/etkisizdir" nedensel-kanıtı DEĞİL — within-tahmin GA'sı küçük-pozitifi dışlamaz (−0,04–0,11); elektif/acil + maternal-BMI verisi YOK (yazar-limiti), o yüzden hangi karıştırıcının taşıdığı bu veride tanımlanamaz.
- **Nedensellik etiketi (K6):** KORELE (öneri — ana oturum hükmeder) · **Gerekçe:** aile-sabitlemesi etkiyi sıfırlıyor; kalan between-sinyal ölçülmemiş-ailesel konfounderla uyumlu
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (doğum → 5-yaş; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** doğrudan insan; ama TAMAMI sigortalı Doğu-Massachusetts + doğum-sertifikası maruziyet-hatası + yalnızca 5-yaş tek-tarama → genelleme-sınırlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Within families, cesarean delivery was not associated with higher BMI z score… confounding by unmeasured variables, such as maternal BMI and sociocultural factors, accounts for observed associations in some earlier studies."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar null-sonucu abartmıyor; maternal-BMI-verisizliğini ve sigortalı-örneklemi limit olarak yazıyor; "maternal BMI differs more between families than across pregnancies, which is another reason to use a sibling-pairs design" cümlesi tasarım-gerekçesidir, veri-değil.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** elektif/acil ayrımı YOK (en kritik eksik — endikasyon-testi yapılamaz); maternal-prepregnancy-BMI YOK (yazar-uyarılı); yalnızca-sigortalı popülasyon; doğum-sertifikası maruziyet-hatası; tek-yaş (5) taraması, süreklilik yok.
- **İstatistik sorunlar:** research-letter kısalığı (güç-hesabı, seçim-tablosu yok); biyolojik-olmayan-kardeş kalıntısı (Hawkins 2019 aynı-havuzda uyarıyor, küçük-oran).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH R00-HD068506 (Hawkins) + National Center for Chronic Disease Prevention and Health Promotion 200-2008-M-26882 (Taveras); fon-sağlayıcı rol-beyanı yok; çıkar-çatışması: none reported.
- **Tekrarlanabilirlik (K10):** aynı-havuz Hawkins 2019 FE-null (ayrı kayıt, PMID 30883194) yön-tekrarıdır; Ahlqvist 2019 İsveç-FE-null (ayrı kayıt, PMID 31809506) bağımsız-havuz tekrarıdır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** sezaryen → offspring-adiposite nedensel-artış iddiası: ayrışımsız +0,13 (0,08–0,17) → within-family +0,04 (−0,04–0,11) NULL (Tablo 2); between-ek +0,13 (0,04–0,22) konfounder-taşıyıcıdır
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hawkins 2019 (bu seride kayıtlı, PMID 30883194); Mueller 2021 Project-Viva emek-tipli ayrım (PMID 33199815); Mínguez-Alarcón 2021 DXA-maternal-BMI (PMID 34623410)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) elektif/acil + maternal-BMI-ölçümlü within-family tekrarı gerekli

---

*Endikasyon işleme özeti (tahmin-başı): ayarlı model maternal-yaş + parite + ırk/etnisite + çocuk-yaşı/cinsiyet/doğum-yılı ayarlı; MATERNAL-BMI AYARI YOK (veri yok); ELEKTİF/ACİL AYRIMI YOKTUR. Within-family bileşen paylaşılan-ailesel (genetik + ev-çevresi) faktörleri sabitler. Vajinal-doğum referansı açıktır.*
