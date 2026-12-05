# ÇALIŞMA KAYDI — Elli 2026, Lombardy 2000–2024 toplum antibiyotik reçete serisi (AWaRe)

> VA-162 / T246 tamamlayıcı: T246 omurgasındaki (ABD-ağırlıklı) tüketim serilerine eklenir, onları tekrarlamaz — YENİ kesit: İtalyan bölgesel 24-yıllık reçete serisi + AWaRe kırılımı + pediatrik alt-grup + 2018/2020 dönüm noktaları.

---

## KÜNYE
- **Başlık:** Antibiotic prescriptions in Lombardy Region according to WHO AWaRe classification: trend from 2000 to 2024
- **Yazarlar / yıl / dergi:** Elli C, Crippa C, Fortino I, Nobili A, Pasina L / 2026 / Sci Rep 16:24365
- **DOI / PMID:** 10.1038/s41598-026-55517-6 / PMID 42203922 (Europe PMC ile doğrulandı, 2026-11-04; OA)
- **Tam metne erişildi mi:** evet (Nature açık erişim tam metin + Fig 1–5, Tab 1–2; Discussion'daki AIFA/Gagliotti karşılaştırması dahil)
- **Supplement okundu mu:** hayır (makalede ek dosya yok; bölgesel harita Fig 5 ana metinde)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va162

## SINIFLANDIRMA
- **D kodu:** D9 (popülasyon ekolojik/zaman serisi; 24-yıllık retrospektif kohorttan türetilmiş reçete sayımları)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = agregat reçete sayımı/DDD-değil-sayım ; insanda ölçülen bireysel maruziyet aralığı = yok ; oran = hesaplanamaz (bireysel doz bilinmiyor)
- **İlgili katman(lar):** L8 (ksenobiyotik/antibiyotik maruziyeti), L7 (mikrobiyota aracılığı — doğrudan ölçülmedi, yalnızca zamanlama kapısı)
- **İlgili hipotez kartı/kartları:** H17 (antibiyotik maruziyeti — kart sonucu tekrar okunmadı, yalnızca zamanlama kapısı olarak bağlandı)
- **Rakip model bağlantısı:** M-MB (mikrobiyota aracılı kolun popülasyon-zamanlama ayağı); nedensellik kurmaz

## TASARIM
- **Model sistemi:** insan popülasyonu; Lombardy Bölgesi sakinleri (~9.0M 2000 → 10.14M 2024, İtalya nüfusunun ~%15'i); toplum (community) reçeteleri; yaş: çocuk 0–14 / erişkin 15–64 / yaşlı 65–79 / çok yaşlı ≥80; cinsiyet %51.4 kadın reçete
- **n:** toplam 148.542.469 antibiyotik reçetesi (1.8M reçete hariç tutulduktan sonra); 8 Yerel Sağlık Birimi (LHS: Milano, Insubria, Montagna, Brianza, Bergamo, Brescia, Val Padana, Pavia)
- **Süre:** 25 takvim yılı, 2000–2024 (kesintisiz yıllık seri; multinomial modelde 5'er yıllık dönemler: 2000–04 ref)
- **Maruziyet / müdahale:** takvim dönemi (seküler trend) + AWaRe sınıfı (Access/Watch/Reserve); ATC 4. düzey sınıf dağılımı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel seri); cinsiyet + yaş + yıl + LHS ayarlı multinomial lojistik model (ref: Access / erkek / Milano / 2000–04)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (idari veri)
- **Birincil sonlanım (önceden belirlenmiş):** AWaRe dağılımının zaman trendi + ATC sınıf trendleri (Chi-square + multinomial OR)
- **Ölçüm yöntemi:** Lombardy sağlık-hizmeti kullanım veri tabanları record-linkage (reçete/ATC, dispensing miktarı+tarihi); birim = dispensed reçete sayımı (DDD/1000/gün DEĞİL — yazarlar bunu sınırlılık olarak AIFA/DDD karşılaştırmasında not eder)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel idari veri; K9 sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan ekolojik seri — §3.1 D9.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Yılda ≥1 reçetesi olan sakin oranı, 2000 | %33.7 | — (baz yıl) | — | — | p<0.0001 (2000–24 dağılım) | Metin + Fig 1 |
| Yılda ≥1 reçetesi olan sakin oranı, 2000–2019 bandı | %32–35 (stabil) | — | ~0 puan | ~%0 | p<0.0001 | Fig 1 |
| Aynı oran, 2020 / 2021 / 2022 / 2023 / 2024 | %24 / %22 / %27 / %29 / %29.6 | 2019'a göre düşüş+rebound | −10 puan (2019→2021) | ~−%30 | p<0.0001 | Fig 1 + §Results |
| Toplam reçete içi sınıf payı (2000–24 havuzu): penisilin kombinasyonları / makrolidler / florokinolonlar / geniş-spektrumlu penisilinler | %28.5 / %19.3 / %17.4 / %11.8 | — | — | — | sınıf×yıl p<0.0001 | Metin + Fig 2 |
| Kombine penisilin payı 2000→2024 | %15.7 → %36.6 | — | +20.9 puan | +%133 | p<0.0001 | Fig 2 |
| 3. kuşak sefalosporin 2000→2024 | %9.7 → %15.0 | — | +5.3 puan | +%55 | p<0.0001 | Fig 2 |
| Geniş-spektrumlu penisilin 2000→2024 | %17.0 → %6.5 | — | −10.5 puan | −%62 | p<0.0001 | Fig 2 |
| Florokinolon payı 2000–2018 → 2024 | ~%15–19 (stabil) → %10 | — | ~−7 puan | ~−%40 | metinde trend, p<0.0001 (sınıf×yıl) | Fig 2 |
| AWaRe havuz payı (2000–24): Watch / Access / Reserve | %56.5 / %43.5 / <%0.1 | — | — | — | — | Metin + Fig 3 |
| Watch payı 2000→2024 | %62.9 → %52.0 | — | −10.9 puan | −%17 | p<0.0001 | Fig 3 |
| Access payı 2000→2024 | %37.1 → %48.0 | — | +10.9 puan | +%29 | p<0.0001 (WHO %60 / ECDC %65 hedefinin altında) | Fig 3 + Discussion |
| Watch (vs Access) OR, 2020–24 vs 2000–04 | ref 1.00 → OR 0.68 | — | — | −%32 olasılık | %95 GA 0.68–0.68, p<0.0001 | Tab 2 |
| Watch payı yaşa göre: çocuk (0–14) / erişkin / yaşlı / çok yaşlı | %41.0 / %55.7 / %65.8 / %71.8 | (çocukta Access %59.0 > Watch) | — | — | Tab 1 | Tab 1 |
| Kadın (vs erkek) Watch (vs Access) OR | OR 1.11 | — | — | +%11 | p<0.0001 | Tab 2 |
| LHS Watch payı aralığı | %54 → %61 | — | 7 puan bant | — | p<0.0001 | Tab 1 + Fig 5 |
| Pavia (vs Milano) Watch OR / Insubria (vs Milano) | OR 1.23 / OR 1.14 | — | — | +%23 / +%14 | p<0.0001 | Tab 2 + Fig 4 |

- **Dağılım ölçüsü:** oranlar (idari sayım, GA verilmedi); model OR'larında Wald GA
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2000: nüfus 8.955.839, ≥1 reçete %33.7; 2024: nüfus 10.143.212, ≥1 reçete %29.6 — mutlak fark −4.1 puan
- **Doz–yanıt (K4):** yok (maruziyet = takvim dönemi, kategorik)
- **Zaman seyri:** monoton artış YOK; iki dönüm noktası: (i) 2018-sonrası florokinolon düşüşü (EMA kısıtı), (ii) 2020 COVID çukuru (%33→%22) + 2022–24 rebound; Access artışı kademeli 2000→2024
- **Etki büyüklüğü (standardize):** popülasyon düzeyi; bireysel etki büyüklüğü hesaplanamaz (D9)
- **Dropout / kayıp veri:** LHS bilgisi olmayanlar (turist/öğrenci, 1.8M reçete) dışlandı; ITT/per-protocol uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 yıllık % eğrisi (metindeki %24/%22/%27/%29 değerleri figürle tutarlı); Fig 4 LHS-yıl eğrileri (Milano %31.0 vs Brescia %36.7 yıllık ≥1 reçete aralığı, metin)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 24-yıllık İtalyan bölgesel serisinde toplum antibiyotik maruziyet göstergesi AZALDI ya da stabilize oldu (≥1 reçete %33.7→%29.6; Watch %62.9→%52.0), artmadı. Pediatrik alt-grupta Access çoğunlukta (%59), yaşlıda Watch çoğunlukta (%72'ye kadar). 2018 (FQ) ve 2020 (COVID) keskin dönüm noktaları var.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel erken-yaşam antibiyotik maruziyeti ile obeziteyi bağlamaz; DDD/1000/gün metriği yok (yazarlar AIFA ile karşılaştırılamazlığı not eder); endikasyon/antibiyogram yokluğunda "uygunsuzluk" derecesi bilinmez; 2020 çukuru davranışsal (pandemi) etkidir, farmakolojik azalma değildir.
- **Nedensellik etiketi (K6):** KORELE (ekolojik trend) · **Gerekçe:** bireysel maruziyet-sonuç eşleşmesi yok; popülasyon zamanlama kapısını (Z1) test eder, mekanizma kurmaz
- **Ters nedensellik kontrolü (K7):** uygulanamaz — reçete endikasyonu (enfeksiyon yükü) ile tüketim birbirine karışır; yazarlar da appropriateness değerlendirmesi yapamadıklarını belirtir
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu; çeviri mesafesi yok; ancak birim reçete-sayımı olduğundan doz-maruziyet mesafesi büyük (E4)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Access artışı "daha dikkatli fayda-risk değerlendirmesini" yansıtıyor olabilir; FQ düşüşü kısmen EMA kısıtlarına, kısmen ulusal eylem planlarına bağlanıyor; LHS homojenliği "yerel reçeteleme pratiklerinin toplam tüketimden daha belirleyici" olduğu şeklinde yorumlanıyor; yaşlılarda Watch yoğunluğu hedefli stewardship gerektiriyor.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** EMA/FQ ve COVID zamanlaması veriyle uyumlu (Fig 1–2); ancak "bilinçli iyileşme" nedensel çıkarımı modelle test edilmedi (gözlemsel atıf); LHS-tüketim ilişkisizliği iddiası Gagliotti 2024'ün tersi yönünde ve yazarlar bunu veri-sınırlılığıyla (DDD yokluğu) kendileri şerh ediyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** endikasyon, doz-süre, antibiyogram yok; DDD metriği yok (ulusal/uluslararası karşılaştırma kısıtlı); hastane rezervuarı hariç (toplum serisi); LHS-dışı reçeteler dışlandı.
- **İstatistik sorunları:** 148M gözlemde p<0.0001 rutin (klinik anlamlılık mutlak puanla okunmalı); OR GA'ları yuvarlamadan "0.68–0.68" görünüyor; çoklu karşılaştırma düzeltmesi belirtilmemiş.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Mario Negri–Lombardy veri anlaşması; etik kurul muafiyeti (anonim idari veri).
- **Tekrarlanabilirlik (K10):** veri kısıtlı (yazar + bölge onayı gerekli); AIFA ulusal serisiyle yön-tutarlı (Access %54.4 ulusal vs %48 Lombardy).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no yazılmadı — ana oturum hükmü)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Gagliotti 2024 (JAC-AMR, dlae110) — İtalyan bölgesel Access-tüketim korelasyonu; AIFA 2023 ulusal raporu; Elli 2025 REPOSI (yaşlı yatan-hasta Watch %81).
- **Açtığı veri açığı:** birim = reçete-sayımı (DDD/1000/gün yok); veteriner tonajı YOK (evren tamamen beşerî-tıbbî); bireysel pediatrik doz-süre yok (Trinh 2026 tamamlar); endikasyona göre uygunluk bilinmiyor.

---
- **Birim:** reçete (dispensed prescription) sayımı + sakin-başına ≥1 reçete %'si · **Evren:** beşerî-tıbbî, toplum (community) — veteriner YOK · **Dönüm yılı:** 2018 (FQ düşüş başlangıcı) + 2020 (COVID çukuru: %33→%22, rebound 2023–24 %29)
- **Arama damgası:** Europe PMC REST `TITLE_ABS:(antibiotic) AND TITLE_ABS:(consumption OR prescription OR sales) AND TITLE_ABS:(trend OR secular OR "time series")`, 2026-11-04; web tamamlayıcı.
