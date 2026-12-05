# ÇALIŞMA KAYDI — VA-164 K5-null (T409 adversarial)

> T409 · VA-164 · K5 (adversarial: emzirme-kilo-null-karşıtı + sosyoekonomik-konfounder) · Figür/Tablo düzeyinde tarama.
> Kural K1: VERİ bölümü sayılarla dolduruldu. Abstract KULLANILMADI (yasak) — tüm sayılar tam-metin Tablo 2 + Tablo 3'ten.
> Sibling kaydı — adversarial null: between-pozitif → within-null sönümü. İddia üretmez, ana oturum hükmeder.
> Sorgu damgası (Europe PMC REST + PMC tam-metin, 2026-11-06): PMID 30883194 tek-künye doğrulama; tarama K5a/K5b sorularını yineler, T326 omurgası yeniden okunmadı.

---

## KÜNYE
- **Başlık:** Examining Associations between Perinatal and Postnatal Risk Factors for Childhood Obesity Using Sibling Comparisons
- **Yazarlar / yıl / dergi:** Hawkins SS, Baum CF, Rifas-Shiman SL, Oken E, Taveras EM / 2019 / Childhood Obesity 15(4):254–261
- **DOI / PMID:** 10.1089/chi.2018.0335 / PMID 30883194 / PMCID PMC6622557 (Europe PMC doğrulandı 2026-11-06; tam-metin PMC açık)
- **Tam metne erişildi mi:** evet (PMC tam-metin: Methods + Results + Tablo 1–3 + Discussion okundu)
- **Supplement okundu mu:** hayır (Supp Tablo S2–S3 açılmadı; 5-yaş sayıları ana-metin özetinden aktarılmadı — yalnızca 2-yaş Tablo 2/3 sayılaştırıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T409 VA-164 K5 adversarial

## SINIFLANDIRMA
- **D kodu:** D3 (insan, bağlantılı kohort + sibling sabit-etki, objektif klinik antropometri) — Gerekçe: Linked CENTURY (well-child ölçümü + doğum sertifikası), between (GEE, aile-kümelemeli) vs within (family fixed-effects) doğrudan karşılaştırma
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = emzirme başlatma (hastane taburculuk kaydı, evet/hayır, gerçek maruziyet) ; insanda ölçülen aralık = ABD Massachusetts 1987–2003 doğumlular, 2 yaş ölçümü ; oran = n/a (gözlemsel gerçek-doz, supra-fizyolojik yok)
- **İlgili katman(lar):** L1 (organizma düzeyi adiposite: BMI z + ≥95p obezite) + SES-konfounding katmanı (Tablo 2 sosyal-patterning)
- **İlgili hipotez kartı/kartları:** H20 (emzirme/formül zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel emzirme-koruması → aile-SES seçilimi açıklaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; Linked CENTURY Study — Atrius Health well-child ziyaretleri + Massachusetts doğum sertifikası bağlantısı; 2 yaş birincil kohort, 5 yaş tekrar kohortu
- **n:** toplam 55,058 (2-yaş emzirme analizi) ; sibling alt-örneklem 21,455 ; discordant fixed-effects (obezite dikotom): 2,260 birey / 1,006 sibship-seti ; BMI z FE: 21,455 (sürekli sonlanımda tüm siblingler) ; grup başına n/a (ikili maruziyet) ; **biyolojik replikat** n/a (gözlemsel) / teknik replikat n/a
- **Süre:** 2 yaş birincil (≥2–<3 yaş well-child penceresi); 5 yaş tekrar (≥5–<6 yaş, N=43,894 full — sayı Tablo S3'te, bu kayda çıkarılmadı)
- **Maruziyet / müdahale:** emzirme başlatma (breastfeeding initiation, doğum hastanesinde taburculukta kaydedilen evet/hayır, doğum sertifikası kaynağı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** başlatmayan çocuklar (between-GEE); başlatma-diskordant kardeş (within-FE, anne kendi kontrolü)
- **Randomizasyon:** yok (gözlemsel + sibling doğal-deney) · **Körleme:** katılımcı n/a / uygulayıcı n/a / analiz n/a (ölçüm klinik personel protokolü, maruziyet kayıttan — körleme bildirilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** yaş-cinsiyet BMI z-skoru (CDC büyüme eğrileri) + obezite (BMI ≥95p vs <95p); Methods'ta iki sonlanım da tanımlı (K9 kayma yok)
- **Ölçüm yöntemi:** klinik boy-kilo (0.25 lb hassas terazi + ayakta boy, yazılı protokol); BMI = kg/m²; CDC yaş-cinsiyet z/persentil dönüşümü
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohort; analiz planı Methods'ta üç-model olarak tanımlı)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** BAŞLATMA (initiation ever/never) — SÜRE YOK, EKSKLÜZİV vs parsiyel ayrımı YOK (doğum sertifikası süre sormuyor; yazarlar Limitation'da açıkça yazıyor). VA-164'ün "exclusive-months" boşluğunu KAPATMAZ — doz-hükmü kurulamaz (K4: tek-seviye).
- **SES işleme:** Model 1 (full-GEE) + Model 2 (sibling-GEE): çocuk cinsiyeti, maternal ırk/etnisite, eğitim, yaş, medeni durum, hanedeki çocuk sayısı, doğum yılı + aile-kümelemesi (GEE). Model 3 (FE): aynı kovaryatlar + kardeş-sırası (ırk düşürüldü — aile-içi değişmiyor). Tablo 2'de maruziyet VE sonlanımın ikisi de sosyal-patternli (aşağıda sayılar).
- **Sibling tasarımı:** EVET — family fixed-effects (Model 3); obezite-FE yalnızca diskordant setlerde fit edildi (1,006 set / 2,260 birey); BMI z-FE tüm siblinglerde (21,455). Between→within atenüasyon = konfounding testi.

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — n/a (insan)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — n/a
- [ ] Sükroz/nişasta eşlenmiş — n/a
- [ ] Termonötralite belirtilmiş (___ °C) — n/a
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — n/a
- [ ] Barındırma (tekli/çoklu) belirtilmiş — n/a
- [ ] Her iki cinsiyet — evet (erkek %51, kız %49; cinsiyet kovaryatı)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — n/a
- [ ] Serum tipi/konsantrasyonu ___ — n/a
- [ ] O₂ gerilimi ___ % — n/a
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — n/a
- [ ] Hücre hattı + pasaj no ___ — n/a
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — n/a

## VERİ  ⟵ *sayılar; yorum yok*

**Tablo 3-üst — BMI z-skoru, emzirme başlatan vs başlatmayan farkı (β, %95 CI):**

| Sonlanım | Kontrol (başlatmayan referans) | Müdahale (başlatan β) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI z, 2 yaş, full-adjusted (N=55,058) | referans 0 | β −0.06 | −0.06 z-birimi | — (z-skoru) | %95 CI −0.09 ila −0.04 (anlamlı) | Tablo 3-üst satır 1 |
| BMI z, 2 yaş, sibling-GEE (N=21,455) | referans 0 | β −0.06 | −0.06 z-birimi | — | %95 CI −0.10 ila −0.02 (anlamlı) | Tablo 3-üst satır 2 |
| BMI z, 2 yaş, sibling-FE (N=21,455) | referans 0 | β −0.04 | −0.04 z-birimi | — | %95 CI −0.10 ila +0.03 (ns, sıfırı kapsıyor) | Tablo 3-üst satır 3 |

**Tablo 3-alt — Obezite (≥95p vs <95p), OR (%95 CI):**

| Sonlanım | Kontrol (başlatmayan referans) | Müdahale (başlatan OR) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Obezite, 2 yaş, full-adjusted (N=55,058) | referans OR 1.00 | OR 0.80 | −0.20 odds-oranı | −%20 odds | %95 CI 0.73–0.87 (anlamlı) | Tablo 3-alt satır 1 |
| Obezite, 2 yaş, sibling-GEE (N=21,455) | referans OR 1.00 | OR 0.80 | −0.20 | −%20 | %95 CI 0.69–0.92 (anlamlı) | Tablo 3-alt satır 2 |
| Obezite, 2 yaş, sibling-FE discordant (N=2,260 birey / 1,006 set) | referans OR 1.00 | OR 0.97 | −0.03 | −%3 | %95 CI 0.72–1.32 (ns) | Tablo 3-alt satır 3 + dipnot tf2 |

**Tablo 2 — Sosyoekonomik-konfounder patterning (aynı kohort, 2 yaş):**

| Sonlanım | Kontrol | Müdahale / gradyan | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Emzirme başlatma, maternal eğitim | elementary %55.6 | 5+ yıl kolej %92.1 | +36.5 puan | +%66 relatif | Tablo 2 (p bildirilmemiş, ham %) | Tablo 2 maternal-education bloğu |
| Obezite, maternal eğitim | elementary %13.5 | 5+ yıl kolej %4.8 | −8.7 puan | −%64 relatif | Tablo 2 (ham %) | Tablo 2 |
| Emzirme başlatma, medeni durum | evli-değil %62.1 | evli %81.4 | +19.3 puan | +%31 | Tablo 2 | Tablo 2 marital bloğu |
| Obezite, medeni durum | evli %5.3 | evli-değil %8.7 | +3.4 puan | +%64 | Tablo 2 | Tablo 2 |
| Emzirme başlatma, maternal yaş | 13–19 yaş %53.4 | 40+ yaş %88.1 | +34.7 puan | +%65 | Tablo 2 | Tablo 2 age bloğu |
| Kohort baz BMI z (SD) | — | −0.13 (SD 1.19), N=55,058 | baz | — | — | Tablo 1 emzirme-paneli |
| Kohort baz obezite | — | %5.9 (3,226/55,058) | baz | — | — | Tablo 1 |

- **Dağılım ölçüsü:** %95 CI (Tablo 3 regresyon); SD yalnızca Tablo 1 baz-tanımda (BMI z SD 1.19–1.21) ← *SEM değil, çeviri yok*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) emzirenlerde ham BMI z −0.12 vs emzirmeyenlerde −0.14 bandı (Tablo 1 ham fark ~0.02 z); regresyon-ayarlı fark −0.06 z = SD'nin ~1/20'si (0.06/1.19); obezite ham %5.9 → ayarlı OR 0.80'in mutlak karşılığı Tablo 1'de verilmemiş (göreli-tek-başına yorumlanmaz).
- **Doz–yanıt (K4):** 1 doz seviyesi (ever/never ikili) ; monotoniklik test EDİLEMEZ ; doz-etki YOK-hükmü kurulamaz — VA-164 doz-borcu açık kalır.
- **Zaman seyri:** tek-pencere 2 yaş birincil; 5-yaş tekrarı ana-metin özetinde "tutarlı" (sayılar Supp Tablo S3'te — bu kayda çıkarılmadı, abstract'tan alınmadı).
- **Etki büyüklüğü (standardize):** β −0.06 / SD 1.19 ≈ d −0.05 (çok küçük); FE'de β −0.04 ≈ d −0.03 (sıfır-çevresi); OR 0.80→0.97 sönümü = %83'lük koruma-sinyali kaybı [(0.80−1.00)→(0.97−1.00): 0.20→0.03].
- **Dropout / kayıp veri:** obezite-FE'de 21,455 → 2,260 birey (%89.5 daralma, yalnızca diskordant setler); yazarlar güç-kaybı uyarısı yapıyor (Discussion). Kayıp-kovaryat < %0.2, kodlanarak tutuldu (Methods).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (tablo-makale); 5-yaş β/OR'lar yalnızca "attenuated and were no longer significant" cümlesiyle özetli (ana-metin Results paragrafı) — sayı çıkarılmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Between-tasarımda küçük ama anlamlı emzirme-koruması (BMI z −0.06, OR 0.80) kardeş-sabit-etkide sıfıra sönüyor (BMI z −0.04 ns, OR 0.97 ns). Maruziyet VE sonlanım aynı SES yönünde patternli (yüksek-eğitim/evli/ileri-yaş → daha çok emzirme + daha az obezite) → between-pozitifin SES/aile-konfoundingiyle şişmesi deseni. Sönüm hem sürekli (z) hem dikotom (obezite) sonlanımda aynı yönde.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Emzirme kilo için etkisizdir, nokta" kanıtı değil — (a) maruziyet yalnızca başlatma (süre/eksklüzivite yok), (b) FE obezite-CI geniş (0.72–1.32, %28 koruma da %32 zarar da dışlanamıyor), (c) 2-yaş erken-pencere (ergen/adult adipositeye genelleme yok). Null = nedensel-sıfır değil, konfounding-tavanı.
- **Nedensellik etiketi (K6):** KORELE (between-GEE) → NULL (within-FE) · **Gerekçe:** paylaşılan aile-çevresi/genetik heterojenlik FE'de silinince nokta-tahmin sıfıra çöktü + CI sıfırı kapsadı; SES-patterning (Tablo 2) konfounding-yapısını doğruluyor.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (bebek-kilo→emzirme-başlatma yolu bu tasarımda ayrıştırılmadı; yazarlar tartışmadı) ; prematüre/düşük-doğum-ağırlığı yolu kovaryatta yok (bu kohortta kontrol-listesinde bildirilmemiş).
- **İnsana çeviri mesafesi:** doğrudan insan verisi; ancak ABD Massachusetts klinik-kohortu (1987–2003 doğumlar, 2-yaş), bugünkü formül-kompozisyonu + bugünkü emzirme-sürelerine genelleme sınırlı; başlatma-ikilisi doz-taşımaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Discussion tam-metinden: "exposures to cesarean delivery, smoking during pregnancy, and GDM (at age 5 only) increased children's risk for obesity, while breastfeeding was protective; however, these associations attenuated and were no longer significant in within-family analyses" + "unmeasured genetic, environmental, and familial factors are likely confounding these relationships in observational studies" + "preventing childhood obesity may not be one of them [reasons to breastfeed]" (Discussion paragraf 1, tam-metin).
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazarlar FE-null'u "güç-kaybı da olabilir" uyarısıyla birlikte sunuyor (Discussion: "null findings ... may be a result of insufficient discordant siblings rather than true null"); bu kayıt nokta-çöküşü (%83 sinyal-kaybı) + SES-patterning'i birlikte okuyarak konfounding-yorumunu güçlendiriyor, ama CI-genişliğini zayıflıkta tutuyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** eksklüzivite/süre YOK (VA-164'ün en kritik açığı — başlatma-ikilisi doz-testine izin vermez); self-report sigara (underreport, yazarlar not ediyor); non-biyolojik kardeş karışımı olası (aile-ID ile kurulmuş, genetik paylaşım kısmi — yazarlar kabul ediyor); tek-pencere 2 yaş (erken-pencere, uzun-dönem adipositeye genelleme yok).
- **İstatistik sorunlar:** obezite-FE'de %89.5 örneklem-daralması (21,455→2,260) → CI geniş (0.72–1.32), güç-kaybı gerçek; çoklu-maruziyet (4 risk faktörü × 2 sonlanım × 3 model) düzeltmesiz; sibling-GEE vs FE kovaryat-seti birebir aynı değil (ırk düşürüldü, kardeş-sırası eklendi).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH NIDDK P30 DK092924 + K24 DK105989 (federal); sanayi fonu yok; COI beyanı makalede yok.
- **Tekrarlanabilirlik (K10):** yön-tutarlı tekrarlar: Evenhouse 2005 (PMID 16336548, between→within tersi), Colen 2014 (PMID 24698713, %66 atenüasyon), PROBIT RCT-null (PMID 23483175) — üçü de VA-164 kayıtlı; bu kayıt dördüncü bağımsız sibling-null (CENTURY-klinik-ölçüm avantajıyla).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial null — tek-başına pozitif iddia üretmez; hüküm ana oturumun).
- **Bu çalışmanın zayıflattığı iddia(lar):** "Emzirme başlatma çocukluk obezitesine karşı doz-bağımsız koruyucudur; başlatmayanlarda BMI z ve obezite belirgin yüksektir" iddiası — between OR 0.80/BMI z −0.06'nın within-FE'de OR 0.97/BMI z −0.04 ns'e sönmesi + Tablo 2 SES-gradyanları (eğitimde +36.5 puan emzirme / −8.7 puan obezite ters-eşleşmesi) bu iddiayı zayıflatır. [K5-adversarial: bu "zayıflatma", H20-sürücü-değil hükmü için LEHTE aleyhte-veridir — alan boş bırakılmadı.]
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Nelson et al. Add Health within-family düzeltmesi (Hawkins Ref 21–22 dizisi); Albers et al. 2018 Obes Rev IPD-meta (PMID 30035359, sigara-kardeş doz-yanıtı — emzirme-karşıtı kontrast için); Hawkins Ref 29 (önceki CENTURY sezaryen within-bileşen çalışması).
- **Açtığı veri açığı:** VA-164 ana borcu aynen açık: eksklüziv-ay (exclusive-months) dozuyla sibling-FE bir arada yok (bu makale başlatma-ikilisinde kaldı); 5-yaş FE sayıları Supp Tablo S3'te kaldı (tam-sayı kaydı için S3'ün Figür-düzeyinde okunması gerekir).
