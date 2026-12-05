# T412 VA-167 — FAO-arz-trendi + porsiyon-kohortu Figür düzeyi tarama

> **Tur:** T412 · **VA:** VA-167 (enerji arzı / porsiyon zaman serisi) · **Kayıt tarihi:** 2026-11-06 · **Kaydeden:** T412 işçisi
> **Kural:** Sayılar yalnızca Figür/Tablo/tam-metin-gövdeden; abstract cümlesi veri değildir. Abstract'tan sayı alınmadı.
> **Kapsam kilidi:** Bu dosya yalnızca kayıt üretir; defter/ledger, Z-skor, sentez, chunk, INDEX, peer, tuzak dosyalarına yazılmadı.
> **Yöntem:** PMC açık tam-metin Fig/Tab okuması (Vandevijvere 2015, Young & Nestle 2002, Barclay & Brand-Miller 2011) + T288 kayıtlarıyla çapraz kontrol (Bentley/Buzby/Rehkamp/Rolls/Zlatevska Fig hücreleri). Europe PMC özet taraması tamamlayıcıdır, hüküm üretmez.

---

# KAYIT 1 — FAO global arz-trendi (Vandevijvere vd. 2015, 69 ülke)

## KÜNYE
- **Başlık:** Increased food energy supply as a major driver of the obesity epidemic: a global analysis
- **Yazarlar / yıl / dergi:** Vandevijvere S, Chow CC, Hall KD, Umali E, Swinburn BA / 2015 / Bull World Health Organ 93(7):446–456
- **DOI / PMID:** 10.2471/blt.14.150565 / PMID 26170502 (PMCID PMC4490816; Europe PMC ile doğrulandı)
- **Tam metne erişildi mi:** evet (PMC4490816; Tablo 1 + Fig 1–5 + Metot tam okundu)
- **Supplement okundu mu:** hayır (ek dosya yok; Tablo 1 + Fig 1–5 kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T412

## SINIFLANDIRMA
- **D kodu:** D9 (ekolojik / zaman serisi korelasyonu; 69 ülke çift-ölçüm karşılaştırması; Z1 zamanlama için değerli, nedensellik için değil)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = kişi-başı FAO arzı (çiftlik/dağıtım kaybı düşülmüş, tabak-israfı düşülmemiş) ; insanda ölçülmüş bireysel alım aralığı ile karşılaştırma yapılamadı ; oran = hesaplanamaz
- **İlgili katman(lar):** L1 (popülasyon enerji arzı) + L10 (gıda-sistemi bağlamı)
- **İlgili hipotez kartı/kartları:** ana oturum atar (VA-167 arz kolu)
- **Rakip model bağlantısı:** M-EBM (arz-fazlası → alım-fazlası)

## TASARIM
- **Model sistemi:** insan popülasyonu; 24 yüksek + 27 orta + 18 düşük gelirli ülke; ergen/yetişkin ulusal/alt-ulusal ölçülmüş ağırlık çift-anketleri (≥4 yıl aray, 1971–2010) + FAO food-balance arz serileri + IOM gereksinim + Hall enerji-denge modeliyle gerekli-alım tahmini
- **n:** 69 ülke çifti (24'ünde >2 anket, en iyisi seçilmiş); 36 çift yalnızca doğurgan-yaş kadın; 1 çift (Suudi Arabistan) yalnızca erkek · **biyolojik replikat** n/a / teknik replikat n/a
- **Süre:** anket-arası ort. 12 yıl (aralık 4–37 yıl)
- **Maruziyet / müdahale:** yok (gözlemsel); izlenen: Δarz (kJ/gün) vs Δağırlık + model-gerekli Δalım
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ülke-içi zaman kontrolü + model-çizgisi referans (Fig 1–5 nokta-çizgi)
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** yok (K9: ikincil-veri sentezi, ön-kayıt yok; sonlanım seti analiz-sırasında genişletilmiş görünüyor)
- **Ölçüm yöntemi:** ölçülmüş ağırlık (anket raporları) + FAO kJ/gün/kapita + IOM gereksinim (HIC PAL 1.4–1.6, diğer 1.6–1.9 varsayımı) + Hall modeli (100 kJ/gün ≈ 1 kg; yarılanma ~1 yıl)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; ekolojik, ön-kayıtsız)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz. Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ortak-artış ülkeleri | — | 56/69 ülke (%81) arz↑ + ağırlık↑ | — | %81 | korelasyon overall P=0.011; HIC P<0.001; diğer gruplar n.s. | Fig 1 + sonuç metni |
| Arz-artışı model-gereğini aşanlar | model-gerekli Δalım | 45/56 ülkede Δarz > gerekli Δalım (%80) | — | %80 | — | Fig 1–5 + metin |
| Yetersiz-artış (sağ-üst ama çizgi-altı), 11 ülke | — | Benin, Şili, Dominik, Gabon, Hindistan, Endonezya, İrlanda, İtalya, Lübnan, Moritanya, Y. Zelanda | — | — | — | sonuç metni + Fig 1 |
| İkili-düşüş, 5 ülke | — | Barbados, Burkina Faso, Kazakistan (−3778 kJ/gün, −0.9 kg/4y), Nijerya, İsviçre | — | — | — | Tablo 1 + metin |
| Uyumsuz-a (arz↓ + ağırlık↑), 5 ülke | — | Eritre −63; İzlanda −343; Malezya −481; Türkiye −602; Özbekistan −2615 kJ/gün | −63…−2615 kJ/gün | — | — | Tablo 1 + Fig 1 sol-üst + metin |
| Uyumsuz-b (arz↑ + ağırlık↓), 3 ülke | — | İran −5 g; G. Afrika −100 g; Ruanda −800 g (+674 kJ/gün arz) | — | — | — | Tablo 1 + metin |
| ABD (örnek satır) | 1972: 12.770 kJ/gün | 2004: +3.213 kJ/gün artış | +3.213 kJ/gün (~+767 kcal) | — | — | Tablo 1 |
| Türkiye (örnek satır) | 1993: 15.531 kJ/gün | 2003: −602 kJ/gün | −602 kJ/gün (~−144 kcal) | — | — | Tablo 1 |
| Kazakistan (örnek satır) | 1995: 13.117 kJ/gün | 1999: −3.778 kJ/gün, −0.9 kg/4y | −3.778 kJ/gün | — | — | Tablo 1 + metin |
| Bazda gereksinim-üstü arz | — | 52 ülkede arz > gereksinim; 37 ülkede >2.000 kJ/gün fazla | — | — | — | Tablo 1 son sütun + metin |
| İlk-anket fazlalığı (örnek) | Türkiye 7.251; ABD 2.979; Avustralya 2.987 kJ/gün | — | — | — | — | Tablo 1 "Excess" sütunu |

- **Dağılım ölçüsü:** ülke-noktası (SEM/SD yok; Tablo 1 noktasal arz + ağırlık-çifti)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Tablo 1 ilk-anket arzı (kJ/gün) + "fazla" sütunu mutlak kaydedildi; yalnızca % değişim kullanılmadı
- **Doz–yanıt (K4):** doz seviyesi yok (gözlemsel); Fig 1'de Δarz–Δağırlık monoton-eğimli saçılım (anlamlı korelasyon)
- **Zaman seyri:** ülke-bağımlı 4–37 yıl pencereler; kırılma-yılı analizi YOK (iki-nokta karşılaştırma — joinpoint değil)
- **Etki büyüklüğü (standardize):** n/a (ekolojik)
- **Dropout / kayıp veri:** 83→69 ülke (8 kısa-aralık + 8 temsil-uyumsuz + 3 FAO-yok dışlandı); 13 ülkede boy komşu-ülke ikamesi; 36 çift yalnızca kadın (temsil yarımlığı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2–5 gelir-grubu panelleri sayısal tablo değil; Fig 1 model-noktası çizgisi metinle uyumlu

### O5 — İsraf-düzeltmesi (brüt-vs-net; bu kaydın tamamlayıcısı)
Bu makale yalnızca brüt FAO arzı raporlar (tabak-israfı düşülmemiş). Net-vekil için tamamlayıcı gri-literatür (tam-metin Fig/Tab'dan, abstract dışı):
| Grup | 2010 değeri | Kaynak |
|---|---|---|
| Toplam arz, perakende düzeyi | 430 mlr lbs | Buzby EIB-121 rapor özeti |
| Toplam kayıp (perakende+tüketici) | 133 mlr lbs (%31); perakende 43.0 + tüketici 89.9 | Buzby + LAFA dok. 2010 tablosu |
| Kayıp kalorisi | 141 trilyon kcal/yıl = 1.249 kcal/kişi/gün | Buzby rapor özeti (ilk-kez tahmini) |
| En yüksek kayıp-oranlı gruplar | ilave şeker %41; ilave yağ %38 (2010 tablosu) | LAFA dok. 2010 tablosu |
| 2014 grup-kcal (kayıp-düzeltmeli) | tahıl 525; et+yumurta+kuruyemiş 513; ilave yağ 562 (2010); şeker 366; süt 213; meyve+sebze 211 kcal/kişi/gün | Bentley EIB-166 Fig 2 |
| 2000→2010 net toplam | 2.545→2.481 kcal/kişi/gün (−64, −%2); yağ +38, et −22, tahıl −15 | Rehkamp 2016 metni |
| Yöntem-kırılma notları | 2000 yağ-bazı raporlayan-artışı (yukarı sıçrama); 2010-sonrası un/tahıl pirinç-dışı; 2007–2010 shrink-geriye-interpolasyonu | Bentley/Rehkamp veri-notları |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 69 ülkede birlikte-artış baskın (56/69, %81) ve HIC'de anlamlı (P<0.001); 45/56'da Δarz model-gerekli Δalımın üstünde → arz-fazlası ağırlık-artışını niceliksel taşıyabilir (Fig 1–5 + Tablo 1).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** kırılma-ÖNCELİĞİ göstermez (iki-nokta; hangi eğrinin önce kırıldığı bilinemez); bireysel nedensellik kurmaz (ekolojik, aktivite/israf/demografi karıştırıcılı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** D9 ekolojik; karşı-olgusal tanımlama, kontrol grubu ve bireysel maruziyet yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — ayrıştırılmamış · ulusal arz serisi antropometriden bağımsız ölçülür (aynı-yıl bireysel ters-yol yok); ama uzun-vadede talep→arz + aktivite-düşüşü yolları açık → nedensel okuma yapılamaz.
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon verisi; model-fizyoloji varsayımı endüstriyel-ülke kalibrasyonlu (gelişmekte-olan için belirsiz — yazar beyanı); brüt-seri kullanan her analiz 2010-kesitinde ~1.250 kcal yukarı-yanlı okunur.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "increases in food energy supply are sufficient to explain increases in average population body weight, especially in high-income countries."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** 45/56 yeterlilik + HIC anlamlılığı iddiayı taşır; ama 8 uyumsuz + 11 yetersiz ülke + aktivite-karıştırıcı kabulü "sufficient" dilini aşındırır (yazarlar RCT-olmazlığını kendileri not eder).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** iki-nokta tasarım (kırılma-tarihi yok); 36/69 çift yalnızca kadın; boy-verisi 13 ülkede komşu-ülke ikamesi; PAL varsayımı (HIC 1.4–1.6, diğer 1.6–1.9); FAO tabak-israfı + geçimlik-tarımı içermez; brüt-seri net-alım değildir (O5'te düzeltildi).
- **İstatistik sorunları:** gelir-grubu alt-analizlerinde güç düşüklüğü (HIC-dışı n.s.); çoklu-seri ön-kayıtsız (K9).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** tam-metinde COI cümlesi bulunamadı.
- **Tekrarlanabilirlik (K10):** aynı 69-ülke setinin bağımsız tekrarı yok (bu kayıtta aranmadı).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** ana oturum atar (iddia-defterine yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "arz-artışı gereksiz/önemsiz" okumasını zayıflatır (56/69 + 45/56 Fig 1); evrensellik okumasını zayıflatır (8/69 + 11 yetersiz — aşağıda aleyhte)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hall enerji-denge modeli (ref 9); Silventoinen WHO-MONICA (PMID 15007395); Putnam ERS bülten 965 (+500 kcal kaynağı)
- **Açtığı veri açığı:** ülke-serilerinde joinpoint kırılma-yılı karşılaştırması (arz-kırılma vs obezite-kırılma)

---

# KAYIT 2 — Porsiyon-kohortu (Young & Nestle 2002 pazar-arşivi + Rolls 2002/2007 RKÇ + Zlatevska 2014 meta)

## KÜNYE
- **Başlık:** The contribution of expanding portion sizes to the US obesity epidemic / Portion size of food affects energy intake in normal-weight and overweight men and women / The effect of large portion sizes on energy intake is sustained for 11 days / Sizing up the effect of portion size on consumption: a meta-analytic review
- **Yazarlar / yıl / dergi:** Young LR, Nestle M / 2002 / Am J Public Health 92(2):246–249 · Rolls BJ, Morris EL, Roe LS / 2002 / Am J Clin Nutr 76(6):1207–1213 · Rolls BJ, Roe LS, Meengs JS / 2007 / Obesity 15(6):1535–1543 · Zlatevska N, Dubelaar C, Holden SS / 2014 / J Marketing 78(3):140–154
- **DOI / PMID:** 10.2105/ajph.92.2.246 / PMID 11818300 (PMCID PMC1447051) · 10.1093/ajcn/76.6.1207 / PMID 12450884 · 10.1038/oby.2007.182 / PMID 17557991 · 10.1509/jm.12.0303 / PMID yok (pazarlama dergisi)
- **Tam metne erişildi mi:** evet (Young PMC1447051 Fig 1–2 + gövde; Rolls 2002 Fig 1 + Tablo 2 + metin; Rolls 2007 Fig 1–2 + metin; Zlatevska yayıncı Fig 2 + Tablo 2 kısmi)
- **Supplement okundu mu:** hayır (dönem makaleleri, supplement yok; Fig + sonuç metni kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T412

## SINIFLANDIRMA
- **D kodu:** D1 (Rolls RKÇ'ler: insan randomize çapraz) + D1-sent (Zlatevska deneysel sentez) + D9 (Young pazar-arşivi ekolojik zamanlama; nedensellik için değil) — bu kayıtta birlikte tutuldu, ayrıştırıldı
- **E kodu:** E1 (Rolls: 500→1000 g 2-kat aynı-yemek ve %150 menü-skalası; gözlenen ticari aralık içi) · E2 (Zlatevska medyan 2-kat; üst-kuyrukta eğrisellik notuyla) · E4 (Young: pazar porsiyon ağırlığı; bireysel öğün-eşleştirmesi yok) · **Gerekçe:** dozlar yukarıda; insanda ölçülen aralık = tek-öğün makarna / günlük menü / ticari supersize aralığı
- **İlgili katman(lar):** L1 (öğün/günlük EI) + L10 (gıda çevresi: porsiyon normu)
- **İlgili hipotez kartı/kartları:** ana oturum atar (VA-167 porsiyon kolu)
- **Rakip model bağlantısı:** M-EBM (pasif aşırı-tüketim) destekler; M-CIM'e nötr

## TASARIM
- **Model sistemi:** (a) ABD pazarı hazır-gıda örnekleri (paket-etiket + üretici + ≥2 tartım, kalibreli terazi; tarihsel boyutlar üretici/trade-yayın/menü/yemek-kitabı arşivinden; n=181 tarihli ürün) + (b) insan RKÇ: Rolls 2002 n=51 (26E/25K, 21–30 yaş, 4 test günü ≥1 hf arayla) + Rolls 2007 n=23 (13E/10K, 20–40 yaş, 2×11 gün arada 2 hf yıkama, tüm yiyecek sağlanan) + (c) sentez: 52 makale→104 porsiyon çalışması (gerçek-tüketim k=88)
- **n:** toplam Young ≥2 tartım/ürün + 181 tarihli giriş; Rolls 2002: 59→51 (%13.6 dropout); Rolls 2007: 23 tamamlayan; Zlatevska: k=88 gerçek-tüketim · **biyolojik replikat** 51 / 23 / k=88 / teknik replikat ≥2 tartım (Young)
- **Süre:** Young ~1950'ler–2001 (kırılma-analizi 1970–1999 Fig 2); Rolls 2002 tek-öğün/gün; Rolls 2007 11-gün dönemler; Zlatevska birincil-süreler karışık (dakika–gün)
- **Maruziyet / müdahale:** (a) yok (gözlemsel porsiyon ağırlığı) + (b) makarna-peynir antre 500/625/750/1000 g ad-libitum (ED 1.63 kcal/g sabit; su+havuç+çikolata sabit) + %50 menü-skalası (aynı menü, miktar skalası) + (c) porsiyon/kap manipülasyonu sentezi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** USDA piramit + FDA etiket standartları (Young); 500 g koşulu / standart-porsiyon dönemi (Rolls iç-kontrol, çapraz); her birincilin küçük-porsiyon kolu (Zlatevska)
- **Randomizasyon:** Young yok; Rolls var (koşul/dönem sırası dengeli) · **Körleme:** katılımcı yok (porsiyon görünür) / uygulayıcı-analiz belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** öğünlük antre EI (kJ) + günlük EI (kcal/gün) + 11-gün eğimi + tüketim (gram/kcal; sentez)
- **Ölçüm yöntemi:** Sysco dijital porsiyon terazisi + etiket/üretici doğrulaması (Young); tartı (±0.1 g) + enerji hesabı (Rolls); birincil tartım/bildirim karması + Cohen d + log-oran elastikiyeti (Zlatevska)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — dönem öncesi, registry yok; sonlanım kayması bulgusu yok; Zlatevska'da huni-asimetrisi doz-karışımına bağlanmış)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Porsiyon-USDA farkı (güncel pazar) | USDA standart porsiyon | kurabiye +%700; makarna +%480; muffin +%333; biftek +%224; bagel +%195 | — | +%195…+%700 | n/a | Young Fig 1 |
| Tarihsel büyüme (patates/hamburger/soda) | ilk piyasaya çıkış boyu | güncel boy 2–5 kat | — | +%100…+%400 | n/a | Young sonuç metni §3 |
| Yeni-büyük porsiyon girişleri (n=181), 1970–1999 | 1970'ler: büyüme başladı | 1980'ler: keskin artış; 1990'lar: sürüyor | — | — | n/a | Young Fig 2 |
| ABD diyet alımı, 1977–78 → 1994–96 | baz anket | +200 kcal/gün/kişi | +200 kcal/gün | — | n/a (anket) | Young giriş metni (ref 6–7) |
| ABD gıda-arz enerjisi, 1970'ler → 1990'lar | 1970'ler baz (ERS) | +500 kcal/gün/kişi | +500 kcal/gün | — | n/a | Young giriş metni (ref 8) |
| Rolls 2002 antre EI, 500 g vs 1000 g | 2286 ± 103 kJ (SEM) | 2962 ± 181 kJ (SEM) | +676 kJ ≈ **+161 kcal** | +%30 | p<0.0001 (koşul ana etkisi) | Fig 1 + sonuç metni |
| Rolls 2002 antre ağırlık | 335 ± 15 g | 434 ± 26 g | +99 g | +%30 | p<0.05 ikili | Fig 1 |
| Rolls 2002 ara koşullar (625/750 g) EI | — | 2553 ± 126 / 2728 ± 149 kJ | +267 / +442 kJ (~+64 / +106 kcal) | +%12 / +%19 | 625–750 farkı p=0.097 (tek anlamsız ikili) | sonuç metni |
| Rolls 2002 tabak-temizleyenler hariç | — | — | +536 kJ ≈ **+128 kcal** | +%27 | p<0.0001 (etki sürer) | sonuç metni |
| Rolls 2002 tüketilen oran | %67 (500 g) | %43 (1000 g) | −24 puan | — | p<0.05 | sonuç metni |
| Rolls 2002 tokluk/açlık VAS | koşullarda sistematik fark yok | — | 0 | 0 | n.s. (Tablo 2) | Tablo 2 |
| Rolls 2007 günlük EI artışı (11-gün ort.) | baz dönem | büyük-porsiyon dönemi | **+423 ± 27 kcal/gün** (SEM) | K +%25 / E +%14 | p<0.0001 | Fig 1 + sonuç metni |
| Rolls 2007 11-gün kümülatif fark | — | — | **+4636 ± 532 kcal** | — | eğim farkı p=0.23 (azalma yok) | Fig 2 + metin |
| Rolls 2007 günlük eğim (baz / büyük) | −2.5 ± 7.2 kcal/gün | −13.5 ± 8.9 kcal/gün | eğim farkı −10.4 ± 8.7 | — | %95 CI −27.4…+6.7 (n.s.) | sonuç metni |
| Zlatevska gerçek tüketim (standart meta) | küçük porsiyon | büyük porsiyon | d=**0.45** (k=88) | — | heterojenlik I²=%65 | Fig 2 |
| Zlatevska elastikiyet (2 katına) | S (baz) | 2S | B=**0.35** | **+%35 tüketim** | t=3.33, p<0.01, R²=0.89 | elastikiyet modeli |
| Zlatevska eğrisellik + moderatör | küçük 2-katlamalar | aşırı-büyük 2-katlamalar | azalan getiri | — | kuadratik terim anlamlı; çocuk/kadın/BMI>25/aperatif-dışı/yüksek-dikkat daha küçük B (Tablo 2 p<0.05) | genişletilmiş analiz + Tablo 2 |

- **Dağılım ölçüsü:** SEM (Rolls Fig/metni; örn. 500 g SD ≈ 103×√51 ≈ 736 kJ) + %95 GA (Zlatevska Fig 2); Young betimsel (dağılım yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz öğün EI ≈ 2286 kJ (~546 kcal), antre ED 6.8 kJ/g (1.63 kcal/g) sabit; baz günlük EI cinsiyete göre farklı (aynı +423 kcal'in karşılığı); Zlatevska'da mutlak baz verilmez (göreli %35; dış çapa Hollands 215–279 kcal/gün)
- **Doz–yanıt (K4):** Rolls 2002: 4 doz monotonik artan (625–750 platosu hariç tüm ikililer anlamlı); Rolls 2007 + 2006-öncülü birlikte %100/%150/%200 monotonik; Zlatevska: sürekli doz regresyonu monotonik ama içbükey (üstte doygunluk)
- **Zaman seyri:** tek-öğün (Rolls 2002; erkek süre 12→15 dk p<0.003, kadın sabit ~11.5 dk) → 11-gün eğim-sıfır sönümsüzlük (Rolls 2007); Young kırılması 1970'ler-başlangıç / 1980'ler-keskin
- **Etki büyüklüğü (standardize):** Rolls 2002 ~+161/176 ≈ d 0.9 (kaba, koşul-içi); Rolls 2007 +423/130 ≈ d 3.3 (koşul-içi, küçük-n uyarısıyla); Zlatevska d=0.45 (orta)
- **Dropout / kayıp veri:** Rolls 2002: 59→51 (%13.6; tat-beğenmeme 5 + program 2 + hastalık 1; ITT yok); Rolls 2007: dropout bildirimi yok (23 tamamlayan); Zlatevska: 211'den 17'si etki-büyüklüğü hesaplanamadığı için dışlandı
- **ED-eşitliği / süre-katmanı / kompanzasyon:** Rolls 2002+2007 EVET (ED sabit) · tek-öğün + günlük/çok-günlük · kompanzasyon YOK (Rolls 2007 öğün-arası ve gün-arası telafi bulgusu sıfır; VAS farkı yok); Zlatevska KARIŞIK (ED-ayrımı yok) · sentez (tek-öğün ağırlıklı)
- **Raporlanan ama yalnızca figürden okunabilen veriler:** Young Fig 1 % fark barları + Fig 2 giriş-sayımı (yıllık tablo verilmedi); Rolls Fig 1 SEM barları + Fig 1-2 günlük/kümülatif bantlar metinle uyumlu; Zlatevska Fig 2 GA barları + Tablo 2 etkileşim katsayıları

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** ED sabitken porsiyonu 2 katına çıkarmak tek öğünde ~+161 kcal artırıyor (doz-yanıtlı, servis-yönteminden bağımsız); %50 artış günlük +423 kcal yükseltir ve 11 gün telafi edilmeden sürer (kümülatif +4636 kcal); meta-düzeyde 2 katına +%35 tüketim (d=0.45, üstte doygunluk). ABD'de porsiyon-kırılma takvimi (1970'ler/1980'ler) obezite-kırılması (1976–1980) ve arz/alım-kırılmasıyla (+500 arz / +200 alım) aynı pencerede çakışır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** tek-öğün/günlük EI fazlası = ağırlık-artışı demek değildir (Rolls'larda ağırlık sonlanımı yok, harcama ölçülmedi); eşzamanlılık = öncelik/nedensellik değildir (Young ekolojik); %35 her bağlamda sabit değildir (çocuk/kadın/BMI>25 daha zayıf).
- **Nedensellik etiketi (K6):** YETERLİ (Rolls RKÇ porsiyon→EI; randomize + doz-yanıt + sıfır-eğim sürdürülebilirlik) · Young kolu KORELE (ekolojik eşzamanlılık) · Zlatevska KATKILI (deneysel-ağırlıklı sentez, ED/ortam karışımlı)
- **Ters nedensellik kontrolü (K7):** Rolls'ta kısmen ayrıştırıcı (servis-kabı koşulu + dönem-sırası çaprazlama + gün-eğimi "çok yiyenler çok alır" açıklamasını zayıflatır); serbest-yaşam öz-seçimi dışlanamaz; Young'da ayrıştırıcı veri YOK (talep↔arz çift-yönlü).
- **İnsana çeviri mesafesi:** laboratuvar tek-yemek + yarı-kapalı sağlanan-menü (gerçek-dünya fiyat/erişim/seçim yok); ticari supersize aralığına doğrudan uygulanır; serbest-yaşam uzun-dönem ağırlık köprüsü bu kayıtta yok (11-gün max).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Young: "Marketplace food portions have increased … parallel with increasing body weights." (nedensel dil yok, iki-yönlü uyarı var); Rolls 2002: "Porsiyon, obezite önlemede ele alınması gereken değiştirilebilir bir EI belirleyicisidir."; Rolls 2007: "Büyük porsiyonlar aşırı tüketime ve fazla kiloya katkıda bulunur."; Zlatevska: "Supersize satışı ve tüketimi artırır; aşırıda etki azalır."
- **Veriyle uyumlu mu:** Young evet (eşzamanlılık Fig 2 + arz/alım sayılarıyla uyumlu); Rolls 2002/2007 kısmen (EI fazlası gösterildi, ağırlık-artışı bu çalışmalarda ölçülmedi — yazarlar uzun-süre çalışması gerektiğini not eder); Zlatevska evet (eğrisellik + moderatör sınırları veriyle birlikte raporlanmış).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** körleme yok; tek-yemek tipi (makarna) + sabit yan-ürünler (Rolls 2002); n=23 küçük + tüm-yiyecek sağlanması gerçek-dünya seçimini kaldırır (Rolls 2007); Young arşiv-tabanlı tarihlendirme (seçim/hatırlama yanlılığı) + aktivite ölçülmemiş; Zlatevska ED/kap/fiyat karıştırıcıları + tüketim ölçüsü heterojenliği.
- **İstatistik sorunları:** çoklu ikili karşılaştırma düzeltmesi belirtilmemiş (Rolls); kategori-alt-grup düzeltmesiz (Rolls 2007); Zlatevska I²=%65 heterojenlik + huni-asimetrisi; Young'da test/CI yok (Fig 2 normalizasyonsuz ham giriş-sayımı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Young NYU burs/dekanlık hibesi (beyanlı); Rolls/Zlatevska beyanı bulunamadı-okunmadı.
- **Tekrarlanabilirlik (K10):** var — Rolls 2006 2-gün (PMID 16567150: +%50→K+335/E+504, +%100→K+530/E+812 kcal/gün, gün1=gün2) + Hollands 2015 Cochrane bağımsız tekrarı aynı yönde (215–279 kcal/gün atfedilebilir fark).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** ana oturum atar (iddia-defterine yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "katılımcı tabağındakini kendi alsa porsiyon etkisi kaybolur" + "vücut 1–2 günde porsiyon fazlasını telafi eder" (Rolls 2002 servis-kabı × porsiyon etkileşimsizliği + Rolls 2007 sıfır-eğim ile zayıflar); "porsiyon etkisi tam-orantılıdır (%100)" (Zlatevska %35 + eğrisellik ile zayıflar)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Kral vd. 2004 ED×porsiyon etkileşimi (PMID 15159224); Hollands vd. 2015 Cochrane (PMID 25914963); Young tez 2000 (yöntem detayı); Harnack vd. 2000 temporal-trends
- **Açtığı veri açığı:** serbest-yaşam uzun-dönem ağırlık sonlanımı + ED-ayarlı elastikiyet + fiyat/ambalaj karıştırıcıları

---

# KAYIT 3 — Aleyhte + israf tamamlayıcı (Barclay & Brand-Miller 2011 Avustralya paradoksu)

## KÜNYE
- **Başlık:** The Australian Paradox: a substantial decline in sugars intake over the same timeframe that overweight and obesity have increased
- **Yazarlar / yıl / dergi:** Barclay AW, Brand-Miller J / 2011 / Nutrients 3(4):491–504
- **DOI / PMID:** 10.3390/nu3040491 / PMID 22254107 (PMCID PMC3257688; düzeltme notları PMC'de kayıtlı — 2011 düzeltmesi + 2014 corrigendum içerikleri bu kayda okunmadı, sayılara etkisi bilinmiyor)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin; Fig 1–7 + §3 sayıları)
- **Supplement okundu mu:** hayır (düzeltme ekleri okunmadı; Fig 1–7 + metin kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T412

## SINIFLANDIRMA
- **D kodu:** D9 (ekolojik / zaman serisi korelasyonu — Z1 zamanlama sorusu için değerli, nedensellik için değil)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = kişi-başı görünür şeker arzı (FAO food balance + ABS + endüstri satış verisi); insanda ölçülmüş bireysel alım aralığı ile karşılaştırma yapılamadı (tabak-israfı, ithal işlenmiş gıda kör noktaları) ; oran = hesaplanamaz
- **İlgili katman(lar):** L1 (popülasyon enerji arzı → alım tarafı) + L10 (gıda çevresi/arz bağlamı)
- **İlgili hipotez kartı/kartları:** ana oturum atar (VA-167 K5b aleyhte kolu)
- **Rakip model bağlantısı:** M-EBM'in şeker-arz kolunu zayıflatır (arz ↓ iken obezite ↑); toplam-enerji/yağ-arz koluna nötr

## TASARIM
- **Model sistemi:** insan popülasyonu, ekolojik zaman serisi; Avustralya (birincil) + karşılaştırma UK + USA; yetişkin + çocuk
- **n:** ülke-düzeyi seriler (FAO 1980–2003; obezite serileri 1980–2008 arası anketler; içecek satış 1994–2006; çocuk alım 1983/1985–1995–2007); bireysel n/a · **biyolojik replikat** n/a / teknik replikat n/a
- **Süre:** 1980–2003 (FAO arz) + 1980–2008 (obezite prevalansı)
- **Maruziyet / müdahale:** yok (gözlemsel); izlenen: kişi-başı rafine sükroz + toplam nutritif tatlandırıcı arzı, şekerli içecek satışları
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ülke-içi zaman kontrolü + UK/USA dış karşılaştırma (randomize değil)
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** yok (K9: ekolojik tarama, ön-kayıt yok; çok sayıda alt-seri — Fig 1–7)
- **Ölçüm yöntemi:** FAO apparent consumption (kg/kapita/yıl) + AIHW Risk Factor serileri + NNS + NHS (BMI ≥30 yetişkin; çocuk ≥95. persentil) + AC Nielsen tarama + içecek endüstrisi satış hacmi
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; ekolojik, sonlanım seti analiz-sırasında genişletilmiş görünüyor)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Avustralya obezite prevalansı, 1980 → 2007-08 | 1980 baz seri (Fig 1A-B) | yetişkin %62 fazla-kilolu/obez (15 milyon); çocuk %23 (5 milyon) | ~3 kat artış | ~+%200 | CI/p raporlanmamış (ekolojik) | Fig 1A-B + §3.1 metni |
| Rafine sükroz arzı (kg/kapita/yıl), 1980 → 2003 — AUS | 1980 baz (Fig 2A) | −11 kg | −11 kg | −%23 | n/a | Fig 2A + §3.2 metni |
| Rafine sükroz arzı — UK / USA | 1980 baz (Fig 2B-C) | UK −4 kg / USA −7 kg | — | −%10 / −%20 | n/a | Fig 2B-C + §3.2 metni |
| Toplam nutritif tatlandırıcı — AUS / UK / USA | 1980 baz | AUS −9 kg (−25 g/gün); UK −2 kg (−6 g/gün); USA +13 kg (+37 g/gün, HFCS +22 kg/+%138) | — | −%16 / −%5 / +%23 | n/a | Fig 2 + §3.2 metni |
| Şekerli içecek satış (L/kapita), 2002 → 2006 AUS | 2002 baz | −64 milyon L (toplam); 129→125 mL/gün/kişi (2004→2006; 1994: 96) | −64 ML | ~−%10 (içecek payı) | n/a | Fig 5A-B + §3.3 metni |
| Gazlı içecekten gelen şeker, 2002 → 2006 | 2002 baz | −12.402 ton (~600 g/kişi/yıl) | −12.402 ton | — | n/a | Fig 6 + §3.3 metni |
| Diyet/düşük-joule içecek, 1994 → 2006 | 41 mL/gün/kişi | 82 mL/gün/kişi (1997–2006 +%34) | +41 mL/gün | ~2 kat | n/a | §3.3 metni |
| Çocuk şekerli-içecek tüketici % + ort. alım, 1995 → 2007 | 1995 baz (Fig 7) | 16–18y: −%33 (278 g); 2–3y: −%55 (26 g); tüm yaşlarda düşüş (8–11y medyan hariç sabit) | yaşa göre −%6…−%55 | — | n/a | Fig 7A-C + §3.4 metni |
| Yetişkin toplam-şeker alımı, 1983 → 1995 | 1983 baz (Fig 3) | erkek +%12 (129 g); kadın +%6 (94 g) | — | +%12 / +%6 | n/a | Fig 3 + §3.2 metni |
| Vandevijvere uyumsuz-a tamamlayıcı (aynı Fig ailesi) | — | Türkiye −602; Malezya −481; İzlanda −343; Eritre −63; Özbekistan −2615 kJ/gün ∥ ağırlık↑ | — | — | — | Vandevijvere Tablo 1 + Fig 1 sol-üst |

- **Dağılım ölçüsü:** belirtilmemiş (ekolojik seri noktaları; SEM/SD yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 1980 baz yılları Fig 2'de seri-başı; mutlak ölçek kg/kapita/yıl + mL/gün/kişi olarak raporlu
- **Doz–yanıt (K4):** doz seviyesi yok (gözlemsel); yön ters (arz ↓, obezite ↑) — 23-yıllık ters-yön ayrışma
- **Zaman seyri:** arz düşüşü 1980–2003 monoton; obezite artışı aynı pencerede monoton → 23-yıllık ayrışma
- **Etki büyüklüğü (standardize):** n/a (ekolojik)
- **Dropout / kayıp veri:** n/a; ancak yetişkin bireysel alım verisi 1995 sonrası yok (en güncel ulusal veri 15 yıl eski — yazar beyanı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 panel eğrileri sayısal tablo değil; "3 kat" metin beyanı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Avustralya'da 1980–2003 penceresinde şeker-arz eğrisi (rafine −%23, toplam tatlandırıcı −%16) ile obezite eğrisi (~3×) ters yönlüdür; 2002–2006'da şekerli-içecek satış düşüşü de obezite artışıyla çakışır. Vandevijvere'de 8/69 ters-yön + 11 yetersiz-artış ile birlikte "arz-artışı GEREKLİ-öncül" iddiası sınırlanır (bu kayıt aleyhte-kanadı taşır; gizlenmedi).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** şeker-azaltmanın obeziteyi *artırdığını* göstermez (yazarların "literal interpretation" şakası nedensel okunamaz); toplam-enerji/yağ arzını dışlamaz (WHO analizi: AUS enerji-arz artışı neredeyse tamamen yağdan).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** D9 ekolojik; nedensel yön belirsiz, tek başına mekanizma kurmaz; ancak Z1-zamanlama sorusunda aleyhte kayıt değeri taşır.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — kısmen ayrıştırıcı · obezitenin geçmiş FAO muhasebesini (üretim+stok+ithalat−ihracat−yem/tohum/israf) aynı pencerede ters etkilemesi beklenmez; uzun-vadede talep→arz çekişi mümkün, AMA arz DÜŞERKEN obezite YÜKSELDİĞİNDEN talep-çekişi bile uyumsuzluğu açıklayamaz → aleyhte yorum güçlenir.
- **İnsana çeviri mesafesi:** çeviri yok (doğrudan insan popülasyon verisi); ancak apparent-consumption ↔ gerçek alım mesafesi var (israf/ithal-işlenmiş kör nokta; O5'teki %31/1.249 kcal düzeltmesi bu mesafeyi sayısallaştırır).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Australian Paradox … efforts to reduce sugar intake may reduce consumption but may not reduce the prevalence of obesity" (AHA şeker-kılavuzlarına itiraz dahil).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** ekolojik ters-ilişki Fig 2+Fig 5 ile uyumlu; ama "şeker-azaltma obeziteyi düşürmez" politika-önermesi bireysel-nedensel sıçrama (yazarlar ekolojik-yanılgı uyarısını kendileri yazar).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ekolojik yanılgı (grup↔birey); Rikkers vd. 2013 itirazı (PMID 23866719 — ithal işlenmiş gıdadaki şeker + düşük-yanıtlı anketler → arz küçümsenmiş olabilir); FAO apparent-consumption tabak-israfını düşmez (mutlak düzey şişer, ama DÜŞÜŞ yönünü bozmaz); endüstri satış verisi bağımsız denetimsiz; yetişkin alım verisi 1995'te donuk; Barclay düzeltme/corrigendum içerikleri okunmadı.
- **İstatistik sorunları:** CI/p yok; çoklu alt-seri (Fig 1–7) ön-kayıtsız → K9 riski; Fig 1 sayısal tablo değil.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** AWB GI-kitap serisi ortak-yazarı + kâr-amacı-gütmeyen GI programı danışmanı (makalede beyanlı); JBM GI-test servisi yöneticisi.
- **Tekrarlanabilirlik (K10):** kısmen var — Barclay & Brand-Miller 2013 güncellemesi (PMID 24079329) ilave-şeker serileriyle paradoksun sürdüğünü raporladı; bağımsız grup (Rikkers) yönteme kısmen itiraz etti.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** ana oturum atar (iddia-defterine yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "şeker-arz artışı obezite kırılmasını önceledi/sürükledi" (M-EBM şeker kolu; Avustralya 1980–2003 ters-yönü + 8/69 uyumsuz ile zayıflar); "brüt arz ≈ alım" (O5'teki %31/1.249 kcal ile zayıflar)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Rikkers vd. 2013 (PMID 23866719); Barclay & Brand-Miller 2013 update (PMID 24079329); Silventoinen vd. 2004 WHO-MONICA (PMID 15007395)
- **Açtığı veri açığı:** Avustralya 1995-sonrası bireysel yetişkin alım serisi + ithal-işlenmiş şeker düzeltmeli arz serisi ile teyit; ülke-serilerinde joinpoint kırılma-yılı karşılaştırması

---

## TUR NOTU (T412 VA-167)
- Bu dosya T412'nin tek çıktısıdır; Figür/Supplement düzeyi tarama yukarıda 3 kayıtta tamamlandı (Vandevijvere Tablo 1 + Fig 1–5; Young Fig 1–2; Rolls Fig 1–2 + Tablo 2; Zlatevska Fig 2 + Tablo 2; Barclay Fig 1–7; Buzby/Bentley/Rehkamp tamamlayıcı Fig/Tab).
- İsraf-düzeltmesi O5 tablolarında (Kayıt 1) dolu: %31 / 1.249 kcal/kişi/gün (2010) + 2014 grup-kcal + 2000→2010 −%2 kompozisyon-kayması.
- Aleyhte-veri dolu: Kayıt 3 (Avustralya −%23 ∥ ~3× + 8/69 uyumsuz + 11 yetersiz) + Kayıt 2 moderatör-tavanı (çocuk/kadın/BMI>25 daha zayıf B; aşırı-porsiyonda azalan-getiri).
- Abstract'tan sayı alınmadı; ledger/Z/sentez/chunk/INDEX/peer/tuzağa yazılmadı.
