# ÇALIŞMA KAYDI — Daepp 2019, 2009 WIC paket değişikliği kesintili zaman serisi (2–4 yaş, 2000–2014)

> VA-192 / T276 tamamlayıcı: Freedman 2017 WIC bebek kaydının (PMID 27965380) paket-ayrıştırma devamıdır — bu kayıt bebek değil 2–4 yaş WIC evrenindedir, pre/post kontrol tasarımı için alınmıştır.

---

## KÜNYE
- **Başlık:** WIC Food Package Changes: Trends in Childhood Obesity Prevalence
- **Yazarlar / yıl / dergi:** Daepp MIG, Gortmaker SL, Wang YC, Long MW, Kenney EL / 2019 / Pediatrics 143(5):e20182841
- **DOI / PMID:** 10.1542/peds.2018-2841 / PMID 30936251 (PMCID PMC6565338)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin + Tablo 1–2 + Figür 1; Europe PMC ile künye doğrulandı, 2026-11-04)
- **Supplement okundu mu:** kısmen (Supplemental Information: model spesifikasyonu + Suppl Tablo 3–4; dosya doğrudan açılmadı, sonuçları ana metinde özetli)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192

## SINIFLANDIRMA
- **D kodu:** D9 (ekolojik kesintili zaman serisi, eyalet-düzeyi tekrarlı kesitsel; yarı-deneysel, kontrol = kesinti-öncesi karşı-olgusal trend)
- **E kodu:** E1 · **Gerekçe:** WIC-PC idari sensüsünde eğitimli personelle ölçülmüş boy + ağırlık → CDC BMI-for-age; öz-bildirim yok
- **İlgili katman(lar):** L1 (fenotip)
- **İlgili hipotez kartı/kartları:** S00.9 (tamamlayıcı WIC evreni); H20 (formül/emzirme dönemiyle örtüşen düşüş — bu kayıt 2–4 yaşta test eder)
- **Rakip model bağlantısı:** M-DEV (gelişimsel pencere politika testi)

## TASARIM
- **Model sistemi:** WIC-PC sensüsü, 2–4 yaş WIC katılımcıları, 49 eyalet (Hawaii veri-kalite gerekçesiyle hariç), 2000/2004/2008/2010/2012/2014 dalgaları
- **n:** 294 eyalet-yıl gözlemi; dalga başına toplam 2.253.471 (2000) → 3.152.137 (2012) çocuk
- **Süre:** 2000–2014 kesitsel tekrar (kesinti: 2009 paket revizyonu)
- **Maruziyet / müdahale:** 2009 WIC gıda paketi revizyonu (meyve-sebze nakit kuponu eklendi; meyve suyu yarıya; 2–4 yaşa az yağlı süt; rafine yerine tam tahıl; peynir azaltıldı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** WIC-dışı kontrol grubu YOK (yazarların gerekçesi: düşük gelirli çocukların çoğu WIC'te → uygun kontrol bulunamadı; NHANES 2–5 yaş serisi tartışmada dışsal kıyas olarak anılıyor). Kontrol = kesinti-öncesi trendin karşı-olgusal uzantısı + eyalet sabit/rastgele etkileri
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** eyalet-düzeyi obezite prevalansı (CDC cinsiyete-özgü BMI-for-age ≥95. persentil) + kesinti-sonrası eğim değişimi
- **Ölçüm yöntemi:** ölçülmüş ağırlık/boy → CDC 2000 büyüme eğrileri
- **Kayıt (registry) no ve protokol uyumu:** yok (idari sensüs; düzey-değişkeni anlamsız çıkıp modelden çıkarıldı — K9 notu)

### Tasarım kontrol listesi
- Segmentli lineer regresyon: yıl (2009-merkezli) + post-2009 göstergesi + eğim-değişimi etkileşimi; eyalet rastgele etkileri (Hausman testi sabit-vs-rastgele farkını reddetmedi)
- Karıştırıcı kontrolleri: ırk-etnisite kompozisyonu + çocuk yoksulluğu (anchored SPM, 0–17 yaş); keşifsel: makrozomi + 4-yıl gecikmeli maternal prepregnancy obezitesi (yalnızca tam verili eyaletler + çoklu atama)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 2000 | 2008 | 2010 | 2014 | Mutlak fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|
| Obezite prevalansı, eyalet ortalaması (CDC ≥95.) | %12.92 (SD 2.40) | %15.13 (SD 2.19) | %15.24 (SD 2.24) | %14.24 (SD 2.27) | 2000→14: +1.32 puan | dalga farkı p<.001 (ANOVA) | Tablo 1 |
| Kesinti-öncesi eğim (ham, Model 1) | — | — | — | — | +0.26 puan/yıl | GA +0.22–+0.31, p<.001 | Tablo 2 |
| Eğim değişimi (ham) | — | — | — | — | −0.55 puan/yıl | GA −0.66–−0.43, p<.001 | Tablo 2 |
| Kesinti-öncesi eğim (ayarlı, Model 2) | — | — | — | — | +0.23 puan/yıl | GA +0.17–+0.29, p<.001 | Tablo 2 |
| Eğim değişimi (ayarlı) | — | — | — | — | −0.57 puan/yıl | GA −0.69–−0.44, p<.001 | Tablo 2 |
| Kesinti-sonrası net eğim (ayarlı) | — | — | — | — | −0.34 puan/yıl | — (türetilmiş) | Abstract + metin |
| Makrozomi (>4000 g, % WIC) | %13.22 | %6.49 | %6.62 | %6.41 | düşüş sonra plato | p<.001 | Tablo 1 |
| Yüksek maternal prepregnancy BMI (≥29.1, 4-yıl gecikmeli) | %21.95 | %28.55 | %29.96 | %32.22 | +10.3 puan | p<.001 | Tablo 1 |
| Çocuk yoksulluğu (SPM) | %15.83 | %14.14 | %14.39 | %14.97 | ~düz | p=.412 | Tablo 1 |

- **Dağılım ölçüsü:** eyalet-ortalaması ± SD; model katsayıları %95 GA
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2000 %12.92 → 2008 %15.13 (kesinti öncesi +2.2 puan birikmiş artış); 2010 %15.24 → 2014 %14.24 (−1.0 puan)
- **Doz–yanıt (K4):** yok (tek kesinti; eyalet-uygulama heterojenliği Figür 1'de görsel, sayısal doz yok)
- **Zaman seyri:** artış 2008–2010'da durdu, düşüş 2010–2014'te; düzey-sıçraması değişkeni anlamsız → modelden çıkarıldı (kademeli eğim kırılması, ani düşme değil)
- **Etki büyüklüğü (standardize):** ICC 0.78 (ham) → 0.75 (ayarlı): varyansın ~3/4'ü eyalet-arası; sosyodemografi eyalet farkını neredeyse hiç açıklamadı
- **Dropout / kayıp veri:** makrozomi/maternal-BMI değişkenlerinde eyalet-yıl gözlemlerinin %45.1'i eksik (yalnızca 41 eyalet ≥2 zaman noktası) → keşifsel analiz + 20 veri-seti çoklu atama (MICE); sonuç "hafif zayıflama, katkı küçük" (Suppl Tablo 3–4)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** 49 eyaletin her birinde kırılma-öncesi/sonrası uyum çizgileri (Figür 1); Büyük Durgunluk'tan en çok etkilenen eyaletlerde (FL, NV, AZ, CA) heterojenlik kanıtı yok (metin)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** WIC 2–4 yaş evreninde obezite trendi 2009 kesintisinde KIRILDI: +0.23 puan/yıl artış → −0.34 puan/yıl azalış (eğim değişimi −0.57, GA −0.69–−0.44). Irk/yoksulluk kompozisyonu ve makrozomi/maternal-BMI bu kırılmayı açıklamıyor. Freedman 2017'nin bebek düşüşüyle (2010–14) yön ve zaman olarak tutarlı — iki bağımsız WIC kesiti aynı kırılmayı veriyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** paketin NEDEN olduğunu göstermiyor — ITS karşı-olgusal trend kontrolüdür, maruziyet-mekanizma ölçümü yok (bireysel alım/harcama verisi yok); Büyük Durgunluk eşzamanlı (yazarlar SPM + eyalet deseniyle savundu ama kalıntı karıştırma dışlanamaz); 2–4 yaş sonucu bebeğe (0–24 ay) taşınamaz.
- **Nedensellik etiketi (K6):** KATKILI (yarı-deneysel ITS, kontrolsüz) · **Gerekçe:** kesinti-öncesi trend kontrolü var ama WIC-dışı eşzamanlı kontrol grubu yok; mekanizma ölçümü yok
- **Ters nedensellik (K7):** düşük — dönem etkisi bireysel ters nedensellikten etkilenmez; ama kayıt-kompozisyonu değişimi (Durgunlukla yeni katılanlar) karıştırıcıdır, kısmen kontrol edildi
- **İnsana çeviri mesafesi:** doğrudan insan; evren kısıtı (düşük gelirli WIC) not edilmeli

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "The 2009 WIC food package change may have helped to reverse the rapid increase in obesity prevalence among WIC participants observed before the food package change." + "Changes in sociodemographic and other obesity risk factors did not account for this change."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "may have helped" temkinli ifadesi veriyle orantılı; ama Discussion'daki NHANES kıyası ("2–5 yaşta 2003–04'ten beri net trend yok") dışsal kontrol gibi okunmamalı — farklı evren/tanım

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** WIC-dışı kontrol grubu yok (yazarların kendi ana sınırlılığı); evren WIC ile sınırlı, ulusala genellenemez; 2000/2004 ırk verisi farklı kaynaktan (yüksek korelasyon raporlu ama ölçüm-kaynak değişimi); makrozomi tanım/ölçüm değişimi şüphesi (2000 %13.22 → 2008 %6.49 keskin düşüş idari tanı değişimi olabilir — yazarlar CDC Wonder ile duyarlılık yaptı)
- **İstatistik sorunlar:** eyalet-yıl n=6 zaman noktası (eğim kırılması 2 noktaya dayanıyor: 2010–14); keşifsel maternal analizde %45 eksik veri; minik farklar devasa n ile anlamlı (pratik anlamlılık mutlak puanla okunmalı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NSF Graduate Fellowship + JPB Foundation + NIH R01CA172814; çıkar çatışması yok
- **Tekrarlanabilirlik (K10):** Pan 2016 (MMWR) + Pan 2018 (JAMA Pediatr, şiddetli obezite 2–4 yaş) aynı WIC-PC verisinde 2010–14 düşüşünü bağımsız raporluyor; Chaparro AJCN 2019 (PMID 31011750, paywall) LA County bireysel-doz tasarımıyla aynı yönde sonuç veriyor — tam metin erişilince doğrulanacak

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** S00.9 WIC tamamlayıcı seri (1113'ün paket-ayrıştırmalı devamı; yeni satır no main session atar)
- **Bu çalışmanın zayıflattığı iddia(lar):** "2000'ler WIC artışı paketten bağımsız sürdü" öncülü
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Chaparro CM ve ark. AJCN 2019 (PMID 31011750, bireysel doz-kontrol: tam-doğumdan vs geç-katılım); Chaparro CM ve ark. Pediatr Obes 2019 (PMID 30942561, cinsiyet × başlangıç-WHZ modifikasyonu); Anderson CE ve ark. BMC Public Health 2020 (PMID 32404069, gıda-çevresi modifikasyonu, açık erişim); Tester JM ve ark. Pediatrics 2016 (PMID 27244804, diyet-kalite mekanizması)
- **Açtığı veri açığı:** VA-192 (2009 paketinin BEBEK 0–24 ay weight-for-length'e ayrıştırılmış etkisi + WIC-dışı eşzamanlı kontrol)
