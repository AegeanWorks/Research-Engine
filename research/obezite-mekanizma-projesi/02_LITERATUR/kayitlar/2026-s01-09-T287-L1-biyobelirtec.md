# T287 VA-188 · L1 Biyobelirteç Taraması — Fruktoz / Üriner Şeker Validasyonu + Adipozite Ayrımı

- **Sorgu (Europe PMC REST + web):** `TITLE_ABS:(fructose AND (biomarker OR "urinary fructose" OR urine)) AND TITLE_ABS:(intake OR valid* OR adiposity OR obesity)`
- **Tarih damgası:** 2026-11-04 (tekrarlanabilir) · **Europe PMC hitCount:** 213 (ilk 25 tarandı, `pageSize=25&resultType=core`)
- **Seçim ilkesi:** validasyon çalışmaları + prospektif-BMI kohortları öncelikli; her kayda validasyon sayısı (r/ICC + CI, 24h vs spot) ve **alım-korelasyonu vs adipozite-öngörüsü AYRIMI** yazıldı.
- **Sorgu kısıtı notu:** Klasik kurucu çalışma Tasevska 2005 (PMID 15894688, başlıkta "consumption" geçtiği için katı TITLE_ABS ikinci bloğuna takılmaz) doğrudan hit vermez; zincir 2021 AZ besleme + 2022 taşınabilirlik (Freedman EPI-21-1293) üzerinden kuruldu.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T287-L1 taraması

---

## KAYIT 1/3 — 24h altın standart (US besleme, kalibre denklem)

## KÜNYE
- **Başlık:** Investigating the performance of 24-h urinary sucrose and fructose as a biomarker of total sugars intake in US participants – a controlled feeding study
- **Yazarlar / yıl / dergi:** Tasevska N, Sagi-Kiss V, Palma-Duran SA, Barrett B, Chaloux M, Commins J, O'Brien DM, Johnston CS, Midthune D, Kipnis V, Freedman LS / 2021 / Am J Clin Nutr 114(2):721–730
- **DOI / PMID:** 10.1093/ajcn/nqab158 / PMID 34036321 · PMCID PMC8326031
- **Tam metne erişildi mi:** evet (PMC açık erişim) · **Supplement okundu mu:** evet (katılımcı akış şeması + MSPE eki kontrol edildi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T287-L1

## SINIFLANDIRMA
- **D kodu:** D3 (insanda kontrollü besleme altında biyobelirteç validasyonu)
- **E kodu:** E3 (gözlemsel aralıkta kalibrasyon; doz uygulanmadı) · **Gerekçe:** 15-gün gözlenen total şeker ort. ~109 g/gün (Tab 2 medyan), ABD popülasyon aralığı içi; oran ~1 kat
- **İlgili katman(lar):** L1 (alım ölçümü / ölçüm hatası düzeltmesi)
- **İlgili hipotez kartı/kartları:** H03 (fruktoz–adipozite; ölçüm kolu)
- **Rakip model bağlantısı:** M-EBM (ölçüm-hatası düzeltilmiş enerji dengesi testine zemin)

## TASARIM
- **Model sistemi:** insan; 18–70 yaş, %56 kadın, Phoenix metro; BMI<35 dahil
- **n:** toplam 98 (≥1 geçerli 24h idrar) ; grup başına yok (tek-kol besleme) ; **biyolojik replikat** 8 ardışık-olmayan 24h idrar/katılımcı (PABA + kaçırılan void kriteriyle %25 dışlama) / teknik replikat 2 (enzimatik spektrofotometre, duplike)
- **Süre:** 15 gün kontrollü besleme (alışılmış diyet taklidi, metabolik mutfak)
- **Maruziyet / müdahale:** doz uygulanmadı; gözlenen alışılmış total şeker alımı (NDS-R)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (validasyon tasarımı); PABA ile idrar tamlığı kontrolü
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** log 24uSF (üriner sükroz+fruktoz) ↔ log total şeker ilişkisi + kalibre denklem
- **Ölçüm yöntemi:** idrar sükroz/fruktoz enzimatik kolorimetrik (Boehringer Mannheim; LoD fruktoz 0.4 / sükroz 2 mg/L; CV %2.4–6.0); diyet NDS-R tartılı artık yöntemi
- **Kayıt (registry) no ve protokol uyumu:** klinik deney değil (ASU IRB); sonlanım kayması yok (K9 temiz)

### Tasarım kontrol listesi
- İnsan validasyon çalışması (hayvan/hücre listesi uygulanmaz)

## VERİ  ⟵ *sayılar; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| log 8-gün ort. 24uSF ↔ log 15-gün ort. total şeker (between-person r) | — | r = 0.68 | — | — | p<0.05 (anlamlı bildirildi) | Results §1 + Fig 2 efsanesi |
| Aynı ilişki tek-gün biyobelirteçle | — | r = 0.56 | — | — | — | Results §1 |
| Ekskresyon oranı | — | total şekerin %0.046'sı idrarda (sükroz %0.042, fruktoz %0.11) | — | — | — | Results §1 |
| Karışık model marjinal R² (total şeker + cinsiyet + log yaş) | — | R² = 0.56; diyet tek başına R² = 0.52 (β = 1.027 ± 0.038, p<0.0001); cinsiyet p=0.0002, yaş p=0.002 | — | — | yukarıda | Results §2 |
| Kalibre biyobelirteç ↔ gerçek usual alım r (1 ölçüm / 2 / 4 tekrar) | — | 0.59 / 0.67 / 0.74 (uzak aralıklı 4: 0.76); gözlenen 15-gün ort. ile 4 tekrarda r = 0.75 (Fig 2C) | — | — | 5-kat CV: 0.50/0.57/0.62 | Results §4 + Fig 2A–C |
| MSPE (usual alıma karşı; 1 / 2 / 4 tekrar) | — | 0.40 / 0.26 / 0.17 (4 tekrarda %51 üst / %34 alt hata bandı; tekte %88 üst / %47 alt) | — | — | SE Tab 3 | Tab 3 |

- **Dağılım ölçüsü:** ana ilişki log-ölçekte; Tab 2 medyan (IQR); Tab 3 MSPE (SE)
- **Baz değer (baseline) ve mutlak ölçek:** 15-gün total şeker medyan ~109.4 g/gün; 24uSF ort. ~50.7 mg/gün (Tab 2)
- **Doz–yanıt (K4):** doz uygulanmadı (gözlemsel aralık); monotoniklik test edilmedi
- **Zaman seyri:** 15-gün habitual pencere; tek-gün r (0.56) < 8-gün r (0.68) → tekrar sayısı kritik
- **Etki büyüklüğü (standardize):** r = 0.68 (8-gün) / kalibre r = 0.76 (4 tekrar)
- **Dropout / kayıp veri:** 113 kayıttan 100 tamamladı; 795 idrarın %25'i PABA/void kriteriyle dışlandı; duyarlılık: dışlananlarda log-öngörü yanlılığı 0.0096 (<%1) → sonuç değişmedi
- **Raporlanan ama yalnızca figürden okunabilenler:** Fig 1 Bland–Altman: ortalama fark ~0, fark alım büyüklüğüne göre değişmiyor (sistematik hata yok); Fig 2 %95 elipsler

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 24uSF, total şeker alımının US popülasyonunda da ana belirleyicisi (varyansın %52'si diyet); kalibre denklem grup ortalamasını yansız yakalar (4.79 vs 4.69 log).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Birey-düzeyi yansızlık göstermez (tek idrarda MSPE 0.40); **adipoziteyi öngördüğünü göstermez** — sonlanım alımdır, BMI modelde prediktör bile değil (elendi).
- **Nedensellik etiketi (K6):** KORELE (ölçüm-aracı validasyonu; maruziyet atanmadı) · **Gerekçe:** besleme kontrollü ama şeker dozu randomize edilmedi.
- **Ters nedensellik kontrolü (K7):** bu kayıt için uygulanabilir değil (sonlanım alım); BMI'nin biyobelirteç-diyet ilişkisini değiştirmediği duyarlılıkta tutarlı (BMI alt-grup katsayıları benzer — Freedman 2022 tamamlayıcı kanıt).
- **İnsana çeviri mesafesi:** doğrudan insan; sınır: gıda kompozisyon tablosuna bağımlı gözlenen alım (ilişkili hata riski), tek mutfak/Phoenix popülasyonu.

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** 24uSF total şekerin prediktif biyobelirteci olarak doğrulandı; kalibrasyon alt-çalışmalarında FFQ düzeltmesinde kullanılabilir; tek idrar yerine ≥4 tekrar önerilir.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** birey-düzeyi MSPE genişliği yazarlarca da vurgulandı (kalibrasyon alt-çalışması ~1.7× büyütülmeli) — iddia grup-düzeyde sınırlı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** gözlenen alım NDS-R kompozisyon verisine bağımlı (özellikle işlenmiş gıdalarda imputasyon %24–48); tek merkez.
- **İstatistik sorunlar:** R² model-seçim verisinden (iyimserlik payı); çoklu karşılaştırma düzeltmesi yok.
- **Finansman / çıkar çatışması (K11):** NCI U01; beyan edilen çatışma yok (veriyi geçersiz kılmaz).
- **Tekrarlanabilirlik (K10):** UK 3-besleme + AZ bağımsız doğrulama var (Freedman 2022: UK log-katsayı 0.99 vs AZ 1.03, p=0.67; MSPE 0.27 vs 0.28) — taşınabilirlik bağımsız tekrarda tuttu.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** 24h-idrar sükroz+fruktoz total şeker alımının altın-standart objektif ölçüsüdür (L1).
- **Bu çalışmanın zayıflattığı iddia(lar):** tek spot/gece idrarının eşdeğer olduğu; öz-bildirimin yeterli olduğu.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Tasevska 2005 (kurucu doz-yanıt r=0.888/0.841); Freedman 2022 CEBP (taşınabilirlik); Lang 2023 EPIC-Norfolk (prospektif diyabet + BMI aracılığı %16–22).
- **Açtığı veri açığı:** fruktoz-spesifik (total şekere karşı sükroz+fruktoz toplamı) ayrıştırması yapılmadı — fruktoz payı ayrıca kalibre edilmedi.

---

## KAYIT 2/3 — Spot tavan (aynı kohortta PM/EVE; 24h yerine geçmez)

## KÜNYE
- **Başlık:** Urinary Sucrose and Fructose From Spot Urine May Be Used as a Predictive Biomarker of Total Sugar Intake–Findings From a Controlled Feeding Study
- **Yazarlar / yıl / dergi:** Tasevska N, Palma-Duran SA, Sagi-Kiss V, Commins J, Barrett B, Kipnis V, Midthune D, O'Brien DM, Freedman LS / 2023 / J Nutr 153(6):1816–1824
- **DOI / PMID:** 10.1016/j.tjnut.2023.04.002 / PMID 37030594 · PMCID PMC10308266
- **Tam metne erişildi mi:** evet (PMC açık erişim) · **Supplement okundu mu:** evet (mmc1 akış şeması)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T287-L1

## SINIFLANDIRMA
- **D kodu:** D3 (aynı 15-gün besleme kohortunda spot-idrar validasyonu; n=100)
- **E kodu:** E3 (gözlemsel aralık; oran ~1 kat) · **Gerekçe:** 2 spot-günü total şeker medyan ~109.3 g/gün ≈ 15-gün ~109.7 g/gün (Tab 1)
- **İlgili katman(lar):** L1
- **İlgili hipotez kartı/kartları:** H03 (ölçüm kolu)
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Model sistemi:** insan; 19–68 yaş, %55 kadın, %78 beyaz; Kayıt 1 ile aynı besleme protokolü
- **n:** toplam 100 ; 2 çoklu-spot günü/katılımcı (752 geçerli timed void; günde ort. erkek 7 / kadın 8 void)
- **Süre:** aynı 15-gün besleme içinde 2 rastgele spot-günü
- **Maruziyet / müdahale:** doz yok; gözlenen total şeker
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok; 4 standart timed void (AM 08:30–12:30 / PM 12:31–17:30 / EVE 17:31–12:00 / ND 04:00–12:00, NHANES zamanlaması)
- **Randomizasyon:** spot günleri rastgele · **Körleme:** belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** spot uSF → öngörülen 24uSF → kalibre total şeker
- **Ölçüm yöntemi:** aynı enzimatik assay + kreatinin (Cobas C111 Jaffe, duplike CV %1.7)
- **Kayıt (registry) no ve protokol uyumu:** klinik deney değil; sonlanım kayması yok

### Tasarım kontrol listesi
- İnsan validasyon çalışması

## VERİ  ⟵ *sayılar; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 2-gün ort. spot uSF ↔ 24uSF partial r (kreatinin+yaş+cinsiyet+BMI düzeltmeli): EVE tek / PM-EVE çift / PM-EVE-ND üçlü | — | 0.74 / 0.76 / 0.81 (AM 0.35, PM 0.55, ND 0.48) | — | — | p<0.0001 (üçlü) | Tab 4 |
| Öngörülen-vs-gözlenen 8-gün 24uSF MSPE: EVE / PM-EVE / PM-EVE-ND | — | 0.90 (1.13) / 0.73 (0.99) / 0.58 (0.76) | — | — | SD parantezde | Tab 4 |
| Öngörülen 24uSF ↔ gözlenen total şeker (15-gün ort.): EVE / PM-EVE / PM-EVE-ND tabanlı | — | 0.45 / 0.50 / 0.47 (2-gün diyetle: 0.54 / 0.59 / 0.63) | — | — | — | Results § "correlation …" |
| Kalibre denklem marjinal R² (PM-EVE tabanlı öngörülen 24uSF + yaş + cinsiyet) | — | R² = 0.37 (EVE 0.25; üçlü 0.39) | — | — | eşik ≥0.36'yı tek başına PM-EVE geçer | Results § + Tab 5 efsanesi |
| Spot-kalibre alım ↔ 15-gün gözlenen alım r / MSPE (her iki gün ort.) | — | r = 0.50 (%95 CI 0.38–0.61) / MSPE = 0.50 (%95 CI 0.28–0.89); tek gün r 0.41/0.44 | — | — | bootstrap CI | Tab 5 |
| Tab 3 bağlamı (neden PM-EVE): uSF mg/g kreatinin AM-EVE-PM'de ND'nin ~2–3 katı (kadın PM medyan 48.8 vs ND 14.9) | — | oran ~2–3× | — | — | IQR Tab 3 | Tab 3 |

- **Dağılım ölçüsü:** medyan (IQR) (Tab 1–3); r/MSPE bootstrap CI (Tab 5)
- **Baz değer ve mutlak ölçek:** 24uSF 2-gün ort. 48.3 mg/gün (Tab 1); total şeker 2-gün 109.3 g/gün
- **Doz–yanıt (K4):** doz yok; void-sayısı yanıtı: 1→2→3 void MSPE 0.90→0.73→0.58 (monoton iyileşme)
- **Zaman seyri:** sükroz/fruktoz alımdan 2–9 saat sonra atılır (Discussion kinetik özeti) → PM/EVE öğünleri yakalar, gece/first-morning kaçırır
- **Etki büyüklüğü (standardize):** spot-kalibre r = 0.50 (24h-kalibre 0.68'e karşı; atenüasyon)
- **Dropout / kayıp veri:** 113 kayıttan 100 tamamladı; >0.5 oz kaçırılan void geçersiz
- **Yalnızca figürden okunabilenler:** yok (tümü Tab 1/3/4/5 + metin denklem 1–3)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** En iyi spot protokolü bile (PM+EVE, 2 gün ort.) 24h'in altında kalır (r 0.50 vs 0.68; MSPE 0.50 vs 0.25): **24h-idrar altın, spot tavan.**
- **Ne göstermiyor:** Spotun risksiz ikame olduğunu göstermez — yazarların "pending external validation" kaydı var; sabah/gece tek voidi (AM r=0.35) validasyon sayılmaz. **Adipozite öngörüsü içermez.**
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ölçüm-aracı validasyonu.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (sonlanım alım); ancak BMI modelde kovaryat olarak tutuldu, ek prediktör çıkmadı.
- **İnsana çeviri mesafesi:** doğrudan insan; pratik bedel: 24h yerine 2 spot için kalibrasyon alt-çalışması ~2× büyütülmeli (n=200→800 hesabı, Discussion).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** PM+EVE spot uSF, 24h toplanamadığında biyobelirteç-tabanlı alım tahmini üretebilir (dış validasyon öncesi temkinli).
- **Veriyle uyumlu mu:** kısmen (protokol-içi) · **Fark nerede:** iddia "may be used" temkininde; dış validasyonsuz kohort-risk çıkarımı veri dışı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** endojen fruktoz üretimi + sükroz/fruktoz devir hızı farkı (fruktoz 6 saatte bazale, sükroz 9 saatte) spot hatası büyütür; NDS-R kompozisyon hatası ilişkili-hata riski.
- **İstatistik sorunlar:** denklem aynı veriden seçildi (R² iyimser); tek-gün spot r 0.41–0.44 kararsız.
- **Finansman / çıkar çatışması (K11):** NCI U01; çatışma beyanı yok.
- **Tekrarlanabilirlik (K10):** dış validasyon YOK (yazarlarca açıkça "pending" işaretli) — bu kayıt tek başına eşik-altı sayılmaz ama tek-spot genellemesi yapılamaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** PM/EVE 2-void protokolü 24h'e en yakın spot yaklaşımdır (L1 tavan tanımı).
- **Bu çalışmanın zayıflattığı iddia(lar):** sabah/gece tek idrarıyla şeker alımı kalibre edilebileceği; spotun 24h ile eşdeğer olduğu.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Malmö Offspring (gece idrarı partial r=0.21); NZ Māori random-spot r=0.23; OPEN kalibrasyon denklemleri — hepsi spot tavanı dışarıdan doğrular.
- **Açtığı veri açığı:** dış kohortta PM/EVE denklem validasyonu (yazarların bıraktığı açık).

---

## KAYIT 3/3 — Alım-korelasyonu ≠ adipozite-öngörüsü (ad lib vending + BMI tabakası)

## KÜNYE
- **Başlık:** Twenty-Four-Hour Urinary Sugars Biomarker in a Vending Machine Intake Paradigm in a Diverse Population
- **Yazarlar / yıl / dergi:** Ahern MM, Stinson EJ, Votruba SB, Krakoff J, Tasevska N / 2024 / Nutrients 16(5):610
- **DOI / PMID:** 10.3390/nu16050610 / PMID 38474737 · PMCID PMC10935035
- **Tam metne erişildi mi:** evet (PMC açık erişim) · **Supplement okundu mu:** evet (Fig S1 akış + Tab S1 77-gıda listesi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T287-L1

## SINIFLANDIRMA
- **D kodu:** D3 (yatarak ad lib validasyon + DXA vücut kompozisyonu; BMI tabakalı)
- **E kodu:** E3 (gözlemsel ad lib aralık; oran ~1 kat üstü) · **Gerekçe:** total şeker ort. 197.7 ± 78.9 g/gün — Kayıt 1'in ~1.8 katı ama serbest-yeme aralığı içi; farmakolojik doz yok
- **İlgili katman(lar):** L1 (alım ölçümü) + adipozite-ayrım katmanı
- **İlgili hipotez kartı/kartları:** H03 (ayrım testi: biyobelirteç alımı izler, adipoziteyi izlemez)
- **Rakip model bağlantısı:** M-EBM (öz-bildirim hatasına karşı objektif alım)

## TASARIM
- **Model sistemi:** insan; sağlıklı yetişkin, %58 Indigenous American/Alaska Native, %60 erkek, BMI ort. 30.6 ± 7.6 kg/m²
- **n:** toplam 62 (64 kayıttan; 512 idrarın 31'i duyarlılık-altı dışı) ; **biyolojik replikat** 3 gün üst üste 24h idrar / teknik replikat belirtilmemiş (mikroplakaya uyarlanmış enzimatik assay; LoD fruktoz 6.7 / sükroz 2.4 mg/L)
- **Süre:** 10-gün yatışın son 3 günü (vending + idrar çakışık)
- **Maruziyet / müdahale:** ad lib alım (vending paradigması, ICC=0.90, 77 gıdadan 40'ı 4–8 beğeni bandından)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (validasyon); DXA (DPX-1) ile vücut kompozisyonu eşzamanlı
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** 3-gün ort. log 24hruSF ↔ total şeker (Pearson + tekrarlı-ölçüm + karışık model)
- **Ölçüm yöntemi:** idrar sükroz+fruktoz toplamı mg/gün; diyet Food Processor v10 (tartılı artık); DXA yağ %; oda kalorimetresi SPA
- **Kayıt (registry) no ve protokol uyumu:** NCT00342732 (ana yatış protokolü); bu analiz ikincil — K9 bayrağı (sonlanım sonradan eklemlendi)

### Tasarım kontrol listesi
- İnsan validasyon çalışması

## VERİ  ⟵ *sayılar; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 3-gün ort. log 24hruSF ↔ total şeker Pearson r (genel) | — | r = 0.34 (metinde 0.33, p = 0.01; Fig 1 hücresi 0.34, p = 0.007) | — | — | yukarıda | Fig 1 ısı haritası |
| Fruktoz-alt / sükroz-alt bileşen r | — | fruktoz r = 0.31 (p = 0.016) > sükroz r = 0.17 (p = 0.20, NS) | — | — | — | Results § + Fig 1 |
| Within-subject tekrarlı r (rmcorr) | — | r_rm = 0.44 (p<0.0001; %95 CI 0.27–0.59); biomarker ICC 0.60, diyet ICC 0.73 | — | — | CI metinde | Fig 2 |
| BMI tabakası r: normal (<25) / fazla kilolu / obez | — | 0.66 (p = 0.027, n = 11) / 0.073 (p = 0.74, n = 23) / 0.53 (p = 0.0076, n = 24) | — | — | — | Tab 2 |
| Cinsiyet/etnisite tabakası r: kadın / AI-AN | — | kadın 0.45 (p = 0.028) / AI-AN 0.52 (p = 0.0023); erkek 0.23 NS, beyaz 0.21 NS | — | — | — | Tab 2 |
| Karışık model: total şeker β + marjinal R² | — | β = 0.0027 (p<0.0001; %95 CI 0.0016–0.0038); model R² = 0.31 (diyetin payı %10, kovaryat %21); vücut yağ % β = −0.026 (p = 0.015, NEGATİF prediktör) | — | — | CI Tab 3 | Tab 3 |
| AYRIM hücresi: biyobelirteç↔BMI / alım↔BMI | — | biyobelirteç↔BMI r = −0.04 (p = 0.75); alım↔BMI r = 0.02 (p = 0.89); biyobelirteç↔yağ% r = −0.16 (p = 0.21) — üçü de NS | — | — | — | Fig 1 + Results § |

- **Dağılım ölçüsü:** ort ± SD (Tab 1); r (p); β (%95 CI) (Tab 3)
- **Baz değer ve mutlak ölçek:** total şeker 197.7 ± 78.9 g/gün; 24hruSF 101.7 ± 91.9 mg/gün; BMI 30.6 ± 7.6
- **Doz–yanıt (K4):** doz yok; tekrar-içi r (0.44) > kişiler-arası r (0.34) → kişiler-arası değişkenlik işareti
- **Zaman seyri:** 3-gün ad lib pencere (Kayıt 1'in 15-gününe karşı kısa → r atenüasyonu açıklaması)
- **Etki büyüklüğü (standardize):** genel r = 0.34 (besleme-altının ~yarısı); normal-BMI'de r = 0.66
- **Dropout / kayıp veri:** 64→62; idrarların <%10'u LoD-altı dışı; 3 günlük pencere kısa (yazarlarca limit)
- **Yalnızca figürden okunabilenler:** Fig 1'de biyobelirtecin total CHO (0.37) ve non-şeker CHO (0.27) ile de korele olması — yazarlar bunu alım-içi korelasyona (şeker↔non-şeker r=0.49) bağlar, biyolojik değil (Tab-modelde non-şeker CHO elendi: p=0.348)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Biyobelirteç **alımı** izler (β>0, p<0.0001) ama **adipoziteyi izlemez** (BMI/yağ% ile r≈0, NS); üstelik modelde yağ% NEGATİF prediktör — yüksek yağlıda aynı alımda daha düşük atılım.
- **Ne göstermiyor:** Üriner şekerin obeziteyi öngördüğünü göstermez; fazla-kilolu tabakasında r≈0.07 çöküşü + genel r'nin besleme-altının yarısı olması, serbest-yeme + kompozisyon-tablosu hatasıyla açıklanır. **Alım-korelasyonu ≠ adipozite-öngörüsü.**
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ad lib gözlemsel; atama yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET, ayrıştırıcı veri VAR: (i) normal-BMI'de güçlü / fazla-kiloluda null tabaka-farkı; (ii) yağ%'nin negatif prediktör olması; (iii) DXA eşzamanlı. Obezitede düşük atılım → biyobelirteç-adipozite ilişkisi tersine dönebilir (aşağıdaki Cai karşı-kanıtı).
- **İnsana çeviri mesafesi:** doğrudan insan, çeşitli popülasyon; sınır: 3-gün kısa pencere, Food Processor kompozisyonunda %50 eksik (katma/fruktoz/sükroz ayrımı yapılamadı), modifiye assay duyarlılığı düşük.

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** Biomarker çeşitli popülasyonda da alımla ilişkili ama kontrollü beslemeden zayıf; yine de öz-bildirimden (FFQ r≈0.21–0.24) iyi; alt-grup farkları güç eksikliğine bağlandı.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazarlar alt-grup farkını "güç"e bağlar; bizim K7 okumamız (yağ%-negatifliği + tabaka çöküşü) ters-nedensellik/kinetik-fark hipotezini açık bırakır — veri dışı değil, veri-içi alternatif.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** 3 gün < 8–30 gün (Kayıt 1/2005); branded-gıda kompozisyonu zayıf; LoD yüksekliği düşük-atılımcıları eledi.
- **İstatistik sorunlar:** tabaka n'leri küçük (normal-BMI n=11); çoklu tabaka testi düzeltmesiz; güç yetersizliği yazarlarca kabul.
- **Finansman / çıkar çatışması (K11):** NIDDK intramural; çatışma beyanı yok.
- **Tekrarlanabilirlik (K10):** Hollanda duplike-diyet validasyonu örüntüyü tekrarlar (tek-gün VC erkek 0.42/kadın 0.28 → sonsuz-gün 0.62/0.49); yön tutarlı, büyüklük zayıf.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** 24uSF alım biyobelirteci olarak serbest-yemede de çalışır (L1 altın korunur) ama tek-ölçümle zayıflar.
- **Bu çalışmanın zayıflattığı iddia(lar):** "yüksek üriner şeker = yüksek adipozite riski" doğrudan okuması (Fig 1 null hücreleri + yağ%-negatifliği).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Cai 2025 SWEET (n=500, 8–17y: sakkarin β=51.59 [%95 CI 7.96–95.21] ve sükraloz BMI-z ile POZİTİF; total şeker/fruktoz/glukoz BMI-z ile TERS — Tab 2 ana model; ters-nedensellik/diyet-paterni uyarısı); Lang 2023 EPIC-Norfolk prospektif (üriner sükroz +100 µM → diyabet HR 1.14 [%95 CI 0.95–1.36], BMI aracılığı %16 / bel çevresi %22 — alım-sinyali hastalıkla aynı yönde ama adipozite-aracılı); Weinhold 2022 (açlık/gece idrarı duyarsız — spot-tavan D3z dış kanıtı).
- **Açtığı veri açığı:** fruktoz-spesifik atılımın BMI/yağ%-tabakasında kinetiği (sükroz NS iken fruktoz r=0.31 — fruktoz fraksiyonu ayrıca modellenmedi).

---

## T287 L1 SENTEZ (biyobelirteç kuralı)
1. **24h-idrar altın:** Kayıt 1 (r=0.68, 4-tekrarda kalibre r=0.76, MSPE 0.17) — L1 alım düzeltmelerinde referans.
2. **Spot tavan (D3z):** Kayıt 2 (PM/EVE 2-void: r=0.50, MSPE 0.50; AM tek-void r=0.35 geçersiz) — 24h toplanamazsa tavan budur; dış validasyonsuz risk çıkarımı YOK.
3. **Ayrım kuralı:** Kayıt 3 (alım β>0 ama BMI/yağ% r≈0 + yağ% negatif prediktör) + Cai 2025 ters-ilişki + EPIC aracılık — **üriner şeker alımı doğrular, adipoziteyi öngörmez**; obezitede atılım farkı ters-nedensellik bayrağıdır (K7).
