# ÇALIŞMA KAYDI — VA-195 çözüm-5: Breit-2025 bant (PMID 40878019) Figür+Tablo düzeyi (T396 durağan-faz bileşenleri)

> T396 VA-195-cozum5 (durağan-faz bileşenleri) · TEK kâğıt çıkarımı · Breit-2025 DLW alım-dengesi
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla dolduruldu; yazar cümlesi yalnızca "YAZAR İDDİASI"ndadır. Abstract cümlesi VERİ değildir — tüm sayılar ana-metin Fig/Tab'larından alındı, abstract'tan alınmadı.
> **Kapsam:** Bu dosya TEK çalışmadır (Breit 2025). Ledger / Z / sentez / iddia-defteri / chunk / INDEX / peer / trap dosyasına dokunulmadı.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-05).

---

## KÜNYE
- **Başlık:** Using Time-Weighted Averages of Total Daily Energy Expenditure to Estimate Energy Intake During a Weight Loss Intervention
- **Yazarlar / yıl / dergi:** Breit MJ, Pan Z, Ostendorf DM, Dahle JH, Catenacci VA, Creasy SA, Melanson EL ve ark. / 2025 / Obesity (Silver Spring) 33(11):2093–2102
- **DOI / PMID:** 10.1002/oby.70008 / PMID 40878019 (PMCID PMC12867485, açık erişim)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–3 + Tab 1–4 + Methods/Results sayıları çıkarıldı; 2026-11-05 doğrulandı)
- **Supplement okundu mu:** kısmi (Suppl Table S1 mutlak-değişimler + Suppl Table S2 regresyon-katsayıları PMC'de linkli; docx doğrudan-indirme JS-gated — 1817-byte placeholder döndü — içerik ana-metin Tab 3/Tab 4 + Fig 2 ile tutarlı; supplementten ayrı sayı hükme alınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T396 VA-195-cozum5

## SINIFLANDIRMA
- **D kodu:** D1 (insan, randomize-ebeveyn RKÇ'nin sekonder analizi; objektif vücut-kompozisyonu DXA + metabolik ölçüm DLW + tartı; serbest-yaşam ama objektif sonlanım)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = eser-izotop DLW (fizyolojik su havuzunu bozmayan izotop dozu ~0.18 g 18O + 0.12 g 2H / kg TBW) + serbest-yaşam habitüel diyet/PA (müdahale-dışı ölçüm; supra-fizyolojik maruziyet yok) ; insanda ölçülen aralık = aynı (serbest-yaşam TDEE) ; oran = ~1 kat (ölçüm-validasyonu; doz-ekstrapolasyonu yok)
- **İlgili katman(lar):** L1 (organizma-düzeyi enerji akışı: TDEE / EI / enerji-deposu-değişimi; ölçüm-hatası bandı)
- **İlgili hipotez kartı/kartları:** VA-195 (durağan-faz bileşenleri)
- **Rakip model bağlantısı:** nötr — yöntem-hata-band kaydı (M-EBM / M-CIM / M-PLV / M-UPF / M-LA / M-OBS / M-DEV / M-CIRC / M-MB / M-NEAT ayırt etmez)

## TASARIM
- **Model sistemi:** insan; DRIFT ebeveyn RKÇ alt-kümesi (günlük kısıtlama DCR vs 4:3 aralıklı oruç IMF); 18–60 yaş, BMI 27–46 kg/m²; ~%72 kadın, ~%90 beyaz (Tab 2)
- **n:** toplam 165 randomize (ebeveyn); analiz-n 50 (M0/M1/M6 — 6-ay modeli) ; analiz-n 47 (M0/M1/M6/M12 — 12-ay modelleri) ; **biyolojik replikat** 50 / 47 katılımcı / teknik replikat yok (DLW: 7-günlük entegre ortalama; DXA: tek-tarama)
- **Süre:** 12 ay (DLW noktaları M0/M1/M6/M12; DXA + tartı aynı noktalarda)
- **Maruziyet / müdahale:** ebeveyn-müdahale: DCR'de bazal-bakım-EI'den günlük −%34.3 veya IMF'de 3 gün −%80 + 4 gün ad-lib (haftalık −%34.3 hedef-eşdeğer) + her iki kola 300 dk/hafta orta-şiddet PA önerisi (ilk 6 ay ramp, sonra sürdürme); BU KAYITTA test edilen maruziyet = TDEE-ölçüm-noktası-sayısı (2-nokta vs 3-nokta regresyon vs 3/4-nokta referans)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ebeveyn-RKÇ'de DCR↔IMF kolları (bu kayıtta kol-ayrımı model-kovaryatı olarak test edildi, iyileştirmedi — metin); bu kaydın karşılaştırması = referans-yaklaşım (6M-Ref: M0+M1+M6; 12M-Ref: M0+M1+M6+M12 zaman-ağırlıklı trapezoid) vs regresyon-modeller (Model 1–4, Tab 1)
- **Randomizasyon:** ebeveyn-RKÇ'de var (1:1) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (davranışsal kilo-kaybı; DLW/DXA laboratuvarı körleme-beyanı Fig/Tab'dan teyit edilemedi)
- **Birincil sonlanım (önceden belirlenmiş):** (i) zaman-ağırlıklı TDEEave'nin regresyonla kestirimi (iyimserlik-düzeltmeli R² + bootstrap-optimism); (ii) referans-vs-model uyumu (Bland-Altman limitleri TDEEave + %CR için); (iii) grup-ortalama TDEEave/EI/%CR farkı (ns testi, Tab 4)
- **Ölçüm yöntemi:** TDEE = DLW (7-gün; başlangıç + 7. gün idrar, OA-ICOS çift-analiz; M1'de M0-baz-izotop kullanıldı; RQ 0.85 sabit + dilüsyon-alanı 1.036 intercept-metodu); ağırlık = kalibre-tartı ±0.1 kg (açlık); FM/FFM = DXA (Hologic Discovery W; FM-CV %0.8±0.6, FFM-CV %0.5±0.3); ΔES = ΔFM×9.3 + ΔFFM×1.1 kcal, gün-sayısına bölündü; EI(ort) = TDEEave − ΔES; %CR = [1 − EI(ort)/EI(M0)]×100 (EI(M0)=TDEE_M0 varsayımı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) ebeveyn DRIFT: NCT03411356 (COMIRB-onaylı); bu kayıt sekonder-metodoloji-analizi (registry'de önceden-kayıtlı birincil sonlanım = 12-ay ağırlık-değişimi, PMID-kayıtta ayrı raporda); TDEEave/EI/%CR-modelleri Methods'ta tanımlı, Fig/Tab'da raporlu; sonlanım-kayması bu kayıt için değerlendirilemedi (metodoloji-geliştirme, hipotez-test değil)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] uygulanamaz (insan çalışması)

Hücre çalışması ise (§3.4):
- [ ] uygulanamaz (insan çalışması)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Popülasyon tabanı (6M-seti, n=50) | — | yaş 43.3±8.6 y; BMI 33.6±4.1; %72 kadın (36/50); %90 beyaz (45/50) | — | — | — | Tab 2 |
| Popülasyon tabanı (12M-seti, n=47) | — | yaş 43.4±8.7 y; BMI 33.7±4.0; %72 kadın (34/47); %89 beyaz (42/47) | — | — | — | Tab 2 |
| TDEE ham-ortalamalar (M0/M1/M6/M12) | M0 2649±484 (n=50) | M1 2546±513; M6 2600±490; M12 2615±581 (n=47'de M12) | M0→M1 ~−100; M1→M6 ~+50; M6→M12 stabil | — | — | Results-metin + Fig 2 (linear-mixed, unstructured) |
| Model 1 (M0+M6 → 6-ay ref): denklem | — | 41.76 + 0.33×TDEE_M0 + 0.64×TDEE_M6 | — | — | naive-R² 0.926; optimism 0.002; düzeltilmiş-R² 0.923 | Tab 3 |
| Model 2 (M0+M12 → 12-ay ref): denklem | — | 224.79 + 0.37×TDEE_M0 + 0.53×TDEE_M12 | — | — | naive-R² 0.919; optimism 0.008; düzeltilmiş-R² 0.911 | Tab 3 |
| Model 3 (M0+M1+M12 → 12-ay ref): denklem | — | 122.45 + 0.08×TDEE_M0 + 0.41×TDEE_M1 + 0.46×TDEE_M12 | — | — | naive-R² 0.978; optimism 0.004; düzeltilmiş-R² 0.975 | Tab 3 |
| Model 4 (M0+M6+M12 → 12-ay ref): denklem | — | −15.7 + 0.20×TDEE_M0 + 0.63×TDEE_M6 + 0.17×TDEE_M12 | — | — | naive-R² 0.984; optimism 0.002; düzeltilmiş-R² 0.982 | Tab 3 |
| Uyum: Model 1 vs 6M-Ref (TDEEave) | 6M-Ref 2580.5±474.6 | Model 1 2580.3±456.6 | ~−0.2 (grup-ort. ≤1 kcal/gün) | ~%0 | grup-fark ns (Tab 4 mixed-model) | Tab 4 + Fig 3A |
| Uyum: Model 1 LoA (bireysel bant) | — | LoA 253.7 kcal/gün | — | — | orantılı-yanlılık p=0.06 (Bland-Altman regresyonu) | Results-metin + Fig 3A |
| Uyum: Model 2 vs 12M-Ref (TDEEave) | 12M-Ref 2593.6±491.6 | Model 2 2589.4±470.5 | ~−4.2 | ~−%0.2 | grup-fark ns | Tab 4 + Fig 3B |
| Uyum: Model 2 LoA (bireysel bant) | — | LoA 274.5 kcal/gün | — | — | sistematik-yanlılık p=0.02 (bireysel %CR'de) | Results-metin + Fig 3B |
| Uyum: Model 3 vs 12M-Ref (TDEEave) | 12M-Ref 2593.6±491.6 | Model 3 2586.1±485.0 | ~−7.5 | ~−%0.3 | grup-fark ns | Tab 4 + Fig 3C |
| Uyum: Model 3 LoA | — | LoA 141.8 kcal/gün | — | — | bias-beyanı yok (ns) | Results-metin + Fig 3C |
| Uyum: Model 4 vs 12M-Ref (TDEEave) | 12M-Ref 2593.6±491.6 | Model 4 2594.1±488.0 | ~+0.5 | ~+%0.02 | grup-fark ns | Tab 4 + Fig 3D |
| Uyum: Model 4 LoA (en dar bant) | — | LoA 121.1 kcal/gün | — | — | bias-beyanı yok (ns) | Results-metin + Fig 3D |
| EI + %CR (6-ay): 6M-Ref vs Model 1 | 2329.4±501.1; %11.9 (%95 CI 8.6–15.1) | 2329.0±483.6; %11.9 (%95 CI 8.9–14.8) | EI ~−0.4; %CR 0.0 puan | — | grup-fark ns | Tab 4 |
| EI + %CR (12-ay): 12M-Ref | 2455.3±493.0; %6.9 (%95 CI 4.1–9.8) | — (referans) | — | — | — | Tab 4 |
| EI + %CR (12-ay): Model 2 | — | 2451.1±466.3; %7.1 (%95 CI 4.7–9.5) | EI ~−4.2; %CR +0.2 puan | — | grup-fark ns | Tab 4 |
| EI + %CR (12-ay): Model 3 | — | 2447.8±482.8; %7.2 (%95 CI 4.5–9.9) | EI ~−7.5; %CR +0.3 puan | — | grup-fark ns | Tab 4 |
| EI + %CR (12-ay): Model 4 | — | 2455.8±489.9; %6.9 (%95 CI 4.1–9.7) | EI ~+0.5; %CR 0.0 puan | — | grup-fark ns | Tab 4 |
| Δ-enerji-deposu (ΔES) | 6-ay: −252.1±223.8 kcal/gün | 12-ay: −138.3±146.4 kcal/gün | — | — | — | Tab 4 |
| %CR LoA-aralığı (4 model) | — | 4.5–%10.3 (bireysel %CR bandı) | — | — | — | Results-metin (Bland-Altman %CR; Fig 3 efsanesiyle tutarlı) |
| DLW yöntem-gürültüsü (dış referans, bu örneklemde ölçülmedi) | — | tekrar-DLW varyasyonu ~±150 kcal/gün; analitik+fizyolojik hata ~±%5 | — | — | — | Discussion-metin (Schoeller-atıflı; Fig/Tab-değil yöntem-çerçevesi) |
| Kovaryat-testleri | — | kol + cinsiyet + PA düzeltmesi model-performansını iyileştirmedi; cinsiyet×kol etkileşimi iyileştirmedi | 0 | — | ns (sayı-verilmedi) | Results-metin |

- **Dağılım ölçüsü:** Tab 2/Tab 4'te ortalama±SD (linear-mixed, unstructured); Tab 3'te R² + bootstrap-optimism; Fig 3'te Bland-Altman %95 LoA (kcal/gün); %CR'de %95 CI (Tab 4) + LoA-% (Results-metin). SEM/SD çevrimi yapılmadı (rapor SD).
- **Baz değer (baseline) ve mutlak ölçek:** (K8) TDEE_M0 2649±484 kcal/gün; 6-ay ΔES −252±224 kcal/gün; 12-ay ΔES −138±146 kcal/gün; grup-ortalama TDEE/EI farkı ≤5 kcal/gün (grup-doğru, birey-hatalı paterni). Mutlak-EI baz varsayımı: EI(M0)=TDEE_M0.
- **Doz–yanıt (K4):** kaç doz seviyesi uygulanamaz (ölçüm-noktası-sayısı çalışması; 2-nokta vs 3-nokta) ; monotonik mi uygulanamaz ; eğrinin şekli: nokta-sayısı arttıkça LoA daralıyor (274.5→141.8→121.1; Tab 3 + Fig 3) — doz-yanıt değil, ölçüm-yoğunluk-etkisi.
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü: TDEE M0→M1 ~−100 kcal/gün düşüş, M1→M6 ~+50 toparlanma, M6→M12 stabil (Fig 2 + Results-metin); erken-TDEE (M1) olmadan da 12-ay grup-ortalaması tutuyor (Model 2/Model 4 grup-ns).
- **Etki büyüklüğü (standardize):** optimism-düzeltmeli R² 0.911–0.982 (Tab 3); bireysel-hata-bandının DLW-tekrar-gürültüsü (~±150) içindeki/üzerindeki kısmı: Model 3/4 bant-içi, Model 1/2 bant-dışı (Results + Discussion).
- **Dropout / kayıp veri:** ebeveyn 165 → analiz 50/47 (%70 kayıp DLW-serisi koşulunda); eksik-veri imputasyonu YOK (yalnızca tam-verili katılımcı modellendi — Statistical-Analysis-metin); ITT/per-protocol beyanı yok (sekологовik-metodoloji).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 akış-şeması (165→50→47 düşüşü); Fig 2 panel-eğrileri (ağırlık/kompozisyon/TDEE relatif-değişimleri; mutlak-değişimler Suppl Tab S1'e atıflı, bu kayda alınmadı); Fig 3 Bland-Altman saçılımları (LoA-çizgileri + bias-regresyon p-değerleri: Model 1 p=0.06, Model 2 p=0.02 — metin-hükmüyle); Suppl-katsayılar Tab 3'te zaten açık (Suppl Tab S2'ye ayrı-hüküm verilmedi).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** En İYİ objektif yöntemle bile bireysel enerji-açığı ±121–275 kcal/gün bandında biliniyor (Fig 3 LoA: 121.1 / 141.8 / 253.7 / 274.5; Tab 3 R² 0.911–0.982 grup-doğru). Grup-ortalamada 2-nokta bile referansla ≤5 kcal/gün fark veriyor (Tab 4) — grup-hükmü sağlam, birey-hükmü bantlı. VA-195 durağan-faz yorumu için bu bant TAVANDIR: tartı-durağanlığının bu bant-altında kalan kısmı "alım-sabitliği" diye okunamaz; su-bölmesi + REE/k ayrıştırması yapılmadan plato-bileşeni kurulamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Öz-bildirim hatasının büyüklüğünü göstermiyor (bu örneklemde öz-bildirim-vs-DLW farkı RAPORLANMADI — yalnızca gerekçede atıf). "Sabit açıkta durağanlık biliniyor" öncülünü kurmuyor — bireysel bant grup-doğruluğu kurtarmaz (Model 1 p=0.06, Model 2 p=0.02 orantılı-yanlılık). Erken-adaptif-termojenezisin yokluğunu göstermiyor — M0→M1 ~−100 kcal/gün düşüş Fig 2'de VAR; gösterilen, grup-ortalamada erken-noktasız da benzer-sonuca varılabildiğidir.
- **Nedensellik etiketi (K6):** KORELE DEĞİL / yöntem-band kaydı — **hüküm yok** · **Gerekçe:** manipülasyon-sonlanım nedenselliği test edilmedi; karşılaştırma ölçüm-yaklaşımları arası (referans-vs-regresyon); GEREKLİ/YETERLİ/KATKILI/İZİN VERİCİ verilemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi hayır ; ayrıştırıcı veri var mı hayır — yöntem-çalışması; maruziyet-sonlanım yönü yok.
- **İnsana çeviri mesafesi:** doğrudan insan kilo-kaybı popülasyonu (BMI 27–46, 18–60 y) ama dar evren: %72 kadın, ~%90 beyaz; serbest-yaşam + PA-önerili (yemek-sağlanmayan pragmatik tasarım); koğuş-kontrollü metabolizma-değil; 7-gün DLW penceresi + sabit-RQ 0.85 varsayımı + DXA-küçük-değişim-çözünürlüğü taşınıyor.
- **Objektif-bant notu (VA-195 zorunlu):** Bireysel TDEEave/EI/%CR okuması bu banttan dar OLAMAZ: en-iyi-3-nokta 121.1, erken-noktasız-2-nokta 253.7–274.5 kcal/gün; %CR'de 4.5–%10.3 puan. DLW-tekrar-gürültüsü (~±150) bunun zeminidir (Discussion). Rimbach-2022 (R 0.64 vs tartı 0.94) ile birlikte okunduğunda: tartı-keskinliği DLW-keskinliği demek DEĞİLDİR.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Abstract KULLANILMADI (kural gereği). Discussion-metin iddiası: regresyon-modelleri grup-düzeyde referansla benzer TDEEave/EI/%CR verir; bireysel-düzeyde 6-ayda M1, 12-ayda M1-veya-M6 ölçümü doğruluğu artırır; ara-noktalar atılarak maliyet/yük azaltılabilir; dış-geçerlik yalnızca 2000-bootstrap ile simüle edildi (yazarın kendi sınırı).
- **Veriyle uyumlu mu:** evet · **Fark nerede:** grup-ns + LoA + bias-p + bootstrap-optimism (0.002–0.008) veriyle uyumlu; AMA dış-geçerlik YOK (gerçek-dış-kohort yok); %72-kadın/%90-beyaz evrenine genelleme yazarca test edilmedi; "maliyet-azaltma" önerisi yöntem-önermesidir, kilo-kaybı-etkinlik önermesi değildir.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** gerçek dış-geçerlik YOK (yalnızca 2000-bootstrap iç-geçerlik; optimism 0.002–0.008 düşük ama dış-kohort yerine geçmez); ebeveyn 165→50/47 seleksiyonu (tam-DLW-serisi koşulu; seleksiyon-yanlılığı dışlanmadı); %90 beyaz/%72 kadın (çeşitlilik-tavanı); 7-gün DLW (izotop-yarılanma alt-sınırı) + sabit RQ 0.85 varsayımı; M1'de M0-baz-izotop kullanımı (yöntem-notu); DXA-küçük-değişim-çözünürlüğü (özellikle kısa-aralık FM-değişimi); EI(M0)=TDEE_M0 varsayımı (ağırlık-stabilite varsayımı).
- **İstatistik sorunları:** n=47–50 (dar ama derin-fenotipli); bireysel %CR'de orantılı/sistematik yanlılık (Model 1 p=0.06 sınırda, Model 2 p=0.02 anlamlı — 2-nokta modeller bireyde magnitude-bağımlı); kol/cinsiyet/PA-kovaryatları "iyileştirmedi" sayı-verilmeden raporlandı; Fig 3 LoA'larının bir kısmı DLW-gürültüsüne gömülü (±150).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH R01 DK111622 + P30 DK048520 + UL1 TR002535; yazar-beyanı: ticari/finansal ilişki YOK.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar YOK (bu kayıtla test edilmedi); Racette-CALERIE alt-kümesiyle yön-kısmi-uyumsuz (Racette'te ara-noktasız model kabul-edilemez sapmıştı; burada grup-ns — yazar-gerekçesi: yemek-sağlanmayan pragmatik tasarım + obez-aralığı + PA-artışı); POWERS protokolü (PMID 41249847) seri-DLW+DXA prospektif-tasarımı kuruyor.

### ALEYHTE-VERİ (K5 zorunlu — bu kaydın lehine okunmasına karşı en güçlü Fig/Tab-kanıtları)
- **Bireysel-sistematik-yanlılık (bu makalenin kendi Fig 3 + metni):** Model 1'de orantılı-yanlılık p=0.06, Model 2'de p=0.02 — 2-nokta modeller bireysel %CR magnitude'una bağımlı sapıyor; grup-ns birey-doğruluğu vermez.
- **2-nokta bandı DLW-gürültüsünün ÜSTÜNDE (Fig 3 + Discussion):** LoA 253.7 / 274.5 kcal/gün > tekrar-DLW ±150; "bireysel açık biliniyor" okuması bu bantta geçersiz; yalnızca Model 3/4 (141.8/121.1) gürültü-içi.
- **Racette-CALERIE tersi (Discussion-karşılaştırması):** kontrollü-yemek + non-obez CALERIE-alt-kümesinde ara-noktasız model kabul-edilemez EI sapması vermişti; Breit grup-ns'i evren-bağımlı (pragmatik + obez + PA-artışlı); "ara-nokta gereksiz" genellemesi bu Fig'de kurulamaz.
- **Öz-bildirim-vs-DLW bu örneklemde YOK (metin):** gerekçede atıflı öz-bildirim-yanlılığı bu kohortta ölçülmedi; bant yalnızca DLW-içi-uyum bandıdır, öz-bildirim-tavanı değildir.
- **Dış-kohort YOK + dar-evren (Tab 2 + Methods):** %90 beyaz, %72 kadın, n=47–50; cinsiyet×kol-etkileşimi ns ama güç-tavanlı; obez-dışı / non-beyaz / yaşlı evrene taşıma bu Fig'de YOK.
- **DXA-küçük-değişim + 7-gün-DLW + RQ-sabiti (Methods/Discussion):** kısa-aralık FM-değişimi DXA-çözünürlük-sınırında; 7-gün alt-sınır-pencere; RQ 0.85 sabit-kabulü — EI/%CR mutlakları bu üç varsayımı taşır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — bu dosya iddia-defterine yazmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum atar — bu dosya iddia-defterine yazmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Racette-CALERIE alt-kümesi (ara-noktasız-model sapması; karşı-Tab); Rimbach 2022 IAEA-DLW (tekrar-R + kısa-dönem-null; bant-tamamlayıcı); POWERS protokolü PMID 41249847 (seri-DLW+DXA prospektif-tasarım); Schoeller-tekrar-DLW (±150 zemin-referansı)
- **Açtığı veri açığı:** VA-195 bireysel su-bölmesi + REE/k ayrıştırmalı kilo-kaybı-plato kohortu (bu kayıt kilo-kaybı-DLW-bandını verdi; plato-bileşeni için su + REE ayrışması bu Fig'de YOK)

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı (kayıt-only). Omurga yeniden okunmadı; yalnızca bu yeni dosya yazıldı. Abstract VERİ sayılmadı.*
