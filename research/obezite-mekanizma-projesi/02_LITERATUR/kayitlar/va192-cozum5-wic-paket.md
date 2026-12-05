# ÇALIŞMA KAYDI — Freedman 2017 (WIC 3–23ay 2000–2014) + Pan 2021 (WIC 3–23ay 2010–2018 plato) + 2009 WIC gıda paketi revizyonu ayrıştırması

> Kural K1: VERİ bölümü yalnızca Fig/Tab/Supplement sayılarıyla dolduruldu. Abstract'tan sayı alınmadı (abstract yasak). Hüküm Fig/Tab + Supplement-denklemine dayandırıldı.
> T393 VA-192-cozum4: Freedman PMID 27965380 (WIC evreni) + Pan 2021 (2010–18 plato/düşüş) + 2009 paket revizyonu ayrıştırması. Bu kayıt Daepp 2019 (va192-2019-daepp-wic-paket), Sekhobo 2010 (va192-k5b-2010-sekhobo), Chiasson 2013, Chaparro 2019, Hamad 2019 kayıtlarını yeniden okumaz; aynı Fig'e ikinci sayı yazılmadı. O setlerin DIŞINDA bağımsız Fig-kaydıdır.
> Figures+supplements-only: abstract/discussion iddiası VERİ'ye alınmadı. Ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı.

---

## KÜNYE
- **Başlık:** (1) Trends in Weight-for-Length Among Infants in WIC From 2000 to 2014 ; (2) Changes in High Weight-for-Length among Infants Enrolled in Special Supplemental Nutrition Program for Women, Infants, and Children during 2010–2018
- **Yazarlar / yıl / dergi:** (1) Freedman DS, Sharma AJ, Hamner HC, Pan L, Panzera A, Smith RB, Blanck HM / 2017 / Pediatrics 139(1):e20162034 ; (2) Pan L, Blanck HM, Galuska DA, Freedman DS, Lovellette G, Park S, Petersen R / 2021 / Child Obes 17(6):408–419
- **DOI / PMID:** (1) 10.1542/peds.2016-2034 / PMID 27965380 (PMCID PMC5359001) ; (2) 10.1089/chi.2021.0055 / PMID 33960827 (PMCID PMC8554792)
- **Tam metne erişildi mi:** evet (her ikisi de PMC açık erişim tam metin; Freedman Tab 1–2 + Fig 1–3 + Yöntem/Sınırlılık tam metni; Pan Tab 1–3 + Fig 1 harita-paneli + Yöntem/Sınırlılık tam metni okundu — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** evet (Freedman Suppl Table 3 eyalet-değişim tablosu + WHO plausibility kesimleri + Hawaii-duyarlılık notu; Pan ek eyalet-CI detayları Tab 3 içinde; Europe PMC hasSuppl kaydı doğrulandı)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / va192-cozum4-wic-paket (T393)

## SINIFLANDIRMA
- **D kodu:** D9 (öneri — idari program sensüsü, iki-yıllık tekrarlı kesitsel zaman serisi, ulusal temsiliyeti yok, düşük-gelirli WIC evreni; yarı-deneysel kontrol yok, karşı-olgusal trend yok)
- **E kodu:** E1 (öneri) · **Gerekçe:** kullanılan doz = yok (gözlemsel dönem-trendi; müdahale yok) ; insanda ölçülen aralık = eğitimli WIC personeliyle ölçülmüş ağırlık (1/4 libre) + boy (1/8 inç, infantometre, CDC surveillance protokolü) → WHO weight-for-length z ; oran = N/A kat (öz-bildirim yok)
- **İlgili katman(lar):** L1 (fenotip: 3–23ay WHO weight-for-length ≥+2 SD) + L9 (gelişimsel pencere: 0–24ay)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (gelişimsel pencere politika testi) + politika-açıklama hesabı (2009 paket revizyonu)

## TASARIM
- **Model sistemi:** insan popülasyonu; WIC Participant and Program Characteristics (WIC-PC) bienal sensüsü, 3–23ay, 50 eyalet + DC + 5 teritorial ajans (56 ajans); Freedman 2000–2014 (8 dalga), Pan 2010–2018 (5 dalga, Freedman serisinin devamı, örtüşen 2010/2012/2014 dalgaları aynı tanı-kesimle)
- **n:** toplam Freedman 16.927.120 infant (dalga: 2000 1.847.324 / 2004 2.018.235 / 2010 2.319.712 / 2014 2.340.611); Pan analitik 11.366.755 (2010 2.319.712 / 2012 2.277.422 / 2014 2.340.611 / 2016 2.345.567 / 2018 2.083.443); dışlamalar Freedman: 129.126 eksik cinsiyet/kilo/boy + 12.156 boy-aralık-dışı (45–110 cm) + 145.455 biyolojik-implausible (WHO: weight-age <−6/>+5, length-age <−6/>+6, weight-length <−5/>+5) + Hawaii 2002+2004 25.503 (robust-regresyon rezidü >10pp); Pan: 12 ölçüm-tarih-dışı + 161.152 (%1.39) eksik + 65.819 (%0.57) implausible ; **biyolojik replikat** yok / teknik replikat yok (tek-cihaz-protokolü değil, çok-merkezli idari ölçüm)
- **Süre:** Freedman 2000,2002,…,2014 (Joinpoint-knot 2004 + 2010 → 3 dönem: 2000–04 / 2004–10 / 2010–14); Pan 2010,2012,2014,2016,2018 (alt-dönem APD: 2010–14 vs 2014–18)
- **Maruziyet / müdahale:** takvim dönemi; yüksek weight-for-length = WHO cinsiyet-yaş medyanının ≥+2 SD (≥97.7 persentil); müdahale yok (2009 paket revizyonu bu kayıtta MARUZİYET DEĞİL, confound-notunda ayrıştırıldı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok; yaş/ay + cinsiyet + ırk-etnisite ayarlı Poisson PR (Freedman) / lojistik-marjinal APD (Pan); eyalet-içi karşılaştırma yalnızca ayarlı-fark (WIC-dışı eşzamanlı kontrol yok)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — (eğitimli WIC personeli standart ölçüm) / analiz — (R + Joinpoint + SUDAAN lojistik-marjinal; Hawaii-duyarlılık robust-rlm)
- **Birincil sonlanım (önceden belirlenmiş):** yüksek weight-for-length prevalans-trendi (ham % + ayarlı PR/APD) + yaş/cinsiyet/ırk-gelir tabakası + eyalet-dağılımı
- **Ölçüm yöntemi:** ölçülmüş ağırlık/boy → WHO z (CDC SAS igrowup); BMI değil; weight-length ile BMI Spearman r=0.98 (metin-içi yöntem notu, Fig-değil ama ölçüm-eşdeğerliği için); CDC ≥%95 ile κ=0.9 uyumu (duyarlılık)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel sensüs; K9 ön-kayıt yok; Joinpoint-knot sonradan (veri-güdümlü dönem-kesimi); düzey-değişkeni anlamsızlığı Daepp-kaydında, bu kayıtta test edilmedi

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan idari sensüs + zaman serisi — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1 — Freedman 2017 Tab 1 (seçili yıllar, ham prevalans + kompozisyon)

| Sonlanım | 2000 (n=1.847.324) | 2004 (n=2.018.235) | 2010 (n=2.319.712) | 2014 (n=2.340.611) | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| Yüksek weight-for-length, ham % | 13.4 | 14.5 | 14.5 | 12.3 | Tab 1 + Fig 1 |
| Weight-for-length z-ort | 0.76 | 0.83 | 0.86 | 0.76 | Tab 1 |
| Yaş-ort (ay) | 13.7 | 13.6 | 14.2 | 13.5 | Tab 1 |
| Kız % | 49.4 | 49.7 | 49.3 | 49.2 | Tab 1 |
| Hispanik % | 35.4 | 39.7 | 41.8 | 41.4 | Tab 1 |
| Beyaz % | 38.3 | 35.3 | 32.3 | 31.2 | Tab 1 |
| Siyah % | 21.1 | 19.4 | 20.0 | 21.5 | Tab 1 |
| Göreli-gelir <%50 % | 26.2 | 28.6 | 31.1 | 34.5 | Tab 1 |
| Göreli-gelir ≥%135 % | 15.5 | 14.7 | 14.8 | 11.3 | Tab 1 |

### V2 — Freedman 2017 Tab 2 (tabakalı ham prevalans, havuz + yıllık)

| Sonlanım | Havuz % (n) | 2000 | 2004 | 2010 | 2014 | Kaynak |
|---|---|---|---|---|---|---|
| Genel | 13.8 (16.927.120) | 13.4 | 14.5 | 14.5 | 12.3 | Tab 2 |
| Erkek | 14.8 (8.575.038) | 14.2 | 15.4 | 15.5 | 13.2 | Tab 2 |
| Kız | 12.9 (8.352.082) | 12.5 | 13.5 | 13.5 | 11.4 | Tab 2 |
| 3–5ay | 9.4 (1.526.561) | 8.5 | 10.1 | 9.9 | 8.4 | Tab 2 |
| 6–11ay | 11.6 (4.110.587) | 10.5 | 12.2 | 12.4 | 11.0 | Tab 2 |
| 12–17ay | 14.4 (6.358.680) | 14.5 | 15.3 | 15.0 | 12.5 | Tab 2 |
| 18–23ay | 16.3 (4.931.292) | 16.2 | 17.0 | 16.6 | 14.8 | Tab 2 |
| Hispanik | 16.0 (6.832.729) | 15.9 | 16.6 | 17.0 | 13.8 | Tab 2 |
| Beyaz | 11.8 (5.684.671) | 11.3 | 12.4 | 12.1 | 11.0 | Tab 2 |
| Siyah | 13.4 (3.423.061) | 13.3 | 14.5 | 13.9 | 11.9 | Tab 2 |
| Asyalı/Pasifik | 9.8 (638.358) | 9.7 | 10.2 | 10.6 | 8.5 | Tab 2 |
| AI/AN | 18.4 (185.374) | 19.4 | 20.4 | 18.7 | 15.6 | Tab 2 |
| Gelir 0–49 | 14.3 (5.086.404) | 14.1 | 15.0 | 15.1 | 12.8 | Tab 2 |
| Gelir 50–99 | 14.2 (5.212.089) | 13.8 | 15.0 | 14.8 | 12.4 | Tab 2 |
| Eyalet (non-teritori) | 13.8 (16.471.769) | 13.2 | 14.5 | 14.4 | 12.3 | Tab 2 |
| Teritori | 15.3 (455.351) | 18.3 | 13.6 | 18.4 | 10.7 | Tab 2 |

### V3 — Freedman Fig 1 + Fig 2 + Fig 3 (eyalet-ayarlı değişim)

| Sonlanım | Değer | Kaynak |
|---|---|---|
| Fig 1 genel eğri: 2000→04 artış +1.1pp, 2004→10 plato, 2010→14 düşüş −2.2pp (ham); yaş-eğrileri paralel (4 yaş-bandında aynı kırılma) | +1.1 / 0 / −2.2pp | Fig 1 + Tab 1 |
| Fig 2 ırk×gelir 20-hücresi: 2010→14 TÜM hücrelerde düşüş; en büyük AI/AN + Hispanik, en küçük beyaz | yön: 20/20 düşüş | Fig 2 |
| Fig 3 eyalet ayarlı 2010→14: 40 eyalet düşüş (36 anlamlı), yalnızca WV + NC anlamlı artış; KY −7pp, UT −4pp, WV +2pp; PR −9pp, AS +6pp | aralık −9 ile +6pp | Fig 3 + Suppl Tab 3 |
| 2014 eyalet-aralığı: WY %5.5 (n=3.767) → VA %22.6 (n=40.505), ~4 kat | 5.5–22.6 | Fig 3 metni |
| Demografi-açıklaması: analiz-dışı (metin) değişimlerin çok küçük kısmı demografiyle açıklanıyor | — | Sonuç-mteni (sayı yok, yön notu) |

### V4 — Pan 2021 Tab 2 (ham + APD, 2010–2018)

| Sonlanım | 2010 ham % (SE) | 2012 | 2014 | 2016 | 2018 | APD 2018vs2010 %95GA | APD 2014vs2010 | APD 2018vs2014 | Kaynak |
|---|---|---|---|---|---|---|---|---|---|
| Genel | 14.5 (0.02) | 13.1 (0.02) | 12.3 (0.02) | 12.3 (0.02) | 12.2 (0.02) | −1.8 (−1.9,−1.8) | −1.9 (−2.0,−1.8) | 0.0 (0.0,0.1) | Tab 2 |
| 3–5ay | 9.9 (0.07) | 8.6 (0.07) | 8.4 (0.06) | 8.7 (0.06) | 8.2 (0.06) | −2.0 (−2.1,−1.8) | −1.6 (−1.8,−1.4) | −0.4 (−0.5,−0.2) | Tab 2 |
| 6–11ay | 12.4 (0.05) | 11.1 (0.04) | 11.0 (0.04) | 11.1 (0.04) | 10.9 (0.04) | −1.5 (−1.6,−1.3) | −1.6 (−1.7,−1.5) | +0.1 (0.0,0.2) | Tab 2 |
| 12–17ay | 15.0 (0.04) | 13.5 (0.04) | 12.5 (0.03) | 12.6 (0.03) | 12.6 (0.04) | −2.0 (−2.1,−1.9) | −2.1 (−2.2,−2.0) | +0.1 (0.05,0.2) | Tab 2 |
| 18–23ay | 16.6 (0.04) | 15.4 (0.04) | 14.8 (0.05) | 14.8 (0.05) | 14.9 (0.05) | −1.8 (−1.9,−1.7) | −1.9 (−2.0,−1.7) | +0.1 (0.0,0.3) | Tab 2 |
| Erkek | 15.5 (0.03) | 14.1 (0.03) | 13.2 (0.03) | 13.2 (0.03) | 13.1 (0.03) | −2.0 (−2.1,−1.9) | −2.0 (−2.1,−1.9) | 0.0 (−0.1,0.1) | Tab 2 |
| Kız | 13.5 (0.03) | 12.2 (0.03) | 11.4 (0.03) | 11.4 (0.03) | 11.3 (0.03) | −1.7 (−1.8,−1.6) | −1.8 (−1.8,−1.7) | +0.1 (0.0,0.1) | Tab 2 |
| Beyaz | 12.1 (0.04) | 11.2 (0.04) | 11.0 (0.04) | 11.2 (0.04) | 11.0 (0.04) | −0.8 (−0.9,−0.6) | −0.9 (−1.0,−0.8) | +0.1 (0.0,0.2) | Tab 2 |
| Siyah | 13.9 (0.05) | 12.7 (0.05) | 11.9 (0.05) | 11.9 (0.04) | 11.7 (0.05) | −1.8 (−2.0,−1.7) | −1.7 (−1.8,−1.6) | −0.1 (−0.3,0.0) | Tab 2 |
| Hispanik | 17.0 (0.04) | 15.1 (0.04) | 13.8 (0.04) | 13.6 (0.03) | 13.7 (0.04) | −2.7 (−2.8,−2.6) | −2.8 (−2.9,−2.7) | +0.1 (0.0,0.2) | Tab 2 |
| AI/AN | 18.7 (0.24) | 17.5 (0.23) | 15.6 (0.21) | 16.6 (0.22) | 16.1 (0.23) | −1.9 (−2.5,−1.3) | −2.6 (−3.3,−2.0) | +0.7 (0.1,1.3) | Tab 2 |
| Asyalı/PI | 10.6 (0.10) | 9.5 (0.10) | 8.5 (0.09) | 8.6 (0.09) | 8.5 (0.09) | −1.9 (−2.2,−1.6) | −2.0 (−2.2,−1.7) | +0.1 (−0.2,0.3) | Tab 2 |

### V5 — Pan 2021 Tab 3 + Fig 1 (eyalet, 2010–2018)

| Sonlanım | Değer | Kaynak |
|---|---|---|
| 2010 ham-aralık: CO %8.1 → VA %24.0 (≥%15 olan 16 ajans, <%10 olan 5 ajans) | 8.1–24.0 | Tab 3 |
| 2018 ham-aralık: CO %6.3 → AS %19.9 (≥%15 olan 5 ajans, <%10 olan 10 ajans) | 6.3–19.9 | Tab 3 |
| 2018vs2010 ayarlı: 33 ajans anlamlı düşüş, 8 ajans anlamlı artış | 33 ↓ / 8 ↑ / 15 stabil | Tab 3 + Fig 1 |
| 2010→14 ayarlı: 38 ajans anlamlı düşüş, 3 ajans anlamlı artış (AS, NC, WV) | 38 ↓ / 3 ↑ | Tab 3 + Fig 1 |
| 2014→18 ayarlı: 12 ajans anlamlı düşüş, 23 ajans anlamlı artış, 21 stabil | 12 ↓ / 23 ↑ | Tab 3 + Fig 1 |
| Ekstremler 2018vs2010 APD: PR −11.3 (−11.8,−10.8); VA −9.1 (−9.7,−8.5); VI +5.1 (1.8,8.5); AS +4.2 (1.2,7.1) | — | Tab 3 |
| Rebound-örneği KY: 2010→14 −7.4 (−8.0,−6.8) sonra 2014→18 +4.4 (3.8,5.1) → net −2.9 | −7.4 / +4.4 | Tab 3 |
| Veri-sistem-değişimi notu: AL, NC, WV, VA 2016'da rapor-sistemi değiştirdi (trend-etkisi olabilir) | — | Tab 3 dipnotu |
| Kompozisyon: 18–23ay payı %31.8→%22.0; beyaz %32.6→%29.6, siyah %20.2→%23.3; 2018 kaydı ~2.08M (önceki ~2.3M, enrollment-düşüşü) | — | Tab 1 |

- **Dağılım ölçüsü:** ham % + SE (Pan Tab 2, n devasa → SE ~0.02–0.24); ayarlı APD %95 GA (lojistik-marjinal, SUDAAN; Freedman'da Poisson PR'dan türetilmiş ayarlı-puan-farkı, eyalet-analizinde anlamlılık p<0.05 yalnızca eyalet-panelinde)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Freedman bazı 2000 %13.4 → tepe 2004/2010 %14.5 → 2014 %12.3 (mutlak −2.2pp 2010→14, göreli ~%15); Pan bazı 2010 %14.5 → 2014 %12.3 → 2018 %12.2 (mutlak −2.3pp 2010→18'in tamamı 2010→14'te, 2014→18 +0.0pp plato); 2014 düzeyi hâlâ ~%12 (her 8 bebekten 1'i ≥+2 SD); WIC düzeyi ulusal NHANES 2011–12 ~%8'in ~2 katı (evren-farkı, doğrudan karşılaştırma yok)
- **Doz–yanıt (K4):** yok (dönem-trendi; tek kesinti yok bu kayıtta; eyalet-doz heterojenliği Fig 3/Tab 3'te görsel, sayısal doz yok)
- **Zaman seyri:** artış 2000→04 (+1.1pp), plato 2004→10 (0), düşüş 2010→14 (−2.2pp), plato 2014→18 (0.0pp); 3–5ayda düşüş tüm döneme yayıldı (−0.4pp 2014→18 devam), 12–17ay ve AI/AN'da 2014→18 hafif rebound (+0.1pp / +0.7pp)
- **Etki büyüklüğü (standardize):** 2010→14 düşüşü mutlak ~2pp, göreli ~%15 — küçük-orta; ancak n devasa olduğu için GA dar (SPIN yasağı: pratik anlamlılık mutlak-puanla okundu)
- **Dropout / kayıp veri:** kohort değil (yıldan yıla farklı çocuklar); eksik/implausible %0.8–1.39 dışlandı; Hawaii 2002/04 duyarlılık-dışı; Pan 2018 enrollment-düşüşü (~2.08M vs ~2.3M) + yaş-kompozisyonu gençleşmesi + 2011 sertifikasyon-kuralı (yüksek weight-for-length'in beslenme-riski olarak eklenmesi → 2012/14'te seçilim-yanlılığı, düşüşü KÜÇÜK gösterebilir — Freedman Sınırlılık)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (Freedman) yaş-eğrileri paralelliği + Joinpoint-knot (2004, 2010); Fig 2 ırk×gelir 20-hücre deseni (hepsi düşüş, eğim-farkı); Fig 3 eyalet-harita heterojenliği (komşu KY−7 vs WV+2); Pan Fig 1 üç-panel harita (2018vs2010 / 2014vs2010 / 2018vs2014: düşüşün 2010→14'te yoğunlaşması, 2014→18'de 23 ajans artışa dönmesi); Suppl Tab 3 eyalet-CI detayları

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Yüksek-riskli (düşük-gelirli) bebek evreninde bile 2000'lerin artışı 2010'da DURDU ve TERSİNE DÖNDÜ (−2.2pp), sonra 2014'te PLATOYA GİRDİ (0.0pp). Düşüş tüm yaş/cinsiyet/ırk/gelir tabakalarında yön-olarak tutarlı (Fig 1–2, Tab 2), ama büyüklük heterojen: Hispanik −2.7pp vs beyaz −0.8pp; eyalet-aralığı 4 kat (CO ~%6 vs AS ~%20). 2014→18'de yalnızca 12 ajans düşmeye devam ederken 23 ajans arttı — ulusal plato, eyalet-rebound'ların toplamıdır (KY −7.4 sonra +4.4 vaka-çalışması).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Düşüşün NEDENİNİ göstermiyor. WIC ulusal temsiliyet taşımaz (yazarların kendi uyarısı); 2009 paket revizyonu, emzirme/formül kompozisyonu, kayıt-kompozisyonu ve Büyük-Durgunluk seçilimi ayrıştırılmadı (aşağıda). 2–4yaş ITS (Daepp) veya LA-bireysel-doz (Chaparro) sonucu bebeğe (0–24ay) taşınamaz. "Bebek obezitesi bitti" okuması plato+rebound ile çürür (2014→18 +0.0pp + 23 ajans artışı).
- **2009 WIC gıda paketi confound ayrıştırması (bu kaydın zorunlu notu):**
  - Paket-içeriği (Ekim-2009 zorunlu, NYS Ocak-2009 erken): meyve-sebze nakit-kuponu eklendi; meyve-suyu yarıya; 2–4yaşa az-yağlı süt; rafine-yerine tam-tahıl; peynir azaltıldı (Daepp Tab 1 öncesi/sonrası + Tester HEI).
  - Zaman-çakışması VAR ama nedensellik YOK: kesinti Ekim-2009, düşüş-penceresi 2010→14. ITS (Daepp 2–4yaş) eğim-kırılması verir (+0.23 → −0.34pp/yıl, değişim −0.57pp/yıl) AMA WIC-dışı eşzamanlı kontrol grubu YOK (yazarların ana sınırlılığı) → karşı-olgusal trend kontrolüdür, mekanizma-ölçümü yok.
  - Bireysel-doz üçgenlemesi (Chaparro LA 0–4y, eşleştirilmiş full-dose new vs old): 4yaş obezite RR erkek 0.88 (0.86–0.91), kız 0.90 (0.87–0.93); late-dose yalnızca erkek 0.89 — yaş-penceresi bu kayıttan FARKLI (bebek-değil), doz-kanıtı bebek-eğrilerine taşınamaz.
  - Diyet-ara-mekanizması (Chiasson NYS kesitsel, Tester NHANES HEI): emzirme-başlatma %72.2→77.5, katı-gıda->4ay %90.1→93.8, meyve/sebze/tam-tahıl artışı, tam-sütten az-yağlıya geçiş %66.4→69.4; HEI +3.7 puan — alım-değişimi VAR ama bebek-antropometriye bağlanmadı (1y ≥%95 15.1→14.2, 2–4y 14.6→14.2, küçük).
  - Perinatal-DID (Hamad CA): preeklampsi −0.6pp, aşırı-GWG −3.2pp, AGA +0.9pp — bebek weight-for-length değil, doğum-sonlanımı; paket-faydası doğumda küçük.
  - Büyük-Durgunluk + kompozisyon confound'u AÇIK: gelir <%50 payı %26.2→34.5 (Tab 1), 2018 enrollment-düşüşü, 2011 sertifikasyon-kuralı (yüksek-WFL'nin risk-kriteri olması → seçilim), ırk-kompozisyon kayması — hiçbiri bu kayıtta ayarlanmadı (yaş/cinsiyet/ırk-dışı ayar yok).
  - Sonuç: paket "katkıda bulunmuş OLABİLİR" (temkinli dil) ama bu Fig-seti paket-etkisi DEĞİLDİR; paket-atfı için WIC-dışı kontrol + bireysel-doz + mekanizma-ölçümü gerekir (Daepp/Chaparro/Hamad üçgeni tamamlar, bu kayıt tamamlamaz).
- **Nedensellik etiketi (K6):** KORELE (trend) · **Gerekçe:** idari sensüs, tekrarlı-kesitsel, WIC-dışı kontrol yok, bireysel-maruziyet ölçümü yok; Joinpoint/APD yalnızca dönem-farkıdır; paket-DID/ITS bu kaydın dışında
- **Ters nedensellik kontrolü (K7):** bireysel-ters-nedensellik uygulanabilir değil (dönem-etkisi bireyi etkilemez) ___ ; AMA kayıt-kompozisyonu/seçilim karıştırıcısı ayrıştırılmadı: enrollment-düşüşü + gelir-kompozisyonu + 2011-kuralı + eyalet-sistem-değişimi (AL/NC/WV/VA) → ayrıştırıcı veri YOK (bu kaydın ana açığı); emzirme-artışı hem artış-döneminde (2000→04) hem düşüş-döneminde görüldü → özgül-ayrıştırıcı değil
- **İnsana çeviri mesafesi:** doğrudan insan; evren-kısıtı (düşük-gelirli WIC, 3–23ay, WHO ≥+2SD) — ulusal NHANES'e (<2y ~%8–9) ve 2–4yaş CDC ≥%95'e genellenemez; ölçüm çok-merkezli idari (hekim-muayene 60-gün penceresi heterojenliği ZAYIFLIKLAR'da)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** (Freedman) "prevalence of a high weight-for-length has decreased among infants in WIC-PC since 2010" + "cannot be considered representative of infants in the [general] population" ; (Pan) "overall declines 2010→18, with stabilization since 2014" + paket/beslenme/emzirme/ECE katkısı "may have contributed" (temkinli).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** temsiliyet-sınırı + eyalet-heterojenliği + plato/rebound kaydı veriyle tam uyumlu; AMA Discussion'daki paket/emzirme atfı Fig'de TEST EDİLMEDİ (yazarlar nedensel dil kullanmıyor, "could have contributed" + "difficult to identify causes" + "implemented differently across states" kayıtları politika-okumasını sınırlar); bu kayıt atfı VERİ'ye almadı

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** evren WIC-ile-sınırlı (ulusala genellenemez — yazarların ana uyarısı); yıldan-yıla farklı çocuklar (kohort değil); ölçüm-kalitesi eyalete-göre değişir (hekim-muayene 60-gün heterojenliği + VA/AL/NC/WV 2016 sistem-değişimi); 2011 sertifikasyon-kuralı seçilim-yanlılığı (düşüşü küçük gösterir); emzirme/artan-farkındalık/Lets-Move eşzamanlı (paket-dışı açıklama dışlanamaz); 2-noktalı eğim-kırılması (2010→14 düşüşü 3 dalgaya, 2014→18 platosu 3 dalgaya dayanıyor)
- **İstatistik sorunlar:** n devasa (16.9M / 11.4M) → SE ~0.02, minik-farklar anlamlı; pratik-anlamlılık mutlak-pp ile okunmalı (~2pp); Joinpoint-knot veri-güdümlü (ön-kayıt yok, K9); eyalet-alt-grup dalgalanması (HI-duyarlılık-dışı bırakıldı ama diğer eyalet-hataları dışlanamaz); Pan etkileşim p<0.05 çoklu-test düzeltmesiz
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** intramural CDC + USDA/FNS (idari-veri sahibi kurumlar); yazarlar CDC/USDA personeli; çıkar-beyanı yok; veri-geçersiz kılmaz, yalnızca politika-atfı denetiminde dikkat-sinyali
- **Tekrarlanabilirlik (K10):** Pan 2021 aynı-evrende 2018'e uzattı ve platoyu buldu (bağımsız-tekrar değil, devam-serisi); Daepp 2019 (2–4y ITS) + Pan 2016 MMWR (2–4y) + Pan 2018 JAMA Pediatr (şiddetli-obezite) aynı WIC-PC'de 2010→14 düşüşünde YÖN-uyumlu; NHANES <2y serisi (Akinbami 2017, 6–23ay %7–9 bandı, küçük-n null) EVREN-farkıyla uyumlu (WIC ~2 kat yüksek); JAMA 2025 (<24ay %8.1 stabil) üçüncü-bağımsız uyum

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum atar) — AMA aleyhte-veri notu aşağıda, iddia-satırına yazılmadı
- **Aleyhte-veri (K5 zorunlu, bu kayıtta dolu):**
  - Sekhobo 2010 NY-WIC 2–<5y: −2.0pp düşüş 2003→05'te paketten 4–6yıl ÖNCE başladı+tamamlandı + overweight artışı (kategori-kayması şüphesi) → paket-GEREKLİ-açıklama değil (zamanlama-karşıtı).
  - Pan Tab 3 2014→18: 23 ajans anlamlı ARTIŞ + AI/AN +0.7pp rebound + KY +4.4pp rebound → "düşüş-sürdü" anlatısına karşıt (plato/geri-dönüş).
  - NHANES <2y küçük-n null/plato (Akinbami 2017; 2011–12 %8.2 vs WIC %13–14) → WIC-düşüşü ulusal-genelleme DEĞİL (evren-karşıtı).
  - Beyaz-alt-grup minimal düşüş (−0.8pp vs Hispanik −2.7pp) + VA-sistem-değişimi + WV-komşu-çelişkisi (KY−7 vs WV+2) → tek-tip-politika-etkisi DEĞİL (heterojenite-karşıtı).
  - Emzirme-artışı 2000→04'te de görüldü (artış-dönemi) → emzirme-tek-açıklama DEĞİL (özgüllük-karşıtı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Daepp 2019 Pediatrics (PMID 30936251, 2–4y ITS — paket-ayrıştırma tamamlayıcısı, bu kayda alınmadı); Chaparro 2019 AJCN (PMID 31011750, LA-bireysel-doz) + Chaparro Pediatr Obes 2019 (PMID 30942561, cinsiyet×WHZ); Chiasson 2013 Obesity (PMID 23703806, NYS-diyet-mekanizması); Hamad 2019 JAMA Pediatr (PMID 31260072, DID-perinatal); Tester 2016 Pediatrics (PMID 27244804, HEI-mekanizması); Sekhobo 2010 PHR (PMID 20297748, paket-öncesi-düşüş); Akinbami 2017 Pediatrics (PMID 28138009, NHANES-bebek-antropometri)
- **Açtığı veri açığı:** 2009-paketinin BEBEK 0–24ay weight-for-length'e ayrıştırılmış etkisi (WIC-dışı eşzamanlı kontrol + bireysel-doz + doğrudan-adiposite-ölçümü DXA/BIA ile; mevcut Fig-seti yalnızca idari weight-for-length verir)

---

*Fig/Suppl-damgası: Freedman Tab 1 (baz+kompozisyon) + Tab 2 (tabakalı-ham) + Fig 1 (genel+yaş-eğrisi, knot 2004/2010) + Fig 2 (ırk×gelir 20-hücre) + Fig 3 (eyalet-ayarlı 2010→14, Suppl Tab 3) + Yöntem/Sınırlılık (implausible-kesimler, Hawaii-duyarlılık, 2011-kuralı, temsiliyet-uyarısı) doğrulandı; Pan Tab 1 (kompozisyon+enrollment) + Tab 2 (ham+APD üç-dönem) + Tab 3 (eyalet-CI+2016-sistem-notu) + Fig 1 (üç-panel harita) doğrulandı; abstract-sayısı kullanılmadı. D9/E1 (öneri) + K6 KORELE + K7 kompozisyon-açığı + 2009-paket-confound-notu + aleyhte-veri dolu. TASLAK DEĞİL — tam-metin + supplement doğrulamalı Fig-kaydı. Ledger/Z/sentez/iddia/INDEX'e dokunulmadı.*
