# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Eating frequency in relation to BMI in very young children: a longitudinal analysis.
- **Yazarlar / yıl / dergi:** Taylor RW, Iosua E, Heath A-LM, Gray AR, Taylor BJ, Lawrence JA, Hanna M, Cameron SL, Sayers R, Galland B / 2017 / Public Health Nutr (20:1372–1379)
- **DOI / PMID:** 10.1017/S1368980017000143 / PMID: 28238299 (PMCID: PMC10261283; Europe PMC ile doğrulandı, 2026-11-04; hasPDF Y, inPMC Y)
- **Tam metne erişildi mi:** evet (PMC10261283 açık erişim; Methods + Table 1–2 + Fig 1–2 + regression metni okundu; abstracttan sayı alınmadı)
- **Supplement okundu mu:** hayır (Europe PMC'de ek-tab yok; PMC sayfasında suppl. dosya görülmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-subagent va168

> **Arama kaydı (tek sorgu):** Europe PMC REST + web, 2026-11-04. Sorgu: `TITLE_ABS:(snacking OR "eating frequency" OR "eating window") AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` → hitCount **222** (resultType=core). Bu kayıt sorgu-kapsamından Fig-düzeyi tam-metinli prospektif null-kanıt olarak seçildi.

## SINIFLANDIRMA
- **D kodu:** D3 (GUIDELINE §3.1: insan, prospektif kohort-analizi [RCT kohort-analizi], ayarlı regresyon) — sonlanım ÖLÇÜLDÜ, D3z tavanı yok
- **E kodu:** E1 (§3.2) · **Gerekçe:** kullanılan doz = 2 yaşta günlük yeme sıklığı ort 5.5 ± 1.2/gün (4–7/gün %88–89) ; insanda ölçülen aralık = aynı örneklem dağılımı ; oran = ~1 kat (doğal maruziyet)
- **İlgili katman(lar):** L1, L3 (erken-yaşam yeme düzeni)
- **İlgili hipotez kartı/kartları:** belirlenmedi — ana oturum atar
- **Rakip model bağlantısı:** M-EBM / M-OBS (seyrek-yeme → fazla-kilo iddiasına karşı null-kanıt)

## TASARIM
- **Model sistemi:** insan popülasyonu; Prevention of Overweight in Infancy (POI) çalışması kohort-analizi, Dunedin Yeni Zelanda; 1–3.5 yaş çocuklar, her iki cinsiyet (erkek %52.8 diary grubunda)
- **n:** toplam 802 randomize; 2 yaşta 695 aktif (%87); günlük analizi n=371 (%46 diary-tamamlayan) ; grup başına yok (sürekli maruziyet: ek öğün/gün) ; **biyolojik replikat** 371 / teknik replikat yok (2 gün ortalaması)
- **Süre:** 1 yaş → 2 yaş (maruziyet) → 3.5 yaş (sonlanım); ~18-ay prospektif pencere + geriye-dönük (1-yaş BMI → 2-yaş sıklık) testi
- **Maruziyet / müdahale:** 2 yaşta yeme sıklığı: 48-saat beslenme günlüğü, ebeveyn 5-dakikalık bloklara öğün/atıştırma işaretler (ebeveyn-tanımlı ayrım); ardışık öğün başlangıcı >15 dk aralıklıysa ayrı occasion; öğüne 15 dk-içi atıştırma o öğüne gömülür; 2 gün ortalaması. İçecekler hariç (enerjili/enerjisiz ayrımı toplanmadı). POI müdahalesinde yeme-sıklığı tavsiyesi YOK.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi sürekli regresyon; ayar: POI müdahale grubu + tabakalama (deprivasyon, parite) + cinsiyet, doğum-ağırlığı, maternal eğitim, maternal pre-pregnancy BMI (öz-bildirim), hane-geliri, gebelikte sigara, eksklüzif emzirme haftası
- **Randomizasyon:** yok bu analiz için (RCT'nin kohort-analizi; kontrol+müdahale birlikte, grup ayarlandı) · **Körleme:** sonuç-ölçer grup-kör (blinded assessors); katılımcı/analiz körlüğü belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** BMI Z-skoru (WHO): current (2 yaş), subsequent-değişim (3.5 yaş, 2-yaş ayarlı), past (1-yaş BMI → 2-yaş sıklık)
- **Ölçüm yöntemi:** ÖLÇÜLDÜ — kilo Tanita WB-100 MA/WB110MA, boy Harpenden stadiometre / infant-boy Rollameter, duplike WHO-protokolü, BMI Z WHO referansı. Maruziyet ebeveyn-günlüğü (bildirim). Sonuç başına: BMI Z ÖLÇÜLDÜ.
- **Kayıt (registry) no ve protokol uyumu:** NCT00892983 (POI ana protokol); bu ikincil kohort-analizi ön-kayıtı belirtilmemiş (K9)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş
- [ ] Sükroz/nişasta eşlenmiş
- [ ] Termonötralite belirtilmiş (___ °C)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş
- [ ] Barındırma (tekli/çoklu) belirtilmiş
- [ ] Her iki cinsiyet

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM
- [ ] Serum tipi/konsantrasyonu ___
- [ ] O₂ gerilimi ___ %
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı
- [ ] Hücre hattı + pasaj no ___
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil)

> Not: bu çalışma insan kohortu olduğundan §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Yeme sıklığı 2 yaş (n=371) | — | 5.5 ± 1.2 /gün; Gün1 5.6 ± 1.3, Gün2 5.5 ± 1.4; 4–7/gün %88.1 (Gün1) / %88.9 (Gün2); öğün 3.0 ± 0.7/0.6, atıştırma 2.6 ± 1.3 / 2.5 ± 1.4 | — | — | ICC gün-arası 0.52; 2-gün ort. güvenilirlik 0.68; gün-farkı 0.1 ± 1.3 (%95 CI −2.6,+2.8) | Tablo 2 + metin |
| Current: 2-yaş sıklık → 2-yaş BMI Z (ayarlı) | — | ek öğün başına −0.02 | — | — | %95 CI −0.10,+0.05, NS | Results metni + Fig 2 |
| Current unadjusted | — | ek öğün başına −0.04 | — | — | %95 CI −0.12,+0.04 | Results metni |
| Subsequent: 2-yaş sıklık → 3.5-yaş BMI Z değişimi (ayarlı, 2-yaş BMI dahil) | — | ek öğün başına +0.02 | — | — | %95 CI −0.03,+0.06, NS | Results metni + Fig 2 |
| Subsequent unadjusted | — | +0.02 | — | — | %95 CI −0.03,+0.07 | Results metni |
| Past: 1-yaş BMI Z → 2-yaş sıklık (ayarlı) | — | BMI Z başına −0.03 öğün/gün | — | — | %95 CI −0.19,+0.13, NS | Results metni + Fig 2 |
| Past unadjusted | — | −0.06 öğün/gün | — | — | %95 CI −0.20,+0.07 | Results metni |
| Diary-tamamlayan vs tamamlamayan (seçim) | tamamlamayan anne yaşı 30.6 ± 5.5, üniversite %53.4, sigara %21.1 | tamamlayan anne yaşı 32.7 ± 4.7, üniversite %69.9, sigara %12.1 | +2.1 yıl yaş; eğitim p<0.001; sigara p=0.001; etnisite p=0.018 | — | — | Tablo 1 |
| Fig 2 kovaryatlar (anlamlı olanlar, yön) | — | yalnızca demografik/ebeveyn değişkenleri yıldızlı; sıklık-üç-modelde yıldız YOK | — | — | Fig 2 lejant *p<0.05 **p<0.01 ***p<0.001 | Fig 2 |

- **Dağılım ölçüsü:** SD (Tablo 1–2 ort ± SD); regresyon beta + %95 CI (SE/SD tabloda yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) sıklık bazı yukarıda; BMI Z mutlak bazı metinde sayı-tablo yok (model farkları Z-biriminde, dar CI)
- **Doz–yanıt (K4):** 1 düzey değil, sürekli doz (ek öğün/gün); eğim ~0 ve CI dar → doz-yanıt YOK (K4 negatif)
- **Zaman seyri:** cross (2y→2y) + 18-ay prospektif (2y→3.5y) + geriye (1y→2y) üç-modelde de null; ara-ölçüm yok
- **Etki büyüklüğü (standardize):** hesaplanamaz (beta ~0; yazar: CI üst/alt sınırları pratik/klinik önem eşiğinin çok altında)
- **Dropout / kayıp veri:** 2 yaşta %87 aktif ama diary %46; aktivite-kovaryatı eklenmedi (n=303'e düşerdi); ITT yok (kohort-analizi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 günlük-örneği (yöntem-figürü, veri değil); Fig 2 forest-plot (beta-CI çubukları, sayılar metinde)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2 yaşta ek öğün/gün BMI Z ile ilişkisiz (current −0.02, subsequent +0.02, ikisi de CI sıfırı kapsar ve dar); 1-yaş BMI de 2-yaş sıklığı öngörmez (−0.03). Bu yaşta sıklık-BMI bağı yok-pratikte-anlamsız.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Sık yeme korur/zarar verir"i göstermez; içecekler hariç, 2-günlük ölçüm, %46 diary-seçimi ve fiziksel-aktivite-ayarsızlığı nedeniyle sıfır-kanıtı mutlak yok-kanıtına büyütmez.
- **Nedensellik etiketi (K6):** KORELE (null) · **Gerekçe:** zaman-sıralı üç-model + ayarlı, ama gözlemsel, maruziyet kısa-pencereli ve öz-bildirimli
- **Ters nedensellik kontrolü (K7):** uygulanabilir evet ; ayrıştırıcı veri var — 'past' model (1-yaş BMI → 2-yaş sıklık) null (−0.03 [−0.19,+0.13]); yazar: büyük-çocuk-az-yer mekanizması bu yaşta çalışmıyor; 2-gün ICC düşüklüğü + seçim-farkı (eğitim/sigara) kalıntı-belirsizlik
- **İnsana çeviri mesafesi:** 1–3.5 yaş Dunedin NZ, küçük-mide + ebeveyn-kontrollü sıklık + içsel-doyum bağlamı; büyük-çocuk/erişkin $genellenemez; içecek-hariç tanım enerji-içeceklerini kaçırır

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Yeme sıklığı bu yaşta BMI ile ilişkili değil; büyük-yaşta görülen ilişkiler yaşla-azalan enerji-öz-düzenleme veya kiloya-bağlı davranıştan olabilir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok (yazar klinik-önemsizlik vurgusu CI-daralığına dayanır, veri-tablosuyla uyumlu)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** diary %46 (seçim: daha yaşlı/eğitimli/az-sigara-içen anneler); 2-günlük sıklık güvenilirliği orta (ICC 0.52); içecekler hariç (süt dahil değil); gıda-türü/enerji/diyet-kalitesi yok; fiziksel aktivite ayarı yok; ebeveyn-öğün-tanımı standardize değil
- **İstatistik sorunları:** n=371'e göre dar CI güçlü, ama 2-gün ortalaması within-person varyansı tam gideremez (yazar kabul eder); VIF/heteroskedastisite kontrolü belirtilmiş (sorun bildirilmemiş)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** HRC NZ 08/374, 12/281, 12/310; KPS Fellowship + Otago postdoc; çıkar-çatışması yok
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok bu kayıtta; He-2000 okul-öncesi null-yönüyle uyumlu (tartışma ref 12)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no) — ana oturum atar
- **Bu çalışmanın zayıflattığı iddia(lar):** "seyrek-yeme → fazla-kilo (erken-yaş)" iddiası ZAYIFLAR (üç-yönlü null)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Kaisari-2013 meta (sıklık-obezite %22 azalma, erkek-spesifik); Murakami-Livingstone-2014; Toschke-2005; Franko/Ritchie NGHS ergen-kız serisi (yaş-etkileşimi karşılaştırması için)
- **Açtığı veri açığı:** içecek-dahil, ≥4-günlük, aktivite-ayarlı, tekrarlı-sıklık ölçümlü 1–5 yaş prospektif tekrar
