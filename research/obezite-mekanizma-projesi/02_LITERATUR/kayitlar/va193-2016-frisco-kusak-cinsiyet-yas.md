# ÇALIŞMA KAYDI — VA-193 göç gradyanı (kuşak × cinsiyet × yaş, ölçümlü)

## KÜNYE
- **Başlık:** One Size May Not Fit All: How Obesity Among Mexican-Origin Youth Varies by Generation, Gender, and Age
- **Yazarlar / yıl / dergi:** Frisco ML, Quiros S, Van Hook J / 2016 / Demography 53(6):2031–2043
- **DOI / PMID:** DOI 10.1007/s13524-016-0525-3 / PMID 27873221 / PMCID PMC5138860
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1–2 + Fig 1–2 sayıları alındı; 2026-11-04 doğrulandı)
- **Supplement okundu mu:** hayır (Online Resource 1 = kız-yaş grafiği, ham dosya indirilmedi; ana metin sonucunu veriyor: "kızlarda kuşak örüntüsü yaşa göre görece tutarlı")
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-193 tarama

## ARAMA KANITI (VA-193 protokolü)
- **Arama dizesi:** TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(generation OR duration OR "age at arrival")
- **Kaynak:** Europe PMC REST (`resultType=core`), tarih damgası 2026-11-04
- **Dönen sonuç sayısı:** hitCount = **179**
- **Seçim gerekçesi:** 179 sonuç içinden ÜÇLÜ kesişimi (kuşak × cinsiyet × yaş) ölçümlü BMI ile kesen TEK tasarımdır. Omurga-dışı (T277–T279'da Frisco yok); Buttenheim 2013'ün (Kaliforniya, 4–24 yaş) ulusal-NHANES + üç-eksen derinleştirmesidir.

## SINIFLANDIRMA
- **D kodu:** D3 (öneri) · **Gerekçe:** kesitsel insan epidemiyolojisi; sonlanım klinik ölçüm (NHANES mobil muayene merkezi, eğitimli teknisyen boy/kilo → yaş-cinsiyet BMI ≥95p). Öz-bildirim yok.
- **E kodu:** E1 (öneri; E4 alternatifi notta) · **Gerekçe:** kullanılan doz = gerçek göç-kuşak maruziyeti (G1 dış-doğumlu < G2 ABD-doğumlu/yabancı-hane < G3+ ABD-doğumlu/yerli-hane; sıralı ABD-maruziyeti) ; insanda ölçülen aralık = aynı havuz-içi kuşak gradyanı ; oran = kategorik (süre-doza çevrilemez → kuşak dozunun sayısallaşamaması E4'e düşürür; Menigoz 2016 kaydındaki E1-kuşak-dozu emsali izlendi).
- **İlgili katman(lar):** L1 (fenotip: çocukluk obezitesi) + L9 (göç maruziyeti / gelişimsel pencere)
- **İlgili hipotez kartı/kartları:** T277 göçmen obezite geçişi (S00.10) + gelişimsel-cinsiyet koşulluluğu
- **Rakip model bağlantısı:** M-DEV (birincil — kuşak doğal deneyi; "tek-beden epidemiyolojik paradoks" reddi) + M-CIM/M-NEAT (tartışmada geçen maruziyet-açıklamaları, ölçülmedi)

## TASARIM
- **Model sistemi:** insan popülasyonu; ABD Meksika kökenli 2–15 yaş çocuklar + ABD-doğumlu non-Hispanik beyaz; NHANES 7 dalga havuzu (1999/2000–2011/12)
- **n:** toplam 10.547 ; grup başına: beyaz 4.902 / G1 737 / G2 2.810 / G3+ 2.098 (erkek 5.311 / kız 5.236)
- **Süre:** kesitsel havuz (7 dalga); kuşak × cinsiyet × yaş karşılaştırması; boylamsal takip YOK
- **Maruziyet / müdahale:** kuşak tanımı — G1 = dış-doğumlu + yabancı-doğumlu hane-reisi; G2 = ABD-doğumlu + yabancı-doğumlu hane-reisi; G3+ = ABD-doğumlu + ABD-doğumlu hane-reisleri. SÜRE BANDI YOK; VARIŞ-YAŞI BANDI YOK (yaş = ölçüm-anındaki güncel yaş, 2–15).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ABD-doğumlu beyaz çocuklar (referans OR=1,000) + kuşak-içi çapraz karşılaştırma
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** kuşağa/cinsiyete/yaşa göre obezite odds (lojistik; ayarlı modelde: yaş-kuadratik + hane-reisi yaşı/eğitimi + gelir-yoksulluk-oranı + dalga-yılı + görüşme-dili + anne-doğum-yaşı + doğum-ağırlığı)
- **Ölçüm yöntemi:** NHANES klinik boy/kilo → CDC yaş-cinsiyet BMI persentili; obezite ≥95p. Gebe adölesanlar dışlandı.
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 yok)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (beyaz, ref) | Kuşak (ayarlı OR vs beyaz) | Mutlak fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| Obezite, ERKEK (ayarlı) | 1,000 (ref) | G1 1,905; G2 2,078; G3+ 1,498 | ham prevalans (iki cinsiyet): G1 %21,9 / G2 %22,5 / G3+ %20,0 / beyaz %14,0 | CI RAPORLANMAMIŞ; G1/G2/G3+ beyaza karşı p<0,05 (W); G2>G3+ p<0,05 (2v3); G1-G2 farkı ns | Tab 1 Panel 2 + App Tab 2 |
| Obezite, KIZ (ayarlı) | 1,000 (ref) | G1 1,076; G2 1,367; G3+ 1,340 | — | G1 beyaza karşı ns (tek ns hücre); G2/G3+ p<0,05 (W); kızlarda kuşaklar-arası fark ns | Tab 1 Panel 2 |
| Obezite, tüm çocuklar (ayarlı) | 1,000 | G1 1,497; G2 1,723; G3+ 1,429 | kuşak-farkı tüm-örneklemde ns (maskeleme) | tüm kuşaklar beyaza karşı p<0,05 | Tab 1 Panel 2 |
| Erkek yaş-etkileşimi (ayarlı olasılık) | beyaz yaş-eğrisi | G2 her test-yaşında beyazdan yüksek; G2>G3+ yalnızca ≥12 yaş; G1>beyaz yalnızca 9–12 yaş; 15 yaşta G1 ve G3+ beyaza yakınsar | erkek kuşak-açıklığı ≈0,13 olasılık-puanı (kızlarda ≈0,04) | yaş-noktaları 3/6/9/12/15; anlamlılık p<0,05 (Fig 2 üst-simgeleri) | Fig 2 |
| Kız yaş-etkileşimi | — | kuşak örüntüsü yaşa göre değişmez | — | ns (şekil yalnızca ek-kaynakta) | Online Resource 1 (metin-özeti) |

- **Eksen kapsamı (3 eksenden):** KUŞAK (G1/G2/G3+, hane-reisi-tabanlı) ✓ + SÜRE ✗ (yok) + VARIŞ-YAŞI ✗ (yok; yaş = güncel yaş 2–15, varış-yaşı değil) + CİNSİYET × YAŞ kesişimi ✓ (tasarımın derin ekseni)
- **Ölçüm türü:** ÖLÇÜLMÜŞ (NHANES MEC; öz-bildirim yok)
- **Dağılım ölçüsü:** OR lojistik; SE/GA raporlanmamış (anlamlılık p<0,05 üst-simgeleri W/1/2/3/G) ← ana istatistik zayıflık
- **Baz değer (baseline) ve mutlak ölçek:** ham obezite prevalansı — beyaz %14,0 / G1 %21,9 / G2 %22,5 / G3+ %20,0 (Appendix Tab 2)
- **Doz–yanıt (K4):** kuşak 3 kademe; MONOTON DEĞİL — erkeklerde G2 zirve (2,078 > G1 1,905 > G3+ 1,498); kızlarda kuşak-farkı yok (1,076–1,367 bandı, G1 ns)
- **Zaman seyri:** kesitsel havuz — yaş-eğrileri boylamsal yörünge DEĞİL (yazar uyarıyor); kohort-karışımı mümkün
- **Etki büyüklüğü (standardize):** erkek G2 OR 2,08 (orta-büyük); cinsiyet-içi kuşak açıklığı erkeklerde kızların ~3 katı (0,13 vs 0,04)
- **Dropout / kayıp veri:** madde-kayıp %8,4 (en çok gelir-yoksulluk-oranı %6,2) → Stata MI ile 10 imputasyon; dalga-havuzlama ağırlıklı
- **Raporlanan ama tabloda olmayan:** Fig 1 (ayarlı olasılık çubukları — sayısal değer etiketsiz, yön Tab 1 ile tutarlı); Fig 2 yaş-eğrileri (nokta-değerler etiketsiz)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) Üç-eksen kesişimi: kuşak etkisi cinsiyete ve (erkeklerde) yaşa koşullu. (ii) G1 KIZLAR paradoksa uyar (beyazla eş, OR 1,08 ns) ama G1 ERKEKLER uymaz (OR 1,91) — tek-cinsiyetli kuşak genellemesi yanlışlar. (iii) Erkek G2-zirve Creighton 2012'nin erişkin G2-zirvesiyle (OR 2,07) SAYISAL olarak örtüşür — bağımsız örneklemde kuşak-zirve yinelemesi. (iv) 15 yaş yakınsaması (G1/G3+→beyaz) yalnızca erkeklerde; kızlarda yaş-bağımsızlık.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Yaş-eğrisi boylamsal DEĞİL — "G2 erkekler 12'den sonra daha da şişmanlıyor" okunamaz; kesit-farkıdır. Akültürasyon ölçüsü YOK — mekanizma (maruziyet/ağırlık-kaygısı) yazarın kuramsal çerçevesi, test edilmedi.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** havuzlanmış kesitler; kuşak-sınıflaması hane-reisi üzerinden (%15 yanlış-sınıflama riski yazarın ACS hesabıyla; etkiyi KÖRELTİR → G2-G3+ farkı muhafazakâr).
- **Ters nedensellik (K7):** uygulanabilir değil; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** ABD-Meksika çocukları 1999–2012; güncel kohortlara (2012-sonrası varış dalgaları) taşınamaz; tek-köken (Meksika) — diğer kökenlere genelleme yok (yazar uyarıyor).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Etnik/kuşak obezite örüntüleri 'tek-beden' göç-sağlık açıklamasına uymaz"; cinsiyet + yaş, ABD-toplumuna-maruziyet ve ağırlık-kaygısı üzerinden riski koşullandırır; müdahaleler göçmen-haneli erkek çocuklara (özellikle ilkokul-ortaokul çağı G1/G2) hedeflenmeli.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** heterojenlik bulgusu veriyle uyumlu; ancak maruziyet/ağırlık-kaygısı MEKANİZMASI ölçülmedi (kuramsal); hedef-grup önerisi kesitsel yaş-farkına dayanır (boylamsal değil).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kesit-havuzda yaş = kohort-karışımlı; kuşak hane-reisi-doğumyerinden türetilmiş (ebeveyn-bağı doğrulanamaz; %15'e kadar yanlış-sınıflama → G2-G3+ farkı alt-sınır); akültürasyon/diyet/aktivite ölçüsü yok; 16–19 yaş dışlandı (doğum-ağırlığı verisi yok).
- **İstatistik sorunlar:** CI/SE RAPORLANMAMIŞ (yalnızca p<0,05 üst-simgeleri); Fig 1/Fig 2 nokta-değerleri etiketsiz (sayı-çekme yok); çoklu karşılaştırma düzeltmesi yok.
- **Finansman / çıkar çatışması (K11):** NIH R24/P01 demografi fonları (beyan yok; veriyi geçersiz kılmaz).
- **Tekrarlanabilirlik (K10):** NHANES kamusal veri (tekrarlanabilir); erkek-G2-zirve Creighton 2012 ile bağımsız-örneklem tutarlılığı gösterir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum işler) T277-S00.10 kuşak-zirve anomalisi (Creighton G2-zirvesinin çocukluk-örneğindeki yinelemesi) + cinsiyet-koşulluluğu (Buttenheim 2013'teki ergen-kız anomalisiyle aynı yönde: kızlarda kuşak-farkı sönük)
- **Bu çalışmanın zayıflattığı iddia(lar):** "kuşak etkisi tek-yönlü ve cinsiyetsizdir" + "G1 korumasızdır/geneldir" (G1-kız koruması paradosku kurtarır, G1-erkek çürütür)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Baker 2015 (göçmen-çocuk obezitesi, PMID 26111970, PMC4534321 — Frisco'nun dayandığı G2-kırılganlık kaynağı); Balistreri & Van Hook 2011 (aşırı-kilo yörüngeleri, ECLS-K ölçümlü); Harris 2009 (kuşak × cinsiyet, Add Health ölçümlü; PMID 19884593)
- **Açtığı veri açığı:** SÜRE bandı yok + VARIŞ-YAŞI bandı yok — kuşak-içi süre/varış-yaşı ayrıştırması yapılamaz; üçlü (kuşak × varış-yaşı × süre) tasarım hâlâ boş.
