# VA-190s K5 — DEMİR-KİLO-NULL-KARŞITI + TERS-NEDENSELLİK (adversarial, Figür-düzeyi)

> Brifing (T438 VA-190 K5): Tek görev — demir-kilo-null-karşıtı + ters-nedensellik Figür düzeyinde tara, kayıt yaz. KONU: demir/ferritin/hepsidin; PFAA/PFAS DEĞİL (bu kayıtta PFAA/PFAS araması/yorumu YOK).
> Analitik paket: CRP-sönümü + ters-yön + H34-paketi; beklenen prospektif-null bandı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> Kural: abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–2 + Fig 2–5 + Supplement-atıflarından (PMC9971727 full-text) + daha önce Fig-doğrulanmış VA-190 bloklarından (Davis Tablo 3/Fig 2; Yanoff Fig 1–2/Tablo 2; STRIDE Tablo 3–6/Fig 1–2) alınmıştır. ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> Kural K1: Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (V1–V5).
> Aleyhte-veri notu: Bu K5 kaydında aleyhte-veri = null/TERS-yön lehinedir ve VERİ'de tam dolduruldu (V1 forward-null dörtlüsü + V2 reverse-pozitif üçlüsü + V3 CRP-tam-sönüm + V4 prospektif-YOK bandı).

---

## KÜNYE
- **Başlık:** Iron status and obesity-related traits: A two-sample bidirectional Mendelian randomization study
- **Yazarlar / yıl / dergi:** Zhou Z, Zhang H, Chen K, Liu C / 2023 / Front Endocrinol (Lausanne) 14:985338
- **DOI / PMID:** 10.3389/fendo.2023.985338 / PMID 36864839 · PMCID PMC9971727
- **Tam metne erişildi mi:** evet (PMC9971727 tam-metin + Fig 1–5 + Tablo 1–2 + Results §3.1/§3.2 + Discussion mekanizma-notu okundu; sayılar Results/Tablo/Fig'den, abstracttan alınmadı)
- **Supplement okundu mu:** evet-atıf-düzeyi (DataSheet_1.xlsx: Supplement Tablo 1–13; Image_1.pdf: Supplement Fig 1/3/4 leave-one-out + radial; R²/F + Steiger + MR-PRESSO/RadialMR eleme notları metin-içi atıftan doğrulandı, ham satır-satır açılmadı — ana Fig/Tab yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T438 VA-190 K5 adversarial

## SINIFLANDIRMA
- **D kodu:** D5 (iki-örneklem iki-yönlü Mendel-randomizasyonu + duyarlılık-MR + pleiotropi/heterojenite + Steiger-yön-testi)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = BMI/WHR-artırıcı allel-yükü + demir-statüsü SNP-enstrümanları (P<5e-8, LD r²=0.001/kb=5000, F>10); insanda ölçülen aralık = Avrupa GWAS popülasyon-aralığı (GIS + GIANT) ; oran ≈ 1 kat (enstrümantal, fizyolojik-dışı manipülasyon yok)
- **İlgili katman(lar):** L5 (sistemik demir durumu ↔ adipozite; ferritin/demir/TSAT/TIBC × BMI/WHR) + L10 (konfounder/yön-metodolojisi: inflamasyon/hepsidin ters-yönü)
- **İlgili hipotez kartı/kartları:** VA-190 (H35 demir-sürücüsü; bu kayıt ALEHTE-tavan: ileri-null + geri-pozitif)
- **Rakip model bağlantısı:** M-OBS (test edilen: gözlemsel ferritin-BMI korelasyonunun nedensel-çözümü) + M-CIRC/M-DEV alternatifi dışlanmadı (tek-ölçüm GWAS-özeti, yaş/cinsiyet-tabakası yok)

## TASARIM
- **Model sistemi:** insan; Avrupa-köken GWAS-özet-istatistikleri (GIS demir: İzlanda deCODE + İngiltere INTERVAL + Danimarka Donör; GIANT BMI/WHR); cinsiyet/yaş-tabakası yok (özet-düzeyi sınırı)
- **n:** demir GWAS: ferritin ≤246.139 / demir ≤163.511 / TIBC ≤135.430 / TSAT ≤131.471; obezite GWAS: BMI 322.154 / WHR 212.244; enstrüman: ileri-yön ferritin 19–20 + demir 5 + TIBC 8 + TSAT 5 SNP; geri-yön BMI 48–55 + WHR 18–21 SNP; **biyolojik replikat** yok (özet-istatistik) / teknik replikat yok
- **Süre:** ömür-boyu genetik-maruziyet (MR) → tek-nokta GWAS-sonlanımı; izlem-aralığı yok
- **Maruziyet / müdahale:** müdahale YOK; ileri-yön maruziyeti = genetik-demir-statüsü (4 biyobelirteç); geri-yön maruziyeti = genetik-BMI/WHR
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi allel-kontrastı; negatif-kontrol-alleli yok ama MR-Egger-intercept (yönlü-pleiotropi) + Cochran-Q (heterojenite) + MR-PRESSO/RadialMR (aykırı-temizliği) + leave-one-out + Steiger-yön-testi
- **Randomizasyon:** yok (Mendel-enstrümantal; mayoz-randomizasyonu varsayımı) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (özet-istatistik; Westat-tipi dış-analiz yok)
- **Birincil sonlanım (önceden belirlenmiş):** IVW-multiplicative-random-effects birincil + MR-Egger/weighted-median/maximum-likelihood tutarlılık + Bonferroni (ileri 0.025; geri 0.0125) — Fig 2/3 forest + Fig 4/5 scatter + Tablo 1/2
- **Ölçüm yöntemi:** GIS demir-paneli (ferritin = depo, demir = dolaşım, TSAT = serum-demiri/TIBC, TIBC = doğrudan) + GIANT BMI/WHR; TwoSampleMR + RadialMR (R 4.0.3); F = (R²/k)/([1−R²]/[n−k−1]), eşik F>10
- **Kayıt (registry) no ve protokol uyumu:** (K9) MR-protokolü; ön-kayıt yok (yöntem-makalesi); sonlanım-kayması yok (4×2 ileri + 2×4 geri matrisi tamamı raporlu, Fig 2–5 + Tablo 1–2)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan GWAS-özeti).
Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı full-text Results/Tablo/Fig; abstracttan sayı YOK*

### V1. İleri-yön NULL — genetik-demir-statüsü → BMI/WHR (Fig-düzeyi; **prospektif-null bandının çekirdeği ★**)

| Maruziyet → Sonlanım | IVW(re) birincil β (%95 CI) | p (Bonferroni eşiği 0.025) | Tutarlılık / duyarlılık | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| ★ ferritin → BMI | 0.016 (−0.030–0.063) | 0.490 (null) | Egger 0.018 p=0.774 + medyan 0.039 p=0.296 + ML 0.017 p=0.559, aynı-null; Q+Egger-intercept p>0.05 | Tablo 1 + Results §3.1 + Fig 2A |
| ferritin → WHR | 0.001 (−0.060–0.061) | 0.985 (null) | üç-duyarlılık aynı-null | Tablo 1 + Fig 2A |
| demir → BMI | −0.055 (−0.137–0.027) | 0.190 (null) | Egger 0.056 p=0.682 + medyan −0.045 p=0.390 + ML −0.055 p=0.220 | Tablo 1 + Fig 2B |
| demir → WHR | −0.070 (−0.148–0.009) | 0.081 (null) | aynı-null | Tablo 1 + Fig 2B |
| TIBC → BMI | −0.031 (−0.107–0.045) | 0.424 (null) | Egger −0.055 p=0.670 + medyan −0.032 p=0.511 | Tablo 1 + Fig 2C |
| TIBC → WHR | −0.009 (−0.094–0.077) | 0.838 (null) | aynı-null | Tablo 1 + Fig 2C |
| TSAT → BMI | 0 (−0.091–0.091) | 0.993 (null) | Egger 0.059 p=0.749 + medyan 0.029 p=0.521 | Tablo 1 + Fig 2D |
| TSAT → WHR | 0.020 (−0.041–0.081) | 0.526 (null) | aynı-null | Tablo 1 + Fig 2D |
| Enstrüman-gücü | ferritin F 10–86 (19/20 SNP); demir F 10–86 (5 SNP); TIBC (8 SNP); TSAT (5 SNP) | — | MR-PRESSO + RadialMR aykırı-temizliği sonrası robust; leave-one-out tek-SNP-dışı-bırakma sonucu değiştirmiyor; Steiger yön-doğru | Results §3.1 + Supplement Tablo 2–5/8–11 + Fig S1/S3 |

### V2. Geri-yön POZİTİF — genetik-BMI → demir-statüsü (Fig-düzeyi; **ters-nedensellik ★**)

| Maruziyet → Sonlanım | IVW(re) birincil β (%95 CI) | p (Bonferroni eşiği 0.0125) | Tutarlılık / duyarlılık | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| ★ BMI → ferritin | 0.077 (0.038–0.116) | 1.18E-04 (pozitif) | Egger 0.128 p=0.035 + medyan 0.086 p=0.004 + ML 0.078 p=1.35E-04, aynı-yön; Q+Egger p>0.05 | Tablo 2 + Results §3.2 + Fig 3A + Fig 4A-scatter |
| ★ BMI → demir | −0.066 (−0.106–−0.026) | 0.001 (negatif) | ML −0.065 p=0.005 aynı-yön; Egger −0.116 p=0.091 yön-uyumlu/güç-sınırı | Tablo 2 + Fig 3A |
| ★ BMI → TSAT | −0.080 (−0.124–−0.037) | 3.08E-04 (negatif) | Egger −0.161 p=0.031 + medyan −0.086 p=0.021 + ML −0.080 p=0.002 | Tablo 2 + Fig 3A |
| BMI → TIBC | 0.048 (0–0.096) | 0.052 (null) | Egger/medyan/ML null-uyumlu | Tablo 2 + Fig 3A |
| WHR → ferritin | 0.082 (0.023–0.141) | 0.006 (nominal) | ANCAK Egger 0.051 p=0.722 + medyan 0.063 p=0.174 tutarsız → YETERSİZ-kanıt (yazar-hükmüyle) | Tablo 2 + Results §3.2 + Fig 3B |
| WHR → demir/TIBC/TSAT | −0.050 / 0.097 / −0.035 (üçü de CI sıfırı kapsar) | 0.172 / 0.055 / 0.431 (null/tutarsız) | Egger/medyan tutarsız | Tablo 2 + Fig 3B + Fig 4B |
| Enstrüman-gücü | BMI 48/48/53/55 SNP + WHR 20/20/21/18 SNP; F 10–97 | — | aykırı-temizliği sonrası; leave-one-out stabil; Steiger yön-doğru | Results §3.2 + Supplement Tablo 6–7/12–13 + Fig S4 |

### V3. CRP-sönümü — BKİ–ferritin %100 inflamasyon-aracılığı (Fig-düzeyi; Davis 2022 ABD-WRA paketi)

| Sonlanım | Sayı | Kaynak (Fig/Tab) |
|---|---|---|
| ABD WRA n | 3024 (%56.3 fazla-kilolu/obez) | Tablo 1 (PMC9718651) |
| Tanımlayıcı: BKİ ort / CRP geo-ort / ferritin geo-ort | 27.9 kg/m² (%95 CI 27.4–28.5) / 1.8 mg/L (1.7–1.9) / 28.6 µg/L (27.5–29.8) | Tablo 1 |
| TOPLAM etki: +1 BKİ birimi → ferritin | +%1.3 (%95 CI 0.6–2.0, sıfırı KAPSAMIYOR) | Tablo 3 |
| ★ DOĞRUDAN etki (CRP-sonrası) | −%0.03 (%95 CI −1.0–0.08, sıfırı KAPSIYOR → anlamsız) | Tablo 3 |
| DOLAYLI etki (CRP üzerinden) | +%1.3 (%95 CI 1.0–1.7) | Tablo 3 |
| Aracılık payı (ABD) | %100 (tamamı CRP üzerinden; AGP yok) | Tablo 3 + Fig 2 |
| Kontrast: UMIC/HIC 6 anketin 5'inde BKİ–ferritin pozitif; Azerbaycan/Meksika %60–71 kısmi, Kolombiya %19 | heterojen-aracılık (evrensel-tam-sönüm DEĞİL) | Tablo 3 + Fig 2 + Results-metin |

### V4. Prospektif-null bandı — donör-RKÇ + registry + prospektif-YOK + eklemli-YOK (Fig-düzeyi YOK-kanıtları)

| Kol | Sayı | Kaynak (Fig/Tab) |
|---|---|---|
| STRIDE donör-RKÇ (NCT02245321, n=692 randomize/393 tamamlayan, 19/38 mg Fe/gün, 2 yıl) | ferritin Δ +10.3/+18.3/+16.7 ng/mL (kontrole karşı +10.0/+17.5/+15.9, p<0.0001); final 20.6/18.2 vs 31.2/30.8/33.0; <26 ng/mL −%50 (p<0.0001); <12 ng/mL −%70+ (p≤0.002); 19 vs 38 mg eşdeğer (p=0.67–0.76) | Tablo 3/4/5 + Fig 2 (PMID 26813849) |
| ★ STRIDE adipozite-sonlanımı | kilo / BMI / yağ ÖLÇÜLMEDİ — DONÖR-ADİPOZİTE-YOK (ağırlık yalnızca Tablo 5–6 kovaryatı) | metin + tüm-Tablo/Fig-taraması |
| Registry kilo-birincil | 0/10 (R1 HOMA+KB-birincil; R2 HbA1c-birincil; R3–R7 demir/Hb/transfüzyon-birincil; R8–R10 mikro-besin/glisemi/B12-birincil) | va190-registry-hem-tavan Tablo R |
| Prospektif ferritin→adipozite Fig-düzeyi | YOK (957-hit TEK-sorguda Fig-düzeyli üçlü tamamlanmadı; R1/R2/R3 lite/özet-düzeyinde kaldı, Fig açılmadı) | va190-prospektif-ferritin |
| Eklemli demir-trend × adipozite-serisi | 0 (289-hit TEK-sorgu ilk-25: 25/25 AYRI; dörtlü 0) | va190-demir-trend-eklemli |
| Ham-korelasyon tavanı (Yanoff n=406) | Fig 1c ferritin-BMI r²=0.002 p=0.11 ns; Fig 2c yağ-kütlesi-ferritin r²=0.001 p=0.59 ns; CRP r²=0.20/0.22; demir-modeli r²=0.31 (ferritin %1, sTfR %76) | Fig 1–2 + Tablo 2 (PMID 17438557) |

### V5. H34-paketi ayrıştırması (bu kayıtta VERİ DEĞİL — paket-karıştırıcı notu; PFAA/PFAS YOK)
- Demir 1.98× seküler-artışı, niasin 2.07× fortifikasyon-paketiyle aynı-pencerede yükselir (veri-aciklari VA-190/VA-191); VA-17b n=33.771'de niasin-BMI β +0.123 (p=0.32) nulldur; NNMT mekanizması güçlü (adipoz-en-yüksek) ama popülasyon-kaymasını açıklamaz. Bu yüzden ekolojik demir-trendi tek-başına demir-sürücüsü kanıtı sayılmaz — H34-paketi ayrışmadan VA-190 ekolojik-kolu kurulamaz. Bu paragraftaki sayılar proje-analiz bağlamıdır, Fig-VERİ değildir; bu kaydın Fig-hükmü V1–V4'tedir.

- **Dağılım ölçüsü:** V1/V2 β (%95 CI) + p (IVW-re birincil; fe Egger/medyan/ML tutarlılık) ← *(SEM değil; çeviri gerekmez)*; V3 geometrik-ort (%95 CI) + aracılık-%değişim (%95 CI); V4 geo-ort (%95 CI)/prevalans/Δ-p
- **Baz değer (baseline) ve mutlak ölçek:** (K8) V1/V2 GWAS-özeti (tek-ölçüm baz-yok; N'ler TASARIM'da); V3 ABD-bazı: ferritin 28.6 µg/L + CRP 1.8 mg/L + BKİ 27.9 → %1.3 ≈ +0.37 µg/L/BKİ-birimi; V4 STRIDE-bazı: final-kontrol ~18–21 vs müdahale ~31–33 ng/mL
- **Doz–yanıt (K4):** V1/V2 allel-yükü-sürekli (doz-basamağı yok; monotonik-eğri Fig 4/5 scatter'da doğrusal-null/pozitif); V3 sürekli-BKİ monotonik-toplam + DÜZ-doğrudan (sönüm); V4 0/19/38 mg plato (19 vs 38 eşdeğer, monotonik YOK)
- **Zaman seyri:** V1/V2 ömür-boyu-enstrüman (ara-ölçüm yok); V3 tek-kesit (zaman-önceliği yok — yön MR'dan); V4 2-yıl (STRIDE) + kesit/registry (yön-kurmaz)
- **Etki büyüklüğü (standardize):** V1 ileri-null β'lar −0.07–0.04 (sıfır-merkezli, dar-CI); V2 geri-pozitif β 0.077/−0.066/−0.080 (küçük-orta, CI sıfırı-dışlar); V3 sönüm-oranı %100 (toplam→doğrudan); V4 donör-demir-etkisi büyük (OR 0.18) ama adipoziteye taşınamaz
- **Dropout / kayıp veri:** V1/V2 özet-istatistik (palindromik/belirsiz-SNP + aykırı-temizliği çıkarıldı; sayılar Supplement Tablo 2–7'de); V3 analitik-n 3024 (BKİ<18.5/gebelik/sıtma-dışı); V4 STRIDE %43.2 kayıp (hap %39 vs mektup %7; tamamlayan + longitudinal-ikili-rapor)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 forest-null (8-panel sıfır-kesişimi) + Fig 3 forest-geri (3-panel sıfır-dışı) + Fig 4 BMI-scatter-eğimleri + Fig 5 demir-scatter-düzlüğü; Davis Fig 2 %100-ABD-çubuğu + Fig 1 yol-şeması (BKİ→CRP→ferritin)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (V1+V2) Genetik-demir-statüsünün 4 biyobelirteçte 8 sonlanımın 8'inde de BMI/WHR'e nedensel-etkisi YOKTUR (en-güçlü-ileri-null ferritin→BMI β 0.016 p=0.490; en-yakın-negatif demir→WHR β −0.070 p=0.081 bile eşiği geçemez; 3 duyarlılık-MR + pleiotropi/heterojenite-temizliği + Steiger aynı-null). Aynı-veride ters-yön CANLIDIR: BMI→ferritin-artışı (β 0.077 p=1.18E-04) + BMI→demir-düşüşü (β −0.066 p=0.001) + BMI→TSAT-düşüşü (β −0.080 p=3.08E-04). (V3) Bu ters-yön, ABD-temsili-örneklemde CRP ile BİREBİR kapanır: toplam +%1.3 → doğrudan −%0.03 (null) → dolaylı +%1.3, aracılık %100. (V4) Prospektif-bant bu-nullu BOZMAZ: en-büyük donör-RKÇ adipozite ÖLÇMEDİ, registryde kilo-birincil 0/10, Fig-düzeyli prospektif-üçlü YOK, eklemli-trend 0. (V5) H34-paketi (niasin 2.07×, BMI-null) ekolojik-demir-yorumunu kilitler.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (a) "Demir obezitede rol oynamaz" GÖSTERMİYOR — V1 koht Avrupa-özetidir (genelleme-sınırı), WHR→ferritin nominal-pozitifi (p=0.006) duyarlılık-tutarsızlığıyla YETERSİZ sayıldı (yok-değil, kararsız); özet-düzeyi nonlineer/pencere/cinsiyet-analizi YOK. (b) "%100-sönüm evrenseldir" GÖSTERMİYOR — Davis heterojenliği (%19–71 kısmi, Vietnam-null) tek-ülke-tavanıdır; AGP'siz-ABD tam-sönümü alt-tahmin/üst-tahmin taşıyabilir. (c) Yanoff-ham-farkı (+%41 ferritin) driver-kanıtı DEĞİLDİR — univariate-Fig null (r²≈0.001–0.002) + CRP 2.2-kat + sTfR-yüküyle ters-yönle uyumludur. (d) STRIDE-demir-başarısı kilo-başarısı DEĞİLDİR (sonlanım-yok). (e) V5 H34-null'u demir-nullu GÜÇLENDİRMEZ (ayrı-yolak; yalnızca ekolojik-karışmayı kilitler).
- **Nedensellik etiketi (K6):** İLERİ-YÖN: NEDENSEL-NULL (MR-IVW + 3-duyarlılık + temizlik + Steiger; GEREKLİ/YETERLİ/KATKILI atanamaz, KORELE-bile kurulamaz) · GERİ-YÖN: KATKILI-uyumlu (BMI→ferritin/demir/TSAT; manipülasyon-yok ama enstrümantal-öncelik + CRP-aracılık-üçgenlemesiyle) · **Gerekçe:** çift-yönlü-matrisin 8/8-ileri-null + 3/4-geri-pozitif asimetrisi
- **Ters nedensellik kontrolü (K7):** uygulanabilir: EVET · ayrıştırıcı veri: VAR (iki-yönlü-MR + CRP-aracılık-%100 + Yanoff-Fig-null/CRP-paralelliği) · hüküm: demir→obezite yönü için ARTIK-sinyal YOK (V1 8/8 null); obezite→demir yönü için POZİTİF-sinyal VAR (V2 3/4 + V3 %100-aracılık). Hepcidin/IL-6 adımı bu-kayıtta ÖLÇÜLMEDİ (Bekri-mekanizması Fig-borcu; yazar-spekülasyonu VERİ-değil).
- **İnsana çeviri mesafesi:** V1/V2 Avrupa-GWAS (popülasyon-mesafesi ORTA: Türk/ABD-genellemesi doğrudan-değil); V3 doğrudan-ABD-kadını (mesafe SIFIR, ama kesitsel-yön-sınırı MR ile kapanır); V4 donör-seçilimi (mesafe BÜYÜK: sağlıklı-bağışçı ≠ genel-popülasyon); doz E1 (RDA-düzeyi/allel-fizyolojik, çevrilebilir).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Avrupa-bireylerde BMI serum-ferritin/demir/TSAT'ın nedensel-faktörü olabilir, ama demir-statüsü BMI/WHR-değişimi yapmaz; WHR–ferritin çıkarımı ek-yöntemlerle doğrulanamadığı için dikkatli yorumlanmalı; hepsidin/IL-6 mekanizması spekülatiftir (ölçülmedi)."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazarlar ileri-nullu 8/8 + geri-pozitifi 3/4 Fig/Tablo ile birebir taşıyor; WHR-ferritin nominalini (p=0.006) duyarlılık-tutarsızlığı gerekçesiyle GERİ-ÇEKİYOR (bu-kayıt da YETERSİZ saydı); hepsidin/inflamasyon-cümleleri bu-veride ÖLÇÜLMEDİ (yorum, VERİ-değil).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (i) Özet-düzeyi MR: nonlineer-doz, yaş/cinsiyet-tabakası, BMI–WHR-korelasyonu ayrışmadı; örneklem-çakışması derecesi tahmin-edilemedi (F>10 kısmi-güvence). (ii) Davis kesitsel + ABD'de AGP-yok + tek-demir-göstergesi (sTfR/hepsidin/TSAT yok → sekestrasyon-vs-eksiklik ayrımı yok) + sekonder-analiz/ön-kayıtsız. (iii) Yanoff convenience + ırk/SES-dengesizliği + ferritin-çarpıklığı (SD>mean, log-suz-test) + %17–18 DEXA/gıda-eksikleri. (iv) STRIDE %43-kayıp + dengesiz-kayıp + mektup-demeti + adipozite-kör-noktası. (v) H34-paketi sayıları proje-analizidir (bu-kayıt-Fig-VERİsi-değil).
- **İstatistik sorunları:** V1 en-yakın-negatif (demir→WHR p=0.081) güç-sınırındadır (daha-büyük-GWAS'ta kayabilir — null-kapanışı mutlak-değil); V2 WHR→ferritin nominal-pozitifi (p=0.006) Bonferroni-altında + duyarlılık-tutarsız (kararsız, yok-değil); Davis-doğrudan-CI (−1.0–0.08) asimetrik/geniş ("sıfır" kesin-değil, "anlamsız" doğru); Tablo 2 WHR-TIBC p=0.055 sınırda-null. Çoklu-test Bonferroni-dışı-nominal okunmamalı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılar):** Zhou kamu-akademik (Chengdu + San Diego State; editör Halford/hakem Dankel/Zhao); Davis BRINDA (CDC/Emory/UC-Davis/GroundWork); Yanoff NIH-intramural; STRIDE NIH-kan-merkezi. Tasarım-seçimine etkisi görülmedi.
- **Tekrarlanabilirlik (K10):** çalışma-İÇİ-tekrar VAR (4-biyobelirteç × 3-duyarlılık aynı-null; geri-yön 3-pencerede aynı-yön) + çalışma-DIŞI-yön-uyumu VAR (Wang 2023 obezite→IDA-MR OR 1.003–1.004; Hemade 2025 NHANES CRP-supresyonu ACME −0.044/ADE 0.216/ferritin-aracılığı <%2; Yanoff-içi CRP-paralelliği). Bağımsız-ileri-pozitif-tekrar bu-turun taramasında Fig-düzeyinde YOK.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine satır yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı-hüküm; ancak V1 8/8-ileri-null + V3 %100-sönüm + V4 YOK-bandı "ferritin/demir obezite-sürücüsüdür" formunu bu-örneklemde tutmaz + V2 ters-yönü tutar — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bekri 2006 Gastroenterology (adipoz-hepsidin — V2-mekanizması Fig-borcu) · Stoffel 2020 Int J Obes (santral-obezite→hepsidin/demir-emilimi — Fig-borcu) · Zimmermann 2008 Int J Obes (adiposite→emilim/ID öngörüsü — Fig-borcu) · Hemade 2025 Endocrinol Diabetes Metab (NHANES 2015–23 CRP-supresyon Fig/Tab — Fig-borcu, bu-turda tam-metin-açılmadı)
- **Açtığı veri açığı:** CRP+sTfR+hepsidin ÜÇLÜSÜNÜ aynı-obezite-örnekleminde ölçen longitudinal-tasarım (BRINDA'da hepsidin yok; MR-özeti birey-düzeyi-değil) + kilo-birincil demir/donör-RKÇ (0/10) + H34-paketinden ayrıştırılmış eklemli-demir-trend (0/289)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9971727/fullTextXML
# Zhou tam-metin (bu turda okundu)
# §3.1 + Tablo 1 + Fig 2: ferritin→BMI 0.016 (-0.030-0.063) p=0.490; demir→BMI -0.055 p=0.190; TIBC→BMI -0.031 p=0.424; TSAT→BMI 0 p=0.993 (8/8 null; Egger/medyan/ML aynı; Q+Egger p>0.05; PRESSO/RadialMR-temizli; Steiger-doğru)
# §3.2 + Tablo 2 + Fig 3/4: BMI→ferritin 0.077 (0.038-0.116) p=1.18E-04; BMI→demir -0.066 p=0.001; BMI→TSAT -0.080 p=3.08E-04; BMI→TIBC 0.048 p=0.052 null; WHR→ferritin 0.082 p=0.006 AMA Egger/medyan-tutarsız→yetersiz

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC9718651/
# Davis tam-metin (T353 Fig-doğrulaması; bu turda yeniden-açılmadı, sayılar peer-kayıttan)
# Tablo 3 ABD-WRA n=3024: toplam +%1.3 (0.6-2.0) → doğrudan -%0.03 (-1.0-0.08) null → dolaylı +%1.3 (1.0-1.7); aracılık %100 (Fig 2)

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC2266872/
# Yanoff tam-metin (T353 Fig-doğrulaması)
# Fig 1c r²=0.002 p=0.11 ns + Fig 2c r²=0.001 p=0.59 ns (ferritin-BMI/yağ univariate-null); CRP r²=0.20/0.22; Tablo 2 grup-farkları + alım-null (gıda p=0.91)
```

(End of file — T438 VA-190 K5, 2026-11-06)
