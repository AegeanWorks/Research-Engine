# ÇALIŞMA KAYDI — T277 Batch-A lehte tarama (A2): göçmen kilo-izlem, longitudinal

> Arama: Europe PMC REST, `TITLE_ABS:(migrant OR refugee) AND TITLE_ABS:(obesity OR BMI OR "weight gain") AND TITLE_ABS:(cohort OR longitudinal OR prospective OR "follow-up")`, tarih damgası 2026-11-03, dönen sonuç: **157**.
> Seçim: varış+izlem BMI'li en güçlü prospektif tasarım. PERU MIGRANT seçildi (köken-kontrol + kent-kontrol + standart ölçüm + %94 izlem). İkinci aday kaynak-madenciliğine yazıldı.
> **Kural K1:** Sayılar Fig/Tab/Supplement'tendir; yazar cümlesi yalnızca "YAZAR İDDİASI"ndadır.

---

## KÜNYE
- **Başlık:** Obesity risk in rural, urban and rural-to-urban migrants: prospective results of the PERU MIGRANT study
- **Yazarlar / yıl / dergi:** Carrillo-Larco RM, Bernabé-Ortiz A, Pillay TD, Gilman RH, Sanchez JF, Poterico JA, Quispe R, Smeeth L, Miranda JJ / 2016 / Int J Obes (Lond) 40(1):181–185 (çevrimiçi 31 Tem 2015)
- **DOI / PMID:** DOI 10.1038/ijo.2015.140 / PMID 26228458
- **Tam metne erişildi mi:** evet (açık erişim, nature.com tam metin + Tablo 1/2/3 figür düzeyinde okundu)
- **Supplement okundu mu:** evet (web üzerinden: Supplementary Figure 1 akış şeması + Supplementary Tables 1–3; ek tablo sayısal detayları metin-içi özetlerden alındı, ham ek dosya indirilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-03 / T277 Batch-A (A2) lehte tarama

## SINIFLANDIRMA
- **D kodu:** D3 (insan prospektif kohort, objektif sonlanım ölçümü — eğitimli saha ekibi, standart BMI/bel çevresi protokolü) · **Not:** maruziyet grup üyeliğidir (kırsal / kırdan-kente göçmen / kentli; nüfus sayımı + doğum yeri üzerinden, öz-bildirim diyet anketi değildir; ancak objektif maruziyet biyobelirteci de yoktur — D3z değil, D3'ün grup-maruziyetli hali)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = karmaşık çevresel maruziyet (kent ortamı: ulaşım, gıda çevresi, iş yapısı — doz metriği yok) ; insanda ölçülen aralık = karşılaştırma yapılamadı ; oran = hesaplanamaz
- **İlgili katman(lar):** L10 (fiziksel/çevresel bağlam — kentleşme, ulaşım, gıda çevresi) + L1 (organizma enerji akışı — fiziksel aktivite/IPAQ ile; diyet ölçülmedi)
- **İlgili hipotez kartı/kartları:** T277 göçmen obezite geçişi (S00.10: göç süresince/kusağınca yakınsama hızı)
- **Rakip model bağlantısı:** M-DEV (birincil çerçeve — yaşam-seyri çevresel kaymanın doğal deneyi; NOT: perinatal programlama verisi değildir, yetişkin göçtür) + mekanizma tartışması M-EBM / M-NEAT / M-UPF üzerinden (yazar: aktivite profili + enerji-yoğun diyet hipotezi, diyet ölçülmedi)

## TASARIM
- **Model sistemi:** insan popülasyonu; Peru: kırsal (Ayacucho, San José de Secce) + kent (Lima, Pampas de San Juan de Miraflores); yaş ≥30, ortalama 47.9 (±12.0), %53.0 kadın
- **n:** toplam baseline 989 (7'si BMI/bel verisi eksik → 982); grup: kırsal %20.2 / göçmen %59.7 / kentli %20.1 ; analiz n: genel obezite insidansı için 786 (Tablo 2 tam-vaka model n=680), santral obezite için 466 (Tablo 2 tam-vaka n=386) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** baseline 2007–2008 → izlem 2012–2013; ortalama izlem 5.2 yıl; kişi-yıl: 3598 (genel obezite), 2174 (santral obezite)
- **Maruziyet / müdahale:** kırdan-kente göçmenlik statüsü (Ayacucho doğumlu, Lima'da yerleşik) — müdahale yok, gözlemsel grup maruziyeti; ek maruziyetler: varlık endeksi (tertiller) + eğitim düzeyi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ÇİFT KONTROL: (i) köken kontrolü = kırsalda kalanlar (kırsal referans), (ii) varış kontrolü = kent doğumlu kentliler; diyet verisi yok (yazarca eksik ilan edildi)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** izlemde genel obezite (BMI ≥30 kg/m²) ve santral obezite (bel çevresi: kadın ≥80 / erkek ≥90 cm, Etnik Orta-Güney Amerika eşiği) insidansı — baseline'da obez olanlar insidans analizinden dışlandı
- **Ölçüm yöntemi:** eğitimli saha çalışanı, standart antropometri (tartı + boy + mezura); IPAQ fiziksel aktivite, sigara/alkol standart anket
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) klinik registry yok; kohort protokolü 2009'da yayınlandı (Miranda et al., BMC Cardiovasc Disord 2009:23); bu izlem makalesinin önceden kayıtlı birincil sonlanım beyanı bulunamadı → **sonlanım kayması değerlendirilemedi**; cinsiyet-alt grup gözlemleri ("kentli kadın en yüksek genel obezite insidansı, göçmen kadın en yüksek santral obezite insidansı") hipotez üreticidir

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **uygulanamaz (insan)**
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — **yok (diyet ölçülmedi)**
- [ ] Sükroz/nişasta eşlenmiş — **yok**
- [ ] Termonötralite belirtilmiş (___ °C) — **uygulanamaz**
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — **uygulanamaz**
- [ ] Barındırma (tekli/çoklu) belirtilmiş — **uygulanamaz**
- [ ] Her iki cinsiyet — **evet (%53 kadın, cinsiyet kovaryat)**

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — **uygulanamaz**
- [ ] Serum tipi/konsantrasyonu ___ — **uygulanamaz**
- [ ] O₂ gerilimi ___ % — **uygulanamaz**
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — **uygulanamaz**
- [ ] Hücre hattı + pasaj no ___ — **uygulanamaz**
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — **uygulanamaz**

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baseline genel obezite prevalansı (kırsal vs göçmen vs kentli) | kırsal %2.5 (196 evet / 786 hayır toplamında; kırsal sütun) | göçmen %21.2 ; kentli %33.8 | göçmen–kırsal +18.7 puan; kentli–kırsal +31.3 puan | — | p<0.001 (kategorik χ²) | Tablo 1 |
| Baseline santral obezite prevalansı | kırsal %15.2 (516 evet / 466 hayır toplamında) | göçmen %60.4 ; kentli %66.7 | göçmen–kırsal +45.2 puan | — | p<0.001 | Tablo 1 |
| Kümülatif genel obezite insidansı /100 kişi-yılı (5.2 yıl) | kırsal 0.4 (%95 CI 0.1–1.0) | göçmen 2.3 (1.7–3.1) ; kentli 2.6 (1.6–4.3) ; toplam 1.8 (1.4–2.3) | göçmen–kırsal +1.9/100 py (~5.2 yılda ≈ +9.9 puan kaba kümülatif, çıkarım etiketli) | — | gruplar arası p<0.001 | Metin (Supp Tablo 3'e atıf) |
| Düzeltilmiş genel obezite IR, göçmen vs kırsal (Model B: yaş+cinsiyet+eğitim+varlık+aktivite+sigara+alkol) | kırsal 1 (ref) | göçmen IR 8.19 | — | — | %95 CI 2.72–24.67, p<0.05 (kalın) | Tablo 2 |
| Düzeltilmiş genel obezite IR, kentli vs kırsal (Model B) | kırsal 1 (ref) | kentli IR 9.51 | — | — | %95 CI 2.74–33.01, p<0.05 | Tablo 2 |
| Ham / kısmi-düzeltilmiş genel obezite IR (şeffaflık) | kırsal 1 | göçmen ham 6.01 (2.20–16.44) ; Model A 6.36 (2.19–18.47) | — | — | tümü p<0.05 | Tablo 2 |
| Ham / kısmi kentli (şeffaflık) | kırsal 1 | kentli ham 6.74 (2.29–19.80) ; Model A 7.13 (2.16–23.55) | — | — | tümü p<0.05 | Tablo 2 |
| Kümülatif santral obezite insidansı /100 kişi-yılı | kırsal 3.5 (2.4–4.9) | göçmen 7.1 (5.7–9.0) ; kentli 6.6 (4.2–10.4) ; toplam 5.6 (4.6–6.6) | göçmen–kırsal +3.6/100 py | — | p=0.001 | Metin (Supp Tablo 3'e atıf) |
| Düzeltilmiş santral obezite IR, göçmen vs kırsal (Model B) | kırsal 1 (ref) | göçmen IR 1.95 | — | — | %95 CI 1.22–3.13, p<0.05 | Tablo 2 |
| Düzeltilmiş santral obezite IR, kentli vs kırsal (Model B) | kırsal 1 (ref) | kentli IR 1.83 | — | — | %95 CI 0.98–3.41, anlamlı DEĞİL | Tablo 2 |
| Varlık endeksi üst vs alt tertil, santral obezite (düzeltilmiş) | alt tertil 1 (ref) | üst tertil IR 1.45 | — | — | %95 CI 1.03–2.05 (abstract'ta 1.03–2.06), p<0.05 | Tablo 3 |
| Varlık/eğitim, genel obezite (düzeltilmiş) | ref 1 | üst varlık IR 0.79 (0.45–1.39) ; lise+ eğitim IR 0.87 (0.45–1.66) | — | null | ikisi de anlamsız | Tablo 3 |
| İzlem bütünlüğü | — | 895 yeniden ölçüldü + 33 ölüm / 982 (%94.5 temas); kayıp ~54 kişi (~%5.5); eksik veri <1% | — | — | — | Metin + Supp Fig 1 |

- **Dağılım ölçüsü:** insidans/IR için %95 CI (Poisson, sağlam SE, küme etkisi düzeltmeli); yaş için SD (±12.0); SEM yok → çeviri gerekmedi
- **Baz değer (baseline) ve mutlak ölçek:** (K8) genel obezite baz prevalans %20.0 (%95 CI 17.5–22.5), santral %52.5 (49.4–55.7); kırsal baz genel obezite yalnızca %2.5 → IR ~8 kat BÜYÜK görünür ama mutlak insidans düşüktür (kırsal 0.4/100 py); **ortalama ΔBMI (kg/m²) raporlanmadı** — bu kayıt ikame ΔBMI üretmez
- **Doz–yanıt (K4):** doz seviyesi yok (maruziyet ikili grup); varlık tertili 3 seviye: genel obezitede monotonik değil (orta 0.97, üst 0.79 — null); santralde üst tertilde yükselme (1.09 → 1.45)
- **Zaman seyri:** tek izlem noktası (5.2 yıl ortalama); eğri şekli yok — ara ölçümle hız (erken/kademeli) ayrıştırılamaz → **veri açığı**
- **Etki büyüklüğü (standardize):** hesaplanmadı (ikili sonlanım; yazar da vermedi)
- **Dropout / kayıp veri:** ~%5.5 kayıp + 33 ölüm (ölüm rekabet eden risk olarak modellenmedi); eksik değer <1%; ITT/per-protocol kavramı uygulanamaz (gözlemsel)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** cinsiyet-içi insidans sıralaması ("kentli kadın en yüksek genel, göçmen kadın en yüksek santral") yalnızca metin cümlesi, sayısız → kayda sayı olarak geçmedi; Supp Tablo 3 (kovaryatlara göre insidans) sayılarına bu kayıtta erişilemedi — web özetinde atıf var, değer yok

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 5.2 yılda kırsalda kalana göre göçmen ve kentlide genel obeziteye geçiş hızı ~8–9.5 kat yüksek (tam-düzeltilmiş IR'ler, CI alt sınırı >2.7); santral obezitede yalnızca göçmen grubunda anlamlı yükseklik (IR 1.95) korunuyor, kentli-kırsal farkı güven aralığı 1'i kapsıyor. Varlık/eğitim düzeltmesi IR'leri küçültmüyor (ham 6.01→ düzeltilmiş 8.19) → ölçülen SES, göç etkisini açıklamıyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) ortalama kaç kg/m² alındığını göstermiyor (ΔBMI yok); (ii) göçün İLK yılında hızlı sıçrama olduğunu göstermiyor (tek izlem noktası); (iii) çocuklukta göç vs yetişkin göç farkını göstermiyor (göç yaşı/süresi analizi yok); (iv) diyetin rolünü göstermiyor (diyet ölçülmedi — yazar da kabul ediyor); (v) kentli santral obezite fazlalığını göstermiyor (Model B'de ns).
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** zaman önceliği var (prevalanlar dışlandı, prospektif), karıştırıcı düzeltmeli, etki büyük ve iki kontrolle tutarlı; ancak randomizasyon yok, diyet ölçülmedi, rezidüel karıştırma açık → GEREKLİ/YETERLİ etiketi verilemez; salt KORELE de değil (yön, zaman sırasıyla ayrışıyor — yazarın "prospektif tasarım ters nedenselliği dışlar" cümlesi veri değil, tasarım notudur)
- **Ters nedensellik kontrolü (K7):** uygulanabilir — EVET, kısmen ayrıştırıldı: prevalan obezler insidans dışı → obezitenin göçü "seçmesi" insidans tahmininde yok; AMA (a) **varışta seçim (sağlıklı göçmen):** bu kohortta göç nedeni siyasi şiddet (ekonomik öz-seçimden daha az yanlı — yazarın tezi), yine de baseline'da göçmen obezitesi (%21.2) kırsalın (%2.5) çok üstünde → farkın ne kadarının göç-öncesi kent maruziyeti, ne kadarının seçim olduğu ayrışmadı; (b) **geri-dönüş seçilimi (salmon bias):** %94 temas + ölüm kaydı var, ancak baseline-sonrası göç statüsü değişimi analize alınmadı ("bazı katılımcılar göçmen olmuş olabilir, varyasyonlar analize alınmadı") → küçük, yönü belirsiz yanlılık penceresi açık; (c) **SES/diyet ayarı:** varlık+eğitim + aktivite + sigara/alkol düzeltildi (Model B), AMA diyet hiç ölçülmedi → SES kontrolü yapıldı, diyet kontrolü yapılamadı — rezidüel karıştırma başlıca zayıflık
- **İnsana çeviri mesafesi:** çeviri gerekmiyor (doğrudan insan kohortu, Peru bağlamı); genelleme sınırı: kırsal Ayacucho–gecekondu Lima ekseni; uluslararası sınır-ötesi göçe birebir taşınamaz; ölçüm yalnızca 30+ yaş yetişkin

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Perulu kentliler ve kırdan-kente göçmenler kırsal sakinlerine göre daha yüksek obezite insidansına sahip; yalnızca göçmenler santral obezitede daha yüksek riskte. Eğitim/varlık düzeltmesinden sonra obezite riski belirlemedi; göçmenlere yönelik obezite önlemleri öncelik olmalı." + mekanizma spekülasyonu: obezojenik kent çevresi (pasif ulaşım, hazır/fast-food maruziyeti ve pazarlaması, sağlıklı-sağlıksız fiyat makası), düşük fiziksel aktivite profili; diyetin rolünü ölçemediklerini kabul ediyorlar.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** insidans IR'leri iddiayı sayısal olarak taşıyor (Tablo 2); ANCAK (i) "SES belirlemedi" cümlesi yalnızca ölçülen varlık/eğitim için geçerli — diyet/çevre-SES etkileşimi ölçülmedi; (ii) "obezojenik çevre" mekanizması bu çalışmada ölçülmedi (aktivite düzeltmesi IR'yi düşürmedi, diyet yok) → mekanizma kısmı veri değil yorum; (iii) "hızlı gelişme (rapid development)" ifadesi tek izlem noktasıyla hız iddiası kuramaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** diyet paterni tamamen yok (yazar itiraflı); göç süresi/göç yaşı analizi yok (yaş yalnızca kovaryat, 30–39/40–49/50–59/≥60 — **çocuk vs yetişkin göç tablosu YOK**); baseline-sonrası statü değişimi modellenmedi; ölüm rekabet eden risk olarak ele alınmadı; kırsal yanıtta seçilim (baseline yanıt kırsalda yüksek, kentlide eğitimde yanıtlı-yanıtsız farkı — yazar itiraflı, eğitim analizini etkiler); tek izlem noktası → zaman eğrisi yok.
- **İstatistik sorunları:** genel obezite olay sayısı az (kırsal referansta insidans 0.4/100 py → CI'ler çok geniş: 2.72–24.67 ve 2.74–33.01 — alt sınır sağlam ama üst sınır belirsiz; güç düşük); çoklu karşılaştırma düzeltmesi yok; Tablo 2 tam-vaka n'leri (680/386) ile metindeki analiz n'leri (786/466) tutarsız görünüyor (tam-vaka kaybı açıklanmadı); urban santral IR CI sınırda (0.98–3.41) — örneklem biraz büyüse anlamlı olabilirdi (yazarın "küçük örneklem" itirafıyla uyumlu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** makalede fon beyanı bu kayda alınmadı (tam metin fon paragrafı taranmadı) → **kontrol edilmedi, açık bırakıldı**; tasarım seçiminde (çift kontrol, standart ölçüm) fon-yönlü bozulma belirtisi yok.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıtta aranmadı (tek-görev sınırı: ledger/sentez yok); alan notu: Hindistan Göç Çalışması (Ebrahim 2010, kesitsel) ve Tanzanya 1-yıllık izlem (Unwin 2010, ortalama BMI artışı) aynı yönde — yazarın tartışmasında atıflı, bu kayda sayı alınmadı (K12: derleme-atıf sayıya çevrilmedi).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** T277 lehte yön: kır→kent göçü sonrası obeziteye geçiş hızı, köken-kırsalın ~8 katı (5.2 yıl, tam-düzeltilmiş) — geçiş-hızı iddiasının en temiz prospektif dayanağı (iddia-defteri satır no bu kayda yazılmadı — deftere dokunma yasağı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "farkı yalnızca SES açıklar" — varlık+eğitim düzeltmesi etkiyi eritmedi (hatta büyüttü); "aktivite tek başına açıklar" — IPAQ düzeltmesi IR'yi düşürmedi
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (1) Rhodes CM et al. 2016, J Immigr Minor Health 18(6):1386–1391, PMID 26392397, DOI 10.1007/s10903-015-0278-x — Afrika kökenli mülteciler, ABD varış sonrası ΔBMI +1.7±2.9 (1.yıl, p<0.0001) ve +3.1±3.7 (5.yıl, p<0.0001), eşleştirilmiş bölgesel kontrolle farklı seyir (p=0.01); diyabet %1.0→%10.8, hipertansiyon %16.7→%21.6 — VARıŞ+İZLEM BMI'li en iyi uluslararası tamamlayıcı, ikinci aday; (2) HELIUS Amsterdam kohortu (BMJ Public Health 2025, n=10 484, ~6.3 yıl izlem) — genç (<50) Gana kökenli göçmende Hollandalı referansa ek +0.81 kg/m² BMI artışı (%95 CI 0.60–1.03), SES düzeltmeli — G1/G2 + yaş-tabakalı en iyi kuşak tamamlayıcısı; (3) RODAM-Pros kohort profili (BMJ Open 2022, DOI 10.1136/bmjopen-2022-067906) — Gana kır/kent/Amsterdam göçmeni prospektif çerçeve, BMI seyri için okunacak
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu kayda yazılmadı): (i) göç YAŞI (çocuk vs yetişkin) ve kentte GEÇEN SÜRE–yanıt eğrisi — bu makalede yok; (ii) ΔBMI ortalaması (kg/m²) ve ilk 1–2 yıl erken-hız ölçümü — tek izlem noktası yetmez; (iii) diyet + gıda-çevresi ölçümüyle SES×çevre ayrıştırması
