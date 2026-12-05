# ÇALIŞMA KAYDI — Yau 2022, TfL HFSS reklam yasağı (kontrollü kesintili zaman serisi)

## KÜNYE
- **Başlık:** Changes in household food and drink purchases following restrictions on the advertisement of high fat, salt, and sugar products across the Transport for London network: A controlled interrupted time series analysis
- **Yazarlar / yıl / dergi:** Yau A, Berger N, Law C, Cornelsen L, Greener R, Adams J, Boyland EJ, Burgoine T, de Vocht F, Egan M, Er V, Lake AA, Lock K, Mytton O, Petticrew M, Thompson C, White M, Cummins S / 2022 / PLoS Med 19(2):e1003915
- **DOI / PMID:** 10.1371/journal.pmed.1003915 / PMID 35176022 (Europe PMC 2026-11-04 doğrulandı)
- **Tam metne erişildi mi:** evet (PLOS açık erişim; Fig 3 + Tablo 2–3 sayıları alındı)
- **Supplement okundu mu:** hayır (doğrudan açılmadı; S1 Fig / S8–S10 / S12–S20 tabloları ana metin içinden atıflı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literatür-altajanı

## SINIFLANDIRMA
- **D kodu:** D9 (öneri — kontrollü kesintili zaman serisi; D9 içinde en güçlü alt-tip: coğrafi kontrol + falsifikasyon) — ana oturum hakemliğinde
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gerçek popülasyon reklam maruziyeti (politika); insanda ölçülen aralık = kendisi (yapay doz yok)
- **İlgili katman(lar):** L1 (alım — satın alma, alım vekili), L3 (ödül/davranış — reklam maruziyet yolu)
- **İlgili hipotez kartı/kartları:** (ana oturum atar)
- **Rakip model bağlantısı:** M-OBS (gözlemsel politika değerlendirmesi; obeziteye giden alım basamağını test eder)

## TASARIM
- **Model sistemi:** insan hanehalkı; Londra (müdahale) + Kuzey İngiltere (kontrol); Kantar FMCG paneli; ana alışverişçi %71.6/%74.3 kadın
- **n:** toplam 1.970 hane (Londra 977; kontrol 993) · 5.089.988 paket (95.413 ürün) · 139.193 hane-hafta gözlemi (haftalık raporlama ort. 70.7 [SS 8.7])
- **Süre:** 18 Haz 2018 – 29 Ara 2019; 36 hafta pre + 44 hafta post; politika 25 Şub 2019'da yürürlükte
- **Maruziyet / müdahale:** TfL ağında HFSS ürün reklam yasağı (UK FSA Nutrient Profiling Model ≥4 gıda / ≥1 içecek; çikolata/şekerleme kategorisi fiilen tam yasak = en yüksek doz)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Kuzey İngiltere haneleri (coğrafi kontrol; Londra'ya uzaklık → taşma riski düşük); counterfactual = Londra pre-trendinin ekstrapolasyonu + kontrolün post-değişimi
- **Randomizasyon:** yok (doğal deney) · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** HFSS ürünlerden haftalık hane enerji alımı (kcal) + yağ/doymuş yağ/şeker/tuz + paket sayısı (protokol ISRCTN 19928803)
- **Ölçüm yöntemi:** barkod tarayıcılı ev-içi satın alma kaydı (alım vekili; ev-dışı tüketim YOK); besin verisi Kantar (%11–19.6 impute, önceki çalışmadan)
- **Kayıt (registry) no ve protokol uyumu:** ISRCTN 19928803; takip 12 aydan 10 aya indirildi (COVID-19 erken dönemi bulaşını önlemek için — yazarda belgeli)

### Tasarım kontrol listesi
- İnsan politikası çalışması; hayvan/hücre listeleri uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (Londra pre → post, ham ort) | Müdahale-etkisi (counterfactual'a göre fark) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| HFSS enerji (kcal/hane/hafta) | 14.199,7 → 13.990,8 (kontrol: 15.776,6 → 15.697,3) | −1.001,0 | −1.001,0 kcal | −%6,7 | %95 CI −1.546,0 ila −456,0 (göreli %3,2–10,1) | Fig 3, Tab 3 |
| HFSS yağ (g/hane/hafta) | — | −57,9 | −57,9 g | — | %95 CI −93,7 ila −22,1 | Tab 3 |
| HFSS doymuş yağ (g) | — | −26,4 | −26,4 g | — | %95 CI −40,4 ila −12,4 | Tab 3 |
| HFSS şeker (g) | — | −80,7 | −80,7 g | — | %95 CI −120,1 ila −41,4 | Tab 3 |
| HFSS tuz (g) | — | −2,2 (AD) | — | — | %95 CI −9,8 ila 5,4 | Tab 3 |
| HFSS paket sayısı | — | −0,7 | −0,7 paket | — | %95 CI −1,2 ila −0,2 | Tab 3 |
| Çikolata/şekerleme enerji | — | −317,9 | −317,9 kcal | −%19,4 | %95 CI −435,8 ila −200,0 (göreli −%25,4 ila −13,4) | metin + Tab 3 |
| Çikolata yağ / doymuş yağ / şeker / tuz | — | −13,1 / −8,7 / −41,4 / −0,2 g | — | — | sırasıyla CI: −18,8/−7,5; −11,7/−5,7; −55,4/−27,4; −0,2/−0,1 | metin |
| Puding/bisküvi enerji | — | −198,3 | −198,3 kcal | — | %95 CI −389,7 ila −6,9 | metin |
| Puding/bisküvi tuz | — | −0,4 g | — | — | %95 CI −0,8 ila −0,1 | metin |
| Şekerli içecek enerji | — | +19,6 (AD) | — | — | %95 CI −14,0 ila 53,3 | metin |
| Şekerli tahıl enerji | — | +4,1 (AD) | — | — | %95 CI −88,7 ila 96,8 | metin |
| Tuzlu atıştırmalık enerji | — | +61,1 (AD) | — | — | %95 CI −20,3 ila 142,5; tuz +0,4 (%95 CI 0,1–0,7) | metin |

- **Dağılım ölçüsü:** marjinal ortalamaların %95 CI'si (2-parçalı model: logit + gama/negatif binom; hanede kümelenmiş sağlam SH)
- **Baz değer (K8):** Tablo 2 ham ortalamalar yukarıda; politika ETKİSİ counterfactual'a göreli — mutlak azalma değil, seküler artışın frenlenmesi (yazarın kendi çerçevesi)
- **Doz–yanıt (K4):** kategori-içi doz gradyanı: tam yasaklı çikolata −%19,4 > kısmi muafiyetli kategoriler (içecek/tahıl AD) — politika dozuyla uyumlu örüntü
- **Zaman seyri:** son post-haftadaki göreli azalma ilk post-haftadakinden büyük (S10); 44 hafta sürdürülebilirlik test edildi
- **Etki büyüklüğü (standardize):** raporlanmadı; ham ölçek: ~1.000 kcal/hane/hafta ≈ hane başına ~140 kcal/gün satın alma farkı
- **Dropout / kayıp veri:** hane-haftaların %11,7'sinde rapor yok → düşürüldü (rastgele varsayıldı; düzenli raporlayan alt örnek S15'te sonuç aynı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** S10 (ilk/son hafta), S12–S14 (SEP/çocuk/BMI alt grupları — betimsel, AD), S15–S20 duyarlılık sayıları çıkarılmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Dış-mekân HFSS reklam yasağı, kontrol-bölgeli CITS'te ev-içi HFSS satın alımında counterfactual'a göre −%6,7 enerji farkı üretti; etki yasak dozunun en yüksek olduğu çikolata kategorisinde yoğunlaştı (−%19,4).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Mutlak satın alma AZALMADI — iki bölgede de seküler artış sürdü, politika büyümeyi frenledi. (ii) Alım/BMI ölçülmedi — satın alma = alım vekili; obezite etkisi GÖSTERİLMEDİ, yalnızca ima zincirinin ilk basamağı. (iii) Şekerli içeceklerde etki yok (SDIL vergisiyle karışık dönem).
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** kontrol-bölgeli CITS + temporal falsifikasyon (sahte tarih 24 Eyl 2018 → etki yok, S17) + doz-uyumlu kategori örüntüsü; ama randomizasyon yok, ev-dışı alım kör nokta
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (politika → satın alma yönü; bireysel ters nedensellik tasarım dışı); bölgesel karıştırıcılar kontrol grubuyla dengeleniyor
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu; Londra–Kuzey İngiltere genellenebilirliği sınırlı; ev-dışı + 44 hafta sonrası bilinmiyor

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "HFSS reklam kısıtlamaları HFSS satın alımını azaltma aracı olarak destekleniyor"; politika obezite stratejilerine kanıt sunuyor.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** satın alma → alım → BMI zincirinin ikinci ve üçüncü basamağı ölçülmedi; yazar "satın alma alımın doğru tahmincisidir" varsayımına dayanıyor (tek atıf)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ev-dışı satın alma yok; hacim ölçülmedi (paket = tarama birimi); besin verisinde %11–19,6 impute; kayıp hane-haftalar rastgele varsayıldı; kontrol grubu demografik olarak birebir eşleşmiyor (SEP/BMI/ulaşım farkları — modele ayarlı)
- **İstatistik sorunları:** çikolatada pre-dönem paralel-trend ihlali (erken haftalar; 19 Kas 2018'den itibaren paralel — S9; kısıtlı pencerede büyüklük benzer); alt grup analizleri güçsüz (betimsel)
- **Paralel-trend notu (kayıt zorunluluğu):** London×time etkileşimi çikolata hariç tüm sonlanımlarda AD (S1 Fig, S8 Tablo); çikolatada erken sapma + kısıtlı-pencere duyarlılığı aynı büyüklükte
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIHR School for Public Health Research + MRC/CEDAR; JA, PLOS Medicine Akademik Editörü (beyan edilmiş)
- **Tekrarlanabilirlik (K10):** veri Kantar anlaşmasıyla paylaşılamıyor (bağımsız tekrar kısıtlı); Quebec fast-food reklam çalışması (%13 satın alma düşüşü) yön-uyumlu dış tekrar

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Meiksin 2021 (uygulama süreci, PMID 34776289); Thompson 2021 (medya temsili, PMID 34141852); Thomas 2022 (sağlık-ekonomik model, PMID 35897076)
- **Açtığı veri açığı:** 44 hafta sonrası kalıcılık + ev-dışı alım + BMI sonlanımlı reklam-yasağı doğal deneyi yok
