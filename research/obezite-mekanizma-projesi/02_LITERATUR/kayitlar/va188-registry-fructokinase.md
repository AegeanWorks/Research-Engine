# ÇALIŞMA KAYDI — VA-188 registry + fructokinase (TASLAK)

> KURAL K1: Aşağıdaki VERİ sayılarla değil, registry-kayıt alanları + başlık/özet tavanıyla doldurulmuştur → kayıt **TASLAK**, iddia üretmez.

---

## KÜNYE
- **Başlık:** VA-188 registry + fructokinase: ClinicalTrials.gov fruktoz-RKÇ kilo-birincil + fruktokinaz-varyant/inhibitör ekseni + ülke/zaman serisi + H01/UPF-ayarı iskeleti (tek arama ailesi)
- **Yazarlar / yıl / dergi:** Yok (birincil çalışma değil; registry + başlık/özet tavan kaydı). Tarama: 2026-11-04. Kaydeden: T351 VA-188 swarm (registry kolu).
- **DOI / PMID:** Yok (tarama kaydı). Registry-no doğrulaması ClinicalTrials.gov API v2 tekil çekme ile yapıldı (2026-11-04). Sonuç-yayın PMID'leri yalnızca registry `referencesModule` alanında geçenler (başlık-düzeyi, tam metin okunmadı).
- **Tam metne erişildi mi:** hayır (yalnızca registry alanları + registry özeti + web başlık/özet → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır (uygulanamaz)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T351-VA-188-registry kolu

## SINIFLANDIRMA
- **D kodu:** D-taslak (registry-varlık + birincil-sonlanım sınıflaması; etki-büyüklüğü yok — GUIDELINE §3.1'e göre kodlanamaz)
- **E kodu:** E0 — maruziyet-doz karşılaştırması yok · **Gerekçe:** registry alanında fruktoz dozu standardize değil (g/gün ile %E karışık); insanda ölçülen aralık çıkarılmadı
- **İlgili katman(lar):** L-insan-klinik (bakılan katman; bulgu taşınmadı)
- **İlgili hipotez kartı/kartları:** H05 (rafine-karbonhidrat/fruktoz) · H01 (UPF-bağımlılık-tavanı)
- **Rakip model bağlantısı:** M-UPF (H01) — fruktoz-etkisi H01/ED/protein/lif-ayarlanmadan bağımsız-sürücü sayılmaz

## TASARIM
- **Model sistemi:** İnsan registry kayıtları (ClinicalTrials.gov API v2) + başlık/özet tavanı. Tam metin okunmadı.
- **n:** 7 registry satırı (R1–R4 fruktoz-RKÇ ekseni + R5–R7 fruktokinaz-inhibitör ekseni). Toplam registry-beyanı ≈ 601 (120+32+366+19+49+65+8 — planlanan+tamamlanan karışık; güç hesabı DEĞİL, yalnızca kayıt-büyüklüğü).
- **Süre:** Registry `startDate / primaryCompletionDate` alanları tabloda; izlem-etkinliği yorumu yok.
- **Maruziyet / müdahale:** Düşük-fruktoz vs normal/doğal-fruktoz diyeti (R1); yüksek-fruktoz vs yüksek-glukoz %25E (R2); fruktoz/glukoz/HFCS/sükroz %9–%18 süt-taşıyıcılı (R3); yağ×şeker-içeceği (R4); KHK-inhibitörleri ALN-KHK / LY3522348 / PF-06835919 (R5–R7). Doz standardize değil.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Her satırda registry `armGroups` kısa adı; makro-bileşim farkı matriks-tavanı sütununda işaretli.
- **Randomizasyon:** R1–R5 registry-beyanıyla randomize (detay okunmadı); R7 non-randomize açık-etiket pilot · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (registry `maskingInfo` kısa kodu tabloda; TASLAK)
- **Birincil sonlanım (önceden belirlenmiş):** Registry `outcomesModule.primaryOutcomes.measure` verbatim alındı; kilo-birincil mi ayrıca işaretlendi (K9-sonlanım-kayması bu kayıtta tutulmadı — yalnızca kayıt-ifadesi).
- **Ölçüm yöntemi:** Registry-beyanı (tartı / BIA / DEXA / MRI-MRS / HEC-tracer yok; clamp bu dosyada yok); yöntem-validasyonu yapılmadı.
- **Kayıt (registry) no ve protokol uyumu:** (K9) Protokol-uyum beyanı YOK — yalnızca kayıt-ifadesi listelendi; sonuç-yayın uyumu kontrol edilmedi (K12f).

### Tasarım kontrol listesi
- Hayvan/hücre maddeleri uygulanamaz (insan registry).
- İnsan-registry ek kontrolleri: [x] birincil-sonlanım verbatim alındı · [x] kilo-birincil ayrımı işaretlendi · [x] H01/UPF-ayarı arandı (kayıt alanında) · [x] diyet-ölçüm yöntemi not edildi · [x] ülke/zaman-serisi çıkarıldı · [ ] tam-metin doğrulaması (YOK — TASLAK)

## VERİ  ⟵ *sayı yok; registry-alanları + tavan-etiketleri var; yorum yok*

### Tablo R — Registry (doğrulanmış API-v2 tekil çekme; 2026-11-04; TASLAK + K12f)

| No | Kayıt (URL + tarih) | Müdahale (registry kısa) | Birincil sonlanım (kayıttaki ifade) | Durum + n + tarih | Kilo-birincil mi? | MATRİKS-TAVANI (her satırda) | DOZ-TAVANI (her satırda) |
|---|---|---|---|---|---|---|---|
| R1 | NCT00868673 — https://clinicaltrials.gov/study/NCT00868673 (API v2 doğrulandı 2026-11-04; first-post 2009-03-25; last-update 2010-07-09) | Düşük-fruktoz (<10 g/gün × 2 hf → <20 g/gün × 4 hf) vs normal-fruktoz (50–70 g/gün) + her iki kolda 1500/1800/2000 kcal Harris-Benedict kısıtlaması; Meksiko Şehri, BMI>25, 18–60y | "Somatometry: including weight, height, BMI, % Body fat, waist and hip index, and blood pressure" (haftalık 6-hf izlem) | COMPLETED; n=120 (registry ACTUAL; yayında 131 randomize bildirimi var — uyumsuzluk TASLAK-notu, sayı taşınmadı); 2009-03→2009-09 (birincil), 2010-02 tamamlama | EVET — somatometri-paketi içinde kilo-birincil | TAVAN-AŞILAMAZ: düşük-kol izole-kısıtlama, normal-kol çoğunlukla bütün-meyve-doğal-fruktoz (meyve-lifi/poliphenol/çiğneme ile paket); sıvı-katı ayrışmadı, ED/NOVA/palatabilite-ayarı kayıt alanında YOK → bağımsız-fruktoz kanıtı DEĞİL | TAVAN: <20 g/gün vs 50–70 g/gün fizyolojik bantta (E1); AMA 6-hf + tek-kesit-doz (doz-yanıt YOK) → eşik/eğri çıkarılamaz; D3z-tavanını aşamaz |
| R2 | NCT01050140 — https://clinicaltrials.gov/study/NCT01050140 (API v2 doğrulandı 2026-11-04; last-update 2012-07-04) | %25-diyet-enerjisi fruktoz vs %25 glukoz, 14 gün (önce enerji-dengeli sonra aşırı-besleme fazı); santral-kilolu erkek, düşük-bazal-fruktoz; Nottingham | "Liver triglyceride content" (2 hf) | COMPLETED; n=32 (BMI 25–32, erkek 18–50y, düşük-bazal-fruktoz seçili); 2010-01→2010-12 (birincil), 2011-04 tamamlama | HAYIR — karaciğer-TG-birincil (kilo/vücut-kompozisyonu ikincil bağlam; bu dosyada fruktoz-glukoz köprüsü olarak tutulur) | TAVAN-AŞILAMAZ: her iki şeker aynı taşıyıcıda AMA sıvı-formda verilir; katı-matriks, ED-farkı, NOVA, palatabilite-ayarı kayıt alanında YOK → bağımsız-fruktoz kanıtı DEĞİL | TAVAN-AŞILAMAZ: %25E fruktoz aşırı-doz (popülasyon ~%9–10E'nin ~2.5 katı); 14-gün akut-maruziyet → kronik-kilo-tavanı SIFIR; normal-doz kanıtı DEĞİL |
| R3 | NCT01797042 — https://clinicaltrials.gov/study/NCT01797042 (API v2 doğrulandı 2026-11-04; last-update 2014-09-30) | Fruktoz %9 vs glukoz %9 vs HFCS %18 vs sükroz %18, şekerli-süt taşıyıcılı, 10 hf günlük-tüketim; BMI 21–33, 20–60y; Rippe Lifestyle Institute | Çift-birincil: "Changes in the acute metabolic and hormonal response" + "Changes in fat content of skeletal muscle and liver" (Baseline→10 hf) | COMPLETED; n=366 (en büyük fruktoz-RKÇ kaydı bu sette); 2012-03→2013-05 (birincil), 2014-07 tamamlama | HAYIR — karaciğer/kas-yağı + akut-hormonal-birincil; kilo SEkonder: "Change in body mass and body composition" (Baseline→10 hf) | TAVAN-AŞILAMAZ: tüm şekerler şekerli-süt matriksinde (süt-proteini/kalsiyum/sıvı-ED ile paket); sıvı-katı/ED/NOVA/palatabilite-ayarı kayıt alanında YOK → bağımsız-fruktoz kanıtı DEĞİL | TAVAN: %9–%18 popülasyon-tipik-bant (E1-fizyolojik); AMA tek-süre (10 hf) + doz-kol-etiketi süt-kalorisiyle iç-içe → doz-yanıt eğrisi çıkarılamaz |
| R4 | NCT01061346 (PBRC 29025) — https://clinicaltrials.gov/study/NCT01061346 (API v2 doğrulandı 2026-11-04; last-update 2016-01-25) | 3-kol: %20-yağ+%20-glukoz-içeceği vs %40-yağ+%20-glukoz-içeceği vs %40-yağ+%20-fruktoz-içeceği; 7-gün run-in + ~14-gün müdahale; Pennington | "Evidence to determine whether intake in beverages that provide 20% fructose or a similar beverage made with glucose given with a higher fat diet has an effect on your body weight, blood pressure, fats in your liver or your blood sugar" (One Month; kompozit-birincil) | COMPLETED; n=19 (BMI 25–35 + metabolik-risk-koşullu, 28–55y); 2009-10→2015-03 | EVET (kompozit) — kilo + KB + karaciğer-yağı + glisemi tek-birincil-cümlede (ayrışmamış; TASLAK-notu) | TAVAN-AŞILAMAZ: yağ-düzeyi (%20 vs %40) × şeker-türü (fruktoz vs glukoz) iç-içe; içecek + yüksek-yağ-öğünü matriksi; ED/NOVA/palatabilite-ayarı kayıt alanında YOK → bağımsız-fruktoz kanıtı DEĞİL | TAVAN-AŞILAMAZ: %20-içecek-enerjisi yüksek-doz + n=19 + ~3-hf → popülasyon-kapanışı YOK; normal-doz kanıtı DEĞİL |
| R5 | NCT05761301 (ALN-KHK-001) — https://clinicaltrials.gov/study/NCT05761301 (API v2 doğrulandı 2026-11-04; last-update 2025-05-07) | ALN-KHK (hepatik ketohexokinaz-RNAi, SC tek-doz Part-A / çoklu-doz Part-B) vs plasebo; Part-A BMI 27–34.9 sağlıklı, Part-B BMI 30–39.9 T2DM; fruktoz-tolerans-testi (FTT) farmakodinamiği | Part-A: "Frequency of Adverse Events" (9 ay); Part-B: "Frequency of Adverse Events" (12 ay) — kilo-birincil DEĞİL | TERMINATED (business reasons, not safety); n=49 ACTUAL (Part-A 40 + Part-B akışı); 2023-03-10→2025-04-03; ABD (11 merkez) + Kanada (4 merkez) | HAYIR — güvenlik-birincil (fruktokinaz-hedef-ilişki köprüsü; kilo-birincil DEĞİL) | TAVAN-AŞILAMAZ: ilaç-hedef-ilişkisi diyet-fruktoz-matriksinden bağımsız DEĞİL; diyet-matriksi (sıvı-katı/ED/NOVA) kayıt alanında kontrol edilmedi → diyet-fruktoz kanıtı DEĞİL (mekanizma-köprüsü tavanı) | TAVAN: FTT suprafizyolojik-fruktoz-yükü + tek/çoklu-ilaç-dozu; kronik-diyet-dozu DEĞİL → doz-yanıt eğrisi bu kayıttan çıkarılamaz |
| R6 | NCT04559568 (LY3522348 J2U-MC-YBAA) — https://clinicaltrials.gov/study/NCT04559568 (API v2 doğrulandı 2026-11-04; results-first-post 2025-11-04) | LY3522348 (oral dual KHK-A/C inhibitörü; Part-A tek-artan-doz 5–380 mg, Part-B çoklu-doz 50/120/290 mg × 14 gün + midazolam-DDI) vs plasebo; sağlıklı, BMI 18.5–40 | "Number of Participants With One or More SAEs Related to Study Drug" (Part-A D14 / Part-B D28) — kilo-birincil DEĞİL | COMPLETED; n=65 (Daytona Beach, ABD tek-merkez); 2020-10-15→2021-08-17 | HAYIR — güvenlik/PK-birincil (KHK-A+C dual-blokaj köprüsü; kilo-birincil DEĞİL) | TAVAN-AŞILAMAZ: sağlıklı-gönüllü + fruktoz-içeceği-PD; diyet-matriksi kontrol edilmedi; KHK-A vs KHK-C izoform-ayrımı kilo-sonlanımına taşınmadı → diyet-fruktoz kanıtı DEĞİL | TAVAN: 5–380 mg tek-doz + 14-gün çoklu-doz; fruktoz-PD akut → kronik-kilo-tavanı SIFIR |
| R7 | NCT06089265 (KHKi in HFI) — https://clinicaltrials.gov/study/NCT06089265 (API v2 doğrulandı 2026-11-04; last-update 2024-01-24) | PF-06835919 300 mg/gün × 9 gün (HFI hastaları, n=3) vs tedavisiz sağlıklı-referans (n=5); kademeli oral-fruktoz/glukoz-yükü (kör); Maastricht | 8'li-birincil: intestinal-fruktoz-toleransı (VAS + bulantı) + renal-tolerans (idrar pH/glukoz/fosfat/aminoasit) + hepatik-tolerans (serum-glukoz/fosfat) — 9 gün | COMPLETED; n=8 ACTUAL (3 HFI + 5 sağlıklı); 2023-06-15→2023-11-30; Hollanda tek-merkez | HAYIR — tolerans-birincil (nadir-hastalık-mekanizma köprüsü; kilo-birincil DEĞİL) | TAVAN-AŞILAMAZ: HFI-patolojisi genel-popülasyona genellenemez; ALDOB-kayıplı zeminde KHK-blokajı; diyet-matriksi YOK → bağımsız-fruktoz kanıtı DEĞİL | TAVAN-AŞILAMAZ: n=3-tedavili + 9-gün akut-yük; doz-yanıt YOK → kilo-tavanı SIFIR |

- **Dağılım ölçüsü:** Yok (etkililik sayısı alınmadı; K12f tavanı gereği Fig-sayısı taşınmadı) ← *(SEM ise SD'ye çevir kuralı bu kayda uygulanmadı — sayı yok)*
- **Baz değer (K8):** Yok — mutlak + baz karşılanmadı (K8); sayı-yorumu yapılamaz
- **Doz–yanıt (K4):** Yok — fruktoz dozu registry'de standardize değil (g/gün vs %E); monotoniklik değerlendirilemedi
- **Zaman seyri:** Yok (registry-tarihleri izlem-etkinliği değildir)
- **Etki büyüklüğü (standardize):** Yok (TASLAK)
- **Dropout / kayıp veri:** Yok (registry-alanı bu taramada çekilmedi → TASLAK + K12f)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Yok (Fig-sayısı K12f tavanı gereği alınmadı)

### Tablo V — Varyant / fruktokinaz iskeleti (başlık/özet-tavanı; TASLAK; Fig-sayısı YOK)

| No | Varyant / eksen (başlık/özet düzeyi) | Kaynak (başlık + erişim; tam-metin YOK) | Özet-düzeyi sinyal (kanıt değil, arama-notu) | MATRİKS-TAVANI | DOZ-TAVANI |
|---|---|---|---|---|---|
| V1 | KHK rs2119026 (fruktokinaz yaygın-varyantı) — Toronto nutrigenomik kohortu | Başlık: "Genetic Polymorphisms in Fructokinase and Aldolase B, and Biomarkers of the Metabolic Syndrome" (hdl:1807/81173, 2017; özet-tavanı) | Özet-bildirimi: KHK-varyantı ↔ fruktoz-alımı / MetS-biyobelirteçleri arasında ilişki YOK | TAVAN-AŞILAMAZ: FFQ-öz-bildirim + tek-varyant; matriks-ekseni (sıvı-katı/ED/NOVA) ayrışmadı → null varyant-tavanını aşamaz, matriks-karıştırmayı dışlamaz | TAVAN: FFQ-fruktoz-dozu + yaygın-varyant-küçük-etki; doz-yanıt YOK → H05-bağımsız-kanıt DEĞİL |
| V2 | ALDOB rs1929480 / rs515313 (aldolaz-B yaygın-varyantları) — aynı kohort | Aynı başlık/özet (hdl:1807/81173, 2017; özet-tavanı) | Özet-bildirimi: ALDOB rs1929480 ↔ Doğu-Asyalılarda düşük-HDL; rs515313 ↔ Güney-Asyalılarda fruktoz×TG-etkileşimi (alt-grup) | TAVAN-AŞILAMAZ: etnik-alt-grup + FFQ-matriksi; NOVA/ED-ayarı özet-alanında YOK → bağımsız-kanıt DEĞİL (alt-grup-tavanı) | TAVAN: alt-grup-dozu + küçük-n-etkileşimi; çoğul-karşılaştırma-düzeltmesi özet-düzeyinde bilinmiyor → doz-eğrisi YOK |
| V3 | KHK-A vs KHK-C izoform-ekseni (mekanizma-köprüsü, insan-ilaç PD) | LY3522348 başlık/özeti (dual KHK-A/C inhibitörü; Diabetes Ther 2025; PMID 40358849 — başlık-düzeyi) + ALN-KHK FTT-PD özeti (ADA 2024: serum-fruktoz-EAA artışı, FGF21-düşüşü — özet-düzeyi) | Özet-bildirimi: KHK-blokajı → FTT-sonrası serum-fruktoz-EAA artışı + idrar-fruktoz-fraksiyonu artışı (hedef-ilişki) | TAVAN-AŞILAMAZ: akut-FTT-matriksi; kronik-diyet-matriksi YOK → kilo-mekanizması kanıtı DEĞİL | TAVAN: akut-FTT-yükü + kısa-ilaç-maruziyeti → kronik-kilo-dozu YOK |

### Tablo C — Ülke / zaman serisi + H01/UPF-ayarı (registry-alanı taraması; TASLAK)

| Dönem | Ülke (registry `locations`) | Kayıt(lar) | H01/UPF-ayarı registry alanında var mı? | Konfounder-iskelet notu |
|---|---|---|---|---|
| 2009-03→2010-02 | Meksika (Meksiko Şehri, tek-merkez) | R1 NCT00868673 | YOK — `descriptionModule/outcomesModule/eligibilityModule` taramasında UPF/NOVA/ED/protein/lif-ayarı geçmiyor | Düşük-kol vs meyve-matriksli-kol; H01-tavanıyla okunur |
| 2009-10→2015-03 | ABD (Baton Rouge, Pennington, tek-merkez) | R4 NCT01061346 | YOK — yağ×şeker tasarımı; UPF-ayarı geçmiyor | Yağ-düzeyi fruktoz-etkisiyle iç-içe (H01/ED-tavanı) |
| 2010-01→2011-04 | Birleşik-Krallık (Nottingham, tek-merkez) | R2 NCT01050140 | YOK — %25E izoenerjetik şeker-karşılaştırması; UPF-ayarı geçmiyor | Sıvı-taşıyıcılı akut-maruziyet (matriks-tavanı) |
| 2012-03→2014-07 | ABD (Celebration-Florida, Rippe, tek-merkez, endüstri-sponsorlu) | R3 NCT01797042 | YOK — süt-taşıyıcılı tasarım; UPF-ayarı geçmiyor | Süt-matriksi + endüstri-sponsorluğu (K11-notu, veriyi geçersiz kılmaz) |
| 2020-10→2021-08 | ABD (Daytona Beach, Lilly/Covance, tek-merkez) | R6 NCT04559568 | UYGULANAMAZ — sağlıklı-gönüllü faz-1 güvenlik; diyet-UPF kaydı yok | KHK-A/C dual-blokaj; kilo-sonlanımı yok |
| 2023-06→2023-11 | Hollanda (Maastricht, tek-merkez) | R7 NCT06089265 | UYGULANAMAZ — nadir-hastalık pilotu; diyet-UPF kaydı yok | HFI-zemini; popülasyon-genellenemez |
| 2023-03→2025-04 | ABD (11 merkez) + Kanada (4 merkez) | R5 NCT05761301 | UYGULANAMAZ — siRNA güvenlik/FTT-PD; diyet-UPF kaydı yok | Çok-merkezli zaman-serisi ucu; TERMINATED (business) |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-04 taramasında fruktoz-RKÇ ekseninde kilo-birincil registry kaydı VAR (R1 somatometri-paketi-birincil; R4 kompozit-birincil içinde kilo). En büyük kayıt R3 (n=366) kilo-ikincildir; R2 karaciğer-TG-birincildir. Fruktokinaz ekseni registry-düzeyinde mevcut (R5 ALN-KHK siRNA + R6 LY3522348 dual-inhibitör + R7 PF-06835919 HFI-pilotu). Yaygın-varyant ekseni özet-düzeyinde mevcut (V1 KHK-null + V2 ALDOB-alt-grup). Hiçbir satırda UPF/ED/protein/lif-ayarlı bağımsız-fruktoz analizi kayıtlı değil (Tablo C).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu tablo fruktoz-etkisi BÜYÜKLÜĞÜ göstermez (sayı alınmadı). R1'deki registry-n (120) ile yayın-n (131) uyumsuzluğu çözülmeden etkililik okunamaz. R5 TERMINATED'dır (business-gerekçeli); "bekleyen-kayıt = gelecek-pozitif" okunamaz. R5–R7 kilo-birincil DEĞİLDİR; KHK-hedef-ilişkisi kilo-kanıtı değildir. V2 alt-grup-sinyali bağımsız-kanıt değildir.
- **Nedensellik etikesi (K6):** N/A — uygulanamaz (maruziyet-sonuç çifti test edilmedi; registry-varlık + birincil-sonlanım sınıflaması nedensellik kurmaz; konfounder iskeleti yalnızca alternatif-açıklama listeler).
- **Ters nedensellik kontrolü (K7):** Açık — değerlendirilemedi (etkililik verisi yok; kohort-tasarımı bu kayıtta yok; R5–R7 akut-mekanizma/FTT, ters-yönü dışlamaz).
- **İnsana çeviri mesafesi:** Uzak — kısa-süreli/seçili-popülasyon + sağlanan-içecek/süt-matriksi + küçük-n (R4 n=19, R7 n=8) + sonuçsuz/sonlandırılmış-kayıt (R5) → serbest-yaşam popülasyon-kapanışı için önce tamamlanmış-kayıt + ayarlı-analiz gerekir.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Bu kayıt bir tarama kaydıdır; yazar-iddiası yok. Registry-sponsor özet cümleleri veri olarak alınmadı (K1 — registry-özet cümlesi veri değildir). V1–V3 özet-cümleleri yalnızca arama-notudur, iddia değildir.
- **Veriyle uyumlu mu:** değerlendirilemedi (TASLAK) · **Fark nerede:** tam-metin okunmadan uyum-değerlendirmesi yapılmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) ClinicalTrials.gov API `query.term` gevşek-eşleşme yapar; bu dosya tekil-NCT çekmelerine dayanır, tam-Boolean havuz-eşdeğeri birebir koşturulmadı — eksik-kapsama riski (TASLAK+K12f). (2) Yalnızca ClinicalTrials.gov bakıldı; ICTRP/EU-CTIS/EudraCT taranmadı. (3) Başlık/özet-tavanı: tam-metinler okunmadı; makro-kompozisyon, UPF-ayarı, SES-analitik-detayı çıkarılmadı. (4) KOL-kapsamı tek-aileyle sınırlı (registry+fruktokinaz); prospektif-kohort/RKÇ-meta bu dosyada YOK (diğer kollara taşma yok). (5) R1'de registry-n (120) vs yayın-n (131) uyumsuzluğu çözülmedi. (6) R4 birincil-sonlanımı kompozit-tek-cümle (kilo/KB/karaciğer/glisemi ayrışmamış).
- **İstatistik sorunları:** Güç/örneklem hesabı yok (varlık-taraması). Registry-n toplamı (≈601) güç-toplamı değildir; planlanan+tamamlanan karışık. Çoklu-kayıt, alt-grup (V2 etnik-alt-grup), test-uygunluğu değerlendirilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Sponsor bilgisi tablo-dışı bırakıldı (R3 Rippe-endüstri, R5 Alnylam-endüstri, R6 Lilly-endüstri, R7 Pfizer-işbirliği kayıt-beyanında mevcut; çıkarım yapılmadı — TASLAK).
- **Tekrarlanabilirlik (K10):** Sorgu NCT-listesi + erişim-tarihi (2026-11-04) yukarıda; aynı `/api/v2/studies/{NCT}` çağrılarıyla tekrarlanabilir. API indekslemesi zamanla değişir; `totalCount`/durum anlıktır. Bağımsız tekrar yok; etki-büyüklüğü tekrarı bu kaydın konusu değil.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** Yeni iddia üretilmedi (TASLAK kuralı).
- **Bu çalışmanın zayıflattığı iddia(lar):** Yeni iddia üretilmedi (TASLAK kuralı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yok (görev tek-arama-ailesiyle sınırlı; yeni Fig-sayısı taşıyan kaynaklar K12f tavanı gereği çıkarıldı). Registry-`referencesModule` PMID'leri (23872500, 25496265, 40358849) yalnızca kayıt-içi-atıf olarak listelenir, okuma-önerisi değildir.
- **Açtığı veri açığı:** (1) ICTRP/EU-CTIS'te fruktoz kilo-birincil ek-kayıt var mı? (2) Tamamlanmış R1/R3/R4 kayıtlarında UPF/ED/protein/lif-ayarlı yeniden-analiz mevcut mu? (3) R5 sonlandırma-sonrası Part-B verisi yayınlanacak mı? (4) KHK varyant×diyet-etkileşimini test eden kilo-birincil RKÇ var mı?
- **Doğrulama URL'leri (erişim 2026-11-04):** https://clinicaltrials.gov/api/v2/studies/NCT00868673 · https://clinicaltrials.gov/api/v2/studies/NCT01050140 · https://clinicaltrials.gov/api/v2/studies/NCT01797042 · https://clinicaltrials.gov/api/v2/studies/NCT01061346 · https://clinicaltrials.gov/api/v2/studies/NCT05761301 · https://clinicaltrials.gov/api/v2/studies/NCT04559568 · https://clinicaltrials.gov/api/v2/studies/NCT06089265
