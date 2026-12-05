# ÇALIŞMA KAYDI — va165-k5a Fleten 2012, pre-pregnancy BMI → çocukluk BMI: kardeş-sabit-etkide sönüm (Norveç sibling-null) [TASLAK]

> Sorgu damgası: 2026-11-04 · Europe PMC REST + web: TITLE_ABS:("maternal obesity" OR "pre-pregnancy BMI") AND TITLE_ABS:(offspring) AND TITLE_ABS:(null OR "no association" OR sibling)
> DURUM: Europe PMC + web erişimi bu oturumda BAŞARISIZ (DNS çözümlemesi yok — `curl.exe https://www.ebi.ac.uk/` → "Could not resolve host"; webfetch/websearch transport error). PMID/DOI AŞAĞIDA DOĞRULANMADI — teyit gerekli. Tam metin okunmadı → kayıt TASLAK, iddia üretmez (K1/RULES).
> Bu kayıt, va165 Bond 2026 (PMID 42335027) tartışmasında atıflanan maternal-paternal/kardeş-literatür zincirinden seçildi; PMID 42335027 / 42116159 / 38872055 ile çakışmaz.

---

## KÜNYE
- **Başlık:** Effect of maternal pre-pregnancy BMI on offspring BMI in childhood: population based retrospective sibling cohort (başlık yaklaşık — tam-metin teyidi gerekli)
- **Yazarlar / yıl / dergi:** Fleten C, Nystad W, Stigum H, Skjærven R, Lawlor DA, Davey Smith G, Næss Ø / 2012 (yıl teyit gerekli) / International Journal of Epidemiology (dergi teyit gerekli)
- **DOI / PMID:** DOI doğrulanamadı / PMID doğrulanamadı (Europe PMC erişilemedi 2026-11-04 — ADAY aralık yazar-atıflarından çıkarılacak; Bond 2026 ref-listesiyle çaprazla)
- **Tam metne erişildi mi:** hayır → yalnızca abstract/hafıza → kayıt **taslak**, iddia üretmez
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va165-k5a (counter-evidence alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — popülasyon-kardeş kohortu + anne-içi sabit-etki (within-sibling) karşılaştırması · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = maternal pre-pregnancy BMI (sürekli, kg/m²) ; insanda ölçülen aralık = aynı (Norveç doğum-kayıt aralığı) ; oran = ~1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (fenotip: çocukluk BMI) + L9 (gelişimsel pencere: prekonsepsiyon → çocukluk)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar; aday H21)
- **Rakip model bağlantısı:** M-DEV (test edilen: prekonsepsiyon maternal adiposite → yavru adiposite programlaması) + M-OBS (yöntem: kardeş-sabit-etki ile ailesel-karıştırma kontrolü)

## TASARIM
- **Model sistemi:** insan popülasyonu; Norveç doğum-kayıt bağlantılı retrospektif kardeş kohortu (aynı-anneden ≥2 doğum)
- **n:** toplam onbinler mertebesi (kesin n teyit gerekli — tam-metin Fig 1 akışından alınacak) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet prekonsepsiyon → sonlanım çocukluk BMI (yaş teyit gerekli, örn. okul-ölçümü)
- **Maruziyet / müdahale:** maternal pre-pregnancy BMI (kayıt/ölçüm); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kardeş-içi karşılaştırma = AÇIK kontrol (aynı-anne, farklı-gebelik BMI'si); diyet kontrolü yok
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** yavru çocukluk BMI (sürekli; z veya kg/m² — teyit gerekli)
- **Ölçüm yöntemi:** kayıt antropometrisi (teyit gerekli)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel-kayıt; K9 ön-kayıt yok (teyit gerekli); between- vs within-anne tahminleri + kovaryat-merdiveni

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan kardeş-kohortu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Kademe tanımı (bu kayıt):** ham = kardeş-kohortu ham between-anne eğimi; kademe-2 = BMI+SES-kovaryat ayarlı between-anne; kademe-3 = kardeş-sabit-etki (within-anne, paylaşılan-ailesel karıştırıcı kontrolü). AŞAĞIDAKİ SAYILAR HAFIZADAN YAKLAŞIK — Fig/Tab teyidi gerekli, TASLAK.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Between-anne: maternal pre-pregnancy BMI → yavru BMI (ham, TEYİT GEREKLİ) | — | pozitif eğim (~+0.2–0.3 BMI-birimi / maternal-BMI-birimi mertebesi) | — | — | — | Tablo (teyit gerekli) |
| Between-anne: kovaryat-ayarlı (BMI+SES-merdiveni, TEYİT GEREKLİ) | — | hâlâ pozitif ama küçülmüş | — | — | — | Tablo (teyit gerekli) |
| **Within-kardeş sabit-etki (kademe-3, TEYİT GEREKLİ)** | **kardeş ref** | **~0'a sönmüş eğim (CI null'u kapsar)** | — | — | **null (teyit gerekli)** | **Tablo/Fig (teyit gerekli)** |

- **Dağılım ölçüsü:** lineer beta %95 CI (teyit gerekli)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) teyit gerekli — tam-metin Tablo 1'den alınacak
- **Doz–yanıt (K4):** sürekli maternal-BMI; between'de monoton-pozitif → within'de DÜZ (teyit gerekli)
- **Zaman seyri:** tek-sonlanım (çocukluk; teyit gerekli)
- **Etki büyüklüğü (standardize):** between-küçük-pozitif → within-null (teyit gerekli)
- **Dropout / kayıp veri:** teyit gerekli (Fig 1 akışı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (tam-metin kapalı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (ÖN-YORUM, teyitsiz):** Between-anne ilişkisi within-kardeş kontrolünde sönüyorsa sinyal paylaşılan-ailesel (genetik + ev-çevresi) karıştırıcıya indirgenir; intrauterin-nedensel okuma zayıflar.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Teyitsiz-kayıt nedensel-null KANITLAMAZ — küçük-intrauterin-etki, ölçüm-hatası-sönümü (within-tahminlerde attenuation bias) ve güç-kaybı dışlanamaz; tam-metin + Fig/Tab + ham→kademe-3 merdiveni görülmeden hüküm yok.
- **Nedensellik etiketi (K6):** BELİRSİZ-TASLAK (öneri — ana oturum hükmeder) · **Gerekçe:** tam-metin kapalı; yön yalnızca literatür-hafızasından
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet sonlanımdan-önce)
- **İnsana çeviri mesafesi:** doğrudan insan; evren İskandinav-kayıt → genelleme tam-metinle değerlendirilecek

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** (tam-metin kapalı — yazar cümlesi alınmadı; Bond 2026 tartışma-atfı: kardeş-kontrolünde sönüm yönünde)
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak) · **Fark nerede:** tam-metin gerekli

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (tam-metinle doldurulacak) pre-pregnancy-BMI ölçüm-hatası within-tahmini sıfıra çeker (klasik-sınırlama); interpregnancy-aralık/GWG/SES-artık-karıştırma; tek-ülke kayıt
- **İstatistik sorunları:** within-güç-kaybı (yalnızca BMI-discordant anneler bilgi taşır); çoklu-kovaryat merdiveni teyitsiz
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** teyit gerekli
- **Tekrarlanabilirlik (K10):** bu kayıtta bağımsız-tekrar yok; Bond 2026 (PMID 42335027) + Maslin 2024 (PMID 38872055) yön-karşılaştırması ana oturumda yapılacak

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — yazılmaz)
- **Bu çalışmanın zayıflattığı iddia(lar) (EĞER doğrulanırsa):** maternal pre-pregnancy-BMI → çocukluk-BMI güçlü-intrauterin-etki iddiası: (i) between-pozitif → within-null sönüm, (ii) paternal-simetriyle aynı-yön (Lawlor/Brion serisiyle triangüle edilecek)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bond 2026 ref-listesindeki Lawlor/Brion parental-serisi; Villamor-Cnattingius interpregnancy-serisi (pozitif-kutup karşılaştırması); Tyrrell 2016 JAMA (doğum-ağırlığı-MR tamamlayıcısı)
- **Açtığı veri açığı:** ham→BMI→SES→sibling kademe-merdiveninin Fig/Tab sayıları + discordant-anne n'i + ölçüm-hatası-duyarlılığı
