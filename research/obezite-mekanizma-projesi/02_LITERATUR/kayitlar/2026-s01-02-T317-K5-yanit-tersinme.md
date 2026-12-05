# ÇALIŞMA KAYDI — S01.2 T317-K5 ADVERSARİAL KARŞI-KANIT AVI (yanıt-tersinmesi + 2021-23 dalgası)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "NHANES şiddetli-obezite trendi ağırlıklandırmaya duyarsızdır (ham≈ağırlıklı)". Bu kayıt SADECE hipotezi ÇÜRÜTEN kanıtı taşır: (a) yanıt-yanlılığının TRENDİ TERSİNE ÇEVİRDİĞİ en güçlü Fig-düzeyli kanıt, (b) 2021-23 düşük-yanıt dalgasının SONUCU DEĞİŞTİRDİĞİ en güçlü kanıt. **Her şeyle hemfikir dönen av yeniden-brifinglenir — bu kayıt lehte-bulguları destek olarak YAZMAZ.**
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsize Fig-borcu yazıldı, sayı UYDURULMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — A-kolu tam-metin Tablo-düzeyindedir (Ward-2016 Tablo 1/2 + metin); B-kolu resmî NCHS birincil-doküman düzeyindedir (OverviewBrief + Response-Rates tabülasyonu + DB508/DB-Stierman çekirdekleri); abstract-düzeyinde kalan her hücre Fig-borcu işaretlidir.

---

## ARAMA KÜNYESİ (S01.2 T317-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST + web (CDC/NCHS birincil dokümanları, PMC tam-metinleri), 2000–2026
- **S_A1 (yanıt-tersinmesi çekirdeği):** `TITLE_ABS:(NHANES) AND TITLE_ABS:(nonresponse OR "non-response" OR "response rate") AND TITLE_ABS:(bias OR trend)` → **hitCount 12** (2026-11-04, `resultType=core`, `pageSize=25`; bu turda çekildi)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(NHANES)%20AND%20TITLE_ABS:(nonresponse%20OR%20%22non-response%22%20OR%20%22response%20rate%22)%20AND%20TITLE_ABS:(bias%20OR%20trend)&format=json&pageSize=25&resultType=core`
  - İsabet-çekirdek: Fakhouri-2020 (PMID 33541513) + McQuillan-2021 (PMID 37201135/PMC10191170) + Ward-2016 (PMID 26954566/PMC4782996, S_C'den)
- **S_A2 (T317 tek-dize yeniden-doğrulama, L1'den devir):** `TITLE_ABS:(NHANES) AND TITLE_ABS:(nonresponse OR "non-response" OR weighting) AND TITLE_ABS:(trend OR bias) AND PUB_YEAR:[2000 TO 2026]` → **hitCount 45** (2026-11-04, `resultType=core`, `pageSize=100`; L1 V1 ile birebir aynı, bu turda yeniden çekilerek doğrulandı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(NHANES)%20AND%20TITLE_ABS:(nonresponse%20OR%20%22non-response%22%20OR%20weighting)%20AND%20TITLE_ABS:(trend%20OR%20bias)%20AND%20PUB_YEAR:%5B2000%20TO%202026%5D&format=json&pageSize=100&resultType=core`
- **S_B1 (şiddetli-obezite havuzu):** `TITLE_ABS:("severe obesity") AND TITLE_ABS:(NHANES) AND PUB_YEAR:[2000 TO 2026]` → **hitCount 46** (2026-11-04, `resultType=core`, `pageSize=100`; bu turda çekildi)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22severe%20obesity%22)%20AND%20TITLE_ABS:(NHANES)%20AND%20PUB_YEAR:%5B2000%20TO%202026%5D&format=json&pageSize=100&resultType=core`
  - İsabet-çekirdek: db508 (PMID 39808758, PMID yok-öncesi NCHS DB 508) + Stierman-2021 prepandemik (PMID 39380201) + Kranjac-2023 (PMID 37251838/PMC10213181, arka-plan)
- **S_C (bias-düzeltme Fig-çıpası):** `EXT_ID:26954566` → **hitCount 1** (2026-11-04, `resultType=core`); isabet: Ward vd. 2016, PLoS One, DOI 10.1371/journal.pone.0150735, PMCID PMC4782996, `inPMC=Y/inEPMC=Y`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26954566&format=json&resultType=core`
- **S_D (hedef-trend + dalga-köprüsü EXT_ID'leri, hepsi hitCount 1, 2026-11-04):** `EXT_ID:39808758` (db508, Emmerich vd. 2024) · `EXT_ID:33541513` (Fakhouri-2020) · `EXT_ID:37201135` (McQuillan-2021) · `EXT_ID:41055541` (Salerno-2025/PMC12636266) · `EXT_ID:41164738` (Antoun-2025/PMC12560259) · `EXT_ID:41513267` (Zivich-2026/PMC7618619) · `EXT_ID:39380201` (Stierman-2021 prepandemik) · `EXT_ID:42214109` (Stierman-2026 DB561, aynı-dalga trend-metodu)
  - Örnek tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39808758&format=json&resultType=core`
- **Tam-metin erişimi:** Ward-2016 `PMC4782996/fullTextXML` okundu (Tablo 1/2 + metin → hüküm üretir); OverviewBrief 2021–2023 web-birincil markdown okundu (tasarım + yanıt-oranı + ağırlık + analitik-kılavuz → hüküm üretir); db508/Fakhouri/McQuillan/Salerno/Antoun/Zivich/Stierman çekirdekleri Europe PMC-core düzeyinde okundu (db508 + OverviewBrief-dışı tüm adaylar abstract-düzeyi → o kollar **taslak-hüküm**, Fig-borcu); Fakhouri tam-raporu (`inPMC=N/inEPMC=N`) + McQuillan tam-metin (`PMC10191170/fullTextXML` bu turda 500 verdi) çekilemedi → Fig-borcu.
- **Supplement okundu mu:** hayır (Ward S1 File Tablo A/B/C/D/E/F + db508 ek-tablosu + OverviewBrief ek-ağırlık dört-alternatif detayları çekilmedi → borç)
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** S01.2 turu T317-K5 adversarial avı: A (yanıt-yanlılığının trendi TERSİNE ÇEVİRDİĞİ en güçlü Fig-kanıtı) + B (2021-23 düşük-yanıt dalgasının SONUCU DEĞİŞTİRDİĞİ en güçlü kanıt)
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial kayıt (birincil çalışma değil); tur S01.2, T317-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Ward-2016 DOI 10.1371/journal.pone.0150735 / PMID 26954566 / PMCID PMC4782996 · Fakhouri-2020 PMID 33541513 · McQuillan-2021 PMID 37201135 / PMCID PMC10191170 · db508 PMID 39808758 / DOI 10.15620/cdc/159281 · Stierman-2021 PMID 39380201 / DOI 10.15620/cdc:106273 · Salerno-2025 PMID 41055541 / PMCID PMC12636266 · Antoun-2025 PMID 41164738 / PMCID PMC12560259 · Zivich-2026 PMID 41513267 / PMCID PMC7618619 · Stierman-2026 DB561 PMID 42214109)
- **Tam metne erişildi mi:** kısmen (Ward tam-metin XML okundu → hüküm üretir; OverviewBrief web-birincil okundu → hüküm üretir; diğerleri core/abstract-düzeyi → o kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T317-K5

## SINIFLANDIRMA
- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; A-kolu D9-gözetim/bias-düzeltme, B-kolu D9-gözetim/metot)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim-derlemesi) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + ağırlık-duyarlılık/muhakeme-yanlılığı)
- **İlgili hipotez kartı/kartları:** S01.2 NHANES şiddetli-obezite trend-muhakeme hattı; T317 ağırlık-duyarsızlık falsifikatör-kolu (ham≈ağırlıklı iddiasına karşı; L1-taraması `2026-s01-2-T317-L1-agirlik-duyarlilik.md` ile eşleşir)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST + CDC/NCHS birincil web-dokümanları + PMC tam-metin taraması; insan/hayvan/hücre yok (literatür + resmî-istatistik taraması)
- **n:** A: BRFSS-2013 n=386.795 + NHANES 2007–12 n=16.924 (Ward, havuz-ağırlıklı karşılaştırma) ; B: NCHS yanıt-oranı serisi 1999→Ağu2021–Ağu2023 (8+ dalga) + McQuillan 2011–18 alt-örneklemi + OverviewBrief 30-PSU tasarımı + db508 4-dalga trend-çerçevesi (2013–14/2015–16/2017–Mar2020/Ağu2021–Ağu2023) ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler A: 2007→2013 (Ward eşleştirmesi), B: 1999→2023 + 1.5-yıllık gözlenmeyen boşluk (Nis2020–Tem2021)
- **Maruziyet / müdahale:** iki adversarial kol (S_A1+S_A2+S_B1+S_C+S_D dizeleri aynen yukarıda) + hedefli web-birincil çekiş (PMC-fullTextXML + OverviewBrief + Response-Rates tabülasyonu + NCHS DB çekirdekleri)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) yanıt-yanlılığının ham-trendi TERSİNE ÇEVİRDİĞİNİ Fig/Tab-düzeyinde gösteren en güçlü sayıyı kilitle (ağırlıksız-vs-ölçülmüş fark + düzeltme-başarısızlığı); (2) Ağu2021–Ağu2023 dalgasının tasarımı/yanıtı/ağırlığı SONUCU DEĞİŞTİRDİĞİNİ resmî-birincil düzeyde kilitle (yanıt-oranı + örneklem-kırılması + birleştirme-uyarısı + alternatif-ağırlık varyansı); (3) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize` yukarıda; PMC `fullTextXML` etiket-sıyırma + anahtar-kelime penceresi; CDC OverviewBrief/Response-Rates web-birincil metin/tabülasyon alıntısı
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (tarama + insan gözetimi derlemesi)

Hücre çalışması ise (§3.4):
- uygulanamaz (tarama + insan gözetimi derlemesi)

_(Bu kayıt adversarial tarama-derlemesidir; yukarıdaki iki blok uygulanmaz — boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| S_A1 | `TITLE_ABS:(NHANES) AND TITLE_ABS:(nonresponse OR "non-response" OR "response rate") AND TITLE_ABS:(bias OR trend)` | 2026-11-04 | yok (tüm yıllar; 2000–2026 pencere-dışı elendi) | **12** |
| S_A2 (L1-tekrar) | `TITLE_ABS:(NHANES) AND TITLE_ABS:(nonresponse OR "non-response" OR weighting) AND TITLE_ABS:(trend OR bias) AND PUB_YEAR:[2000 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **45** (L1 V1 ile birebir) |
| S_B1 | `TITLE_ABS:("severe obesity") AND TITLE_ABS:(NHANES) AND PUB_YEAR:[2000 TO 2026]` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **46** |
| S_C | `EXT_ID:26954566` (Ward-2016) | 2026-11-04 | yok | **1** (`inPMC=Y/inEPMC=Y`) |
| S_D | `EXT_ID:39808758` / `33541513` / `37201135` / `41055541` / `41164738` / `41513267` / `39380201` / `42214109` | 2026-11-04 | yok | her biri **1** |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — alt-tablolarda)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Ward Fig 1/Fig 2 eyalet-harita piksel-değerleri okunmadı (Tablo 1/2 + metin sayıları alındı); OverviewBrief Fig/ek-ağırlık dört-alternatif Tablo-detayı + Response-Rates yaş-cinsiyet satırları bu kayda çekilmedi (toplam-satırlar alındı; alt-grup borcu); Fakhouri/McQuillan/Salerno/Antoun/Zivich Fig/Tab detayları borç (V5).

### V2. A — yanıt-yanlılığının TRENDİ TERSİNE ÇEVİRDİĞİ en güçlü kanıt (Fig/Tab-düzeyi)

**A1. Ward vd. 2016, PLoS One 11(3):e0150735 (PMID 26954566, PMC4782996 — tam-metin XML okundu, bu turda `fullTextXML` ile doğrulandı):**

| Sonlanım (yetişkin 18+, BRFSS-2013 öz-bildirim vs NHANES 2007–12 ölçülmüş; havuz-ağırlıklı) | Sayı (Tablo 1/2 + metin aynen) | Kaynak |
|---|---|---|
| Ortalama BKİ (ulusal) | NHANES **28.50 (%95 CI 28.30–28.69)** vs BRFSS-düzeltilmemiş **27.77 (27.73–27.81)** vs bireysel-regresyon **28.40 (28.36–28.45)** vs toplu-regresyon **28.53 (28.49–28.57)** vs istatistiksel-eşleştirme **28.49 (28.45–28.54)** | Results metni |
| Obezite BKİ≥30, toplam | NHANES **%34.01 (32.71–35.31)** vs düzeltilmemiş **%28.67 *** (28.38–28.96)** [χ² 225.0, p<.001] vs bireysel-reg **%32.47 *** (32.16–32.77)** [17.5, p<.001] vs toplu-reg **%33.02 ** (32.72–33.33)** [7.2, p=.007] vs eşleştirme **%33.79 (33.48–34.10)** [0.4, p=.55] | Tablo 1 |
| Obezite erkek / kadın | Erkek NHANES **%33.03 (31.33–34.73)** vs **%28.43 *** (28.00–28.85)** [83.5, p<.001]; kadın NHANES **%34.96 (33.48–36.45)** vs **%28.92 *** (28.52–29.32)** [143.8, p<.001] (reg-düzeltmeler bile erkek p=.005/.052, kadın p=.003/.087 — tam Tablo 1) | Tablo 1 |
| Şiddetli-obezite BKİ≥35, toplam | NHANES **%14.26 (13.45–15.07)** vs düzeltilmemiş **%11.03 *** (10.83–11.23)** [χ² 170.6, p<.001] vs bireysel-reg **%13.29 *** (13.07–13.50)** [13.2, p<.001] vs toplu-reg **%13.27 *** (13.05–13.49)** [13.8, p<.001] vs eşleştirme **%13.84 (13.62–14.06)** [2.4, p=.12] | Tablo 2 |
| Şiddetli erkek / kadın | Erkek NHANES **%11.48 (10.48–12.49)** vs **%9.49 *** (9.21–9.77)** [36.9, p<.001]; kadın NHANES **%16.95 (15.91–17.99)** vs **%12.62 *** (12.33–12.92)** [136.9, p<.001] (eşleştirme erkek %10.79 * [4.0, p=.046], kadın %16.99 [0.009, p=.92]) | Tablo 2 |
| Yanlış-sınıflandırma yükü (nüfus-sayımı) | Düzeltilmemiş CDC-haritasi obeziteyi **12 milyon** (şiddetli **6.7 milyon** dahil) eksik-sayar; regresyon-düzeltmeler bile obeziteyi **1.8–3.2 milyon**, şiddetliyi **1.3–1.4 milyon** eksik-sayar; düzeltilmiş ulusal yük ≈**81 milyon** obez (şiddetli **33 milyon**, BKİ≥35) | Results metni |
| Eyalet-harita tersinmesi | Eşleştirme-sonrası **yalnızca 4 eyalet <%30** (CA/CO/HI/MA), **4 eyalet >%40** (AR/MS/TN/WV — CDC-haritasında bu kategori YOK); çoğunluk <%30 CDC-görünümü TERSİNE döner | Results metni + Fig 1/2 atfı |
| n + tasarım | BRFSS-2013 **n=386.795** (491.773 yanıttan eksiksiz + gebe-dışı), NHANES 2007–12 **n=16.924** (18.619 yetişkinden gebe/eksik-dışı); havuz-ağırlıklar NHANES-analitik-kılavuzuna göre; BRFSS+NHANES karmaşık-tasarım hesaba katıldı | Methods |

**A2. Fakhouri vd. 2020, Vital Health Stat 2(185):1–36 (PMID 33541513 — core/abstract-düzeyi; tam-rapor `inPMC=N/inEPMC=N` → Fig-borcu, sayı YAZILMADI):**

| Sonlanım (abstract aynen) | Yön (sayı YOK — Fig-borcu) | Kaynak |
|---|---|---|
| 2017–18 örneklemi önceki-cycle'lara göre college-mezunu ve yüksek-gelirli ORANI DÜŞÜK; 2017–18 county'leri önceki-cycle + seçilmeyen-county'lere göre college/income DÜŞÜK (NRB + konum-etkileşimi) | yön: nonresponse-aşağı-yanlı (eğitim/gelir) + örneklem-varyasyonu NRB'yi BÜYÜTTÜ | Abstract (Background/Results) |
| Prior-cycle weighting YETERSİZ; enhanced education+income-ağırlığı bias'ı AZALTTI | yön: ham≈ağırlıklı (prior) REDDİ; ağırlık-değişimi sonucu DEĞİŞTİRDİ (büyüklük abstract'ta YOK) | Abstract (Results/Conclusions) |
| Üç-yaklaşım: (a) respondent-içi varyasyon + (b) benchmark/eksternal + (c) alternatif-ağırlık; 30-county konum + 5000-örneklem simülasyonu | yöntem-çerçeve (hangi Fig/Tab, hangi tahmin ne kadar oynadı YOK) | Abstract (Methods) |

- **Dağılım ölçüsü:** A1 % + %95 CI + χ²/p (Taylor + karmaşık-tasarım; Tablo 1/2 aynen); A2 Fig/Tab-dağılım YOK (abstract-düzeyi)
- **Baz değer ve mutlak ölçek (K8):** A1 baz: NHANES-obezite %34.01 / şiddetli-%35 %14.26 (düzeltilmemiş -%5.34 puan / -%3.23 puan, göreli -%16 / -%23); eyalet-harita eşiği %30/%40 (A1-metni)
- **Doz–yanıt (K4):** yok (yanıt-yanlılığı kesiti; eşleştirme-iterasyonu 100-tekrar ortalaması — doz değil yakınsama)
- **Zaman seyri:** A1 tek-kesit (BRFSS-2013 vs NHANES 2007–12 havuzu); A2 2017–18 vs önceki-cycle'lar
- **Etki büyüklüğü (standardize):** hesaplanmadı (mutlak puan + χ² yukarıda; 12M/6.7M nüfus-yükü metinden aynen)
- **Dropout / kayıp veri:** A1 BRFSS-eksik 102.339 + gebe 2.639 elendi (n=386.795 kaldı); NHANES gebe 182 + eksik 1.513 elendi (n=16.924 kaldı); A2 item-nonresponse Fig-borcu
- **Raporlanan ama tabloda olmayanlar:** Ward Fig 1/Fig 2 eyalet-harita hücre-değerleri + S1-File Tablo A.1/A.2 (boy/kilo öz-bildirim sapması: kadın ~-1 kg, genel ~+1 cm) + Tablo B/C/D/E/F (ırk/gelir-harmonizasyonu + eşik-grid-search + KS-testleri) — borç; A2'nin tüm Fig/Tab'ları (respondent-içi eğriler; ACS/NHIS-benchmark Tabloları; prior-vs-enhanced alternatif-ağırlık karşılaştırma-Tablosu; 30-county vs önceki-cycle + stratum-içi-PSU + 5000-simülasyon Fig'leri) — borç (V5).

### V3. B — 2021-23 düşük-yanıt dalgasının SONUCU DEĞİŞTİRDİĞİ en güçlü kanıt (resmî-birincil + çekirdek)

**B1. NCHS OverviewBrief 2021–2023 + Response-Rates tabülasyonu (web-birincil, bu turda markdown ile doğrulandı — hüküm üretir):**

| Girdi | Sayı / aynen-metin | Kaynak |
|---|---|---|
| Yanıtsız-mülakat / muayene (ağırlıksız, unconditional) | Ağu2021–Ağu2023 **mülakat %34.6 / muayene %25.7** (PDF-tablo toplamı %34.5/%25.6) vs 2017–Mar2020 **%51.0 / %46.9**; tarama **%65.6** vs **%88.7** | OverviewBrief (Response Rates bölümü + dipnot i) |
| Tarih-bazı (uzun-seri) | 1999–2000 muayene ~%76 → 2017–18 ~%48.8 → Ağu2021–23 **%25.6** (üçte-bire çöküş; tarama %~98–100 → **%65.6**) | Response-Rates PDF serisi (T305-K5 B1'den devralınan resmî-seri) |
| Örneklem-kırılması (seçim) | **Irk/Hispanik-köken + gelire göre aşırı-örnekleme YOK** (temas-azaltma); hane-içi kişi-düzeyi aşırı-örnekleme DEĞİŞTİ (0–19 + 60+ hepsi seçildi; 20–59 evde 1–3 ise 1, 4+ ise 2 rastgele); **çok-modlu tarama İLK-KEZ** (web + kağıt + telefon, sonra yüz-yüze); ilk-diyet-görüşmesi MEC-yüz-yüze → muayene-sonrası-telefon | OverviewBrief (Sample Design bölümü, aynen) |
| Alt-grup-n kayması | Beyaz **YÜKSEK**, siyah **DÜŞÜK**, 60+ **YÜKSEK**, genç **DÜŞÜK** (toplam-n benzer); düşük-n gruplarda **SE-büyük/CI-geniş**, nokta-tahmin ETKİLENEBİLİR | OverviewBrief (Analytic Guidelines, aynen-özet) |
| Birleştirme-uyarısı | "Analysts should **use caution when combining** August 2021–August 2023 with earlier cycles" + yaş/ırk-Hispanik alt-grup tahminleri "**unexpected patterns**" gösterebilir + gözlenmeyen 1.5-yıl (Nis2020–Tem2021) varsayımı "**may not be reasonable** for some outcomes" | OverviewBrief (Analytic Guidelines, aynen) |
| Trend-çerçeve | Ağu2021–Ağu2023 **2-yıllık dönem**, orta-nokta **Ağu2022 (2022.7)**; örnek 2013–14/2015–16/2017–Mar2020/Ağu2021–Ağu2023 orta-noktaları **2014 / 2016 / 2018.6 / 2022.7** (eşitsiz-aralık) | OverviewBrief (Trend analyses, aynen) |
| Ağırlık-mekaniği | Tarama-düzeltmesi: gözlemci-gözlemi (bina-tipi) + alan-demografisi (tract-medyan-yaş); mülakat: +tarama-yaşı; muayene: +mülakat-reçete-ilaç; son-rake: **ırk/etnisite + cinsiyet + yaş + eğitim + tract-gelir + kentillik** | OverviewBrief (Weighting Methods, aynen-özet) |
| Alternatif-ağırlık deneyi (SONUÇ-DEĞİŞİMİ) | **Dört alternatif-ağırlık-seti** (gözlemci-gözlemi + tarama-sağlık-durumu eklenerek) **temsiliyeti İYİLEŞTİRMEDİ** (ACS-demografi/sigorta karşılaştırması); bazıları **varyansı artırdı, etkin-örneklemi düşürdü** → **initial-set ile yayınlandı** (en-düşük-varyans/dar-CI) | OverviewBrief (Weight evaluations, aynen-özet) |
| 2017–18 köprüsü | 2017–18 soruşturması **nonresponse bias + sampling variation** buldu → **enhanced weighting** benimsendi, sonraki-dalgalarda kullanıldı | OverviewBrief (aynen-özet; Fakhouri-raporuna atıf) |

**B2. Dalga-köprüsü çekirdekleri (core/abstract-düzeyi — Fig-borcu, yön-kanıtı):**

| Aday | Sonlanım (abstract aynen) | Yön | Kaynak |
|---|---|---|---|
| db508 Emmerich-2024 (PMID 39808758) | Ağu2021–Ağu2023 obezite **%40.3** (K/E farksız; 40–59 yüksek; lisans+ düşük); şiddetli **%9.4** (her-yaşta K>E); 2013–14→Ağu2021–Ağu2023 yaş-düzeltmeli obezite **DEĞİŞMEDİ (NS)**, şiddetli **%7.7→%9.7 ARTTI**; metot: muayene-ağırlığı + karmaşık-tasarım + ölçülmüş-boy/kilo + t-test 0.05 + **eşitsiz-aralık/uzunluk-düzeltmeli polinom-regresyon (4-cycle)** | hedef-trend (saldırı-altındaki sayı; dalga-son-nokta bağımlı) | Core (Introduction/Methods/Key findings) |
| Stierman-2021 prepandemik (PMID 39380201) | 2017–Mar2020 yaş-düzeltmeli obezite **%41.9**, şiddetli **%9.2**, diyabet %14.8, hipertansiyon %45.1; metot: 2019–20 PSU'ları 2015–18 stratumuna **yeniden-atama + PSU-düzeyi düzeltme-faktörü + baz-ağırlık + ACS-2018-5yıl benchmark** | seri-kırılması AĞIRLIKLA İNŞA-EDİLDİ (ham-süreklilik yok) | Core (Methods/Results/Conclusion) |
| McQuillan-2021 (PMID 37201135) | Yetişkin-mülakat **%68 (2011–12) → %53 (2017–18)**, çocuk **%81 → %65**; mülakat-yapılanlarda muayene **>%93**, kayıt-bağlantı >%90, örnek-depolama >%99; kan-örneği çocuk %60–65 / yetişkin %78–85 | seçilim TARAMA+MÜLAKAT basamağında (ağırlığın en-zayıf-düzeltme-katmanı) | Core (Abstract) |
| Stierman-2026 DB561 (PMID 42214109) | Aynı-dalga trend-metodu: **ortogonal-polinom (lineer+kuadratik) + eşitsiz-süre/aralık-düzeltmesi**; Ağu2021–Ağu2023 genç %35.7/erişkin %60.2 supplement, ≥2-supplement genç %11.3/erişkin %38.7 | trend-anlamlılığı MODEL-şartlı (aralık-varsayımı) | Core (Methods/Key findings) |
| Antoun-2025 (PMID 41164738) | Yüksek öz-bildirim-fiziksel-aktiviteliler katılımcıda OVERREPRESENTED (fark modest); LISS'te bu fark aktiviteyi YUKARI-yanlı tahminletti, **propensity-weight ile TAM DÜZELMEDİ (non-ignorable)** | ağırlık ≠ düzeltme (ham≈ağırlıklı REDDİ) | Core (Abstract) |
| Salerno-2025 (PMID 41055541) | Telomer ırk-farkı (ACD) SES-karıştırması + **uygun propensity+survey-weight ile ATTENÜE** (formüller Denklem 1-4/8; NHANES'te selection ırka-bağımlı) | ağırlık SONUCU DEĞİŞTİRİR (yön-kanıtı; RHR-sayısı bu dosyaya YAZILMADI — borç) | Core (Abstract) |
| Zivich-2026 (PMID 41513267) | Sentez-model ortalama-SBP **100.5 [%99.9–101.0]**, complete-case/ekstrapolasyondan **NOTABLY DÜŞÜK** | complete-case YUKARI-yanlı (ağırlıksız ≈ yanlı) | Core (Abstract) |

- **Dağılım ölçüsü:** B1 ağırlıksız-yanıt-% (tarama-kayıp-düzeltmeli) + tasarım-metin (dağılım YOK — resmî-tabülasyon); B2 abstract-%/CI (db508-t/Zivich-CI abstract'tan aynen, SE'ye çevrilmedi)
- **Baz değer ve mutlak ölçek (K8):** B1 baz 1999–2000 muayene ~%76 → son-dalga %25.7 (−50 puan); tarama %~98–100 → %65.6; db508 şiddetli-baz %7.7 → %9.7 (+2.0 puan); prepandemik şiddetli %9.2 (dalga-köprüsü)
- **Doz–yanıt (K4):** yok (dönem/tasarım serileri; 4-dalga trend-çerçevesi)
- **Zaman seyri:** monoton yanıt-düşüşü (en-dik basamak 2015–16 → 2017–18 → 2021–23) + tasarım-kırılmaları (2019–20 duruşu → 2017–Mar2020 birleşimi → 16-ay boşluk → 2021–23 yeni-örneklem)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yanlılık-miktarı bu kayda HESAPLANMADI — sayı-uydurma yasağı)
- **Dropout / kayıp veri:** bu kolun KONUSU kayıp-verinin kendisidir (tarama+mülakat+muayene yanıtsızlığı; db508-son-dalga n-yöntem-notu hedef-kayıttadır)
- **Raporlanan ama tabloda olmayanlar:** Response-Rates yaş-cinsiyet satırları (toplam-satırlar alındı); OverviewBrief dört-alternatif-ağırlık varyans/etkin-n Tablosu + ACS/NHIS-benchmark karşılaştırma-Tablosu + flebotomi-ağırlık Fig'i — borç; B2 tüm Fig/Tab detayları — borç (V5).

### V4. KARŞILAŞTIRMA işareti (ham≈ağırlıklı hipotezine karşı) ★

- ★ **A1 (Fig-düzeyi, Ward Tablo 1/2):** düzeltilmemiş-vs-ölçülmüş obezite **-%5.34 puan (-%16)**, şiddetli-%35 **-%3.23 puan (-%23)**, χ² 225.0/170.6 p<.001; regresyon-düzeltmeler bile ANLAMLI-düşük kalır (obezite 32.47***/33.02**, şiddetli 13.29***/13.27***) → **ham-trend YANLIŞ-SEVİYEDİR; ağırlık/eşleştirme SONUCU DEĞİŞTİRİR** (yalnızca eşleştirme NHANES'ten farksız: obezite p=.55, şiddetli p=.12).
- ★ **A2 (metin-düzeyi, Fakhouri):** prior-cycle ağırlığı 2017–18'de YETERSİZ; enhanced-eğitim+gelir AZALTTI + konum-değişkenliği (30-county outlier + 5000-simülasyon) NRB'yi BÜYÜTTÜ → **ham≈ağırlıklı (prior) DOĞRUDAN REDDİ; hangi-Fig ne-kadar-oynattı BORÇ.**
- ★ **B1 (resmî-birincil, OverviewBrief):** son-dalga **en-düşük-yanıtlı + ırk/gelir-örneklemesiz + çok-modlu-taramalı + 1.5-yıl-boşluklu** dalgadır; NCHS'in kendisi **birleştirme-uyarısı + unexpected-patterns + nokta-tahmin-etkilenebilir** yazar; **dört-alternatif-ağırlık İYİLEŞTİRMEDİ + varyansı-artırdı** → **ağırlık SONUCU KURTARMAZ-VARYANSI OYNATIR; 2021–23 noktası trend-anlamlılığını MODEL-şartlı kılar** (db508 polinom-eşitsiz-aralık + DB561 ortogonal-polinom aynı-aile).
- ★ **B2-mekanizma (çekirdek-zincir):** seçilim **tarama+mülakat** basamağında (McQuillan %68→%53 / %81→%65, muayene|mülakat >%93 korunmuş) → tarama-düzeltmesi yalnızca **gözlemci-gözlemi + alan-demografisi** kullanır (BMI-görünmezi YOK); propensity **TAM-DÜZELTMEDİ** (Antoun non-ignorable) + uygun-weight **ATTENÜE-eder** (Salerno) + complete-case **NOTABLY-YÜKSEK** (Zivich 100.5) → **ham≈ağırlıklı GENEL-GEÇER DEĞİLDİR; outcome-bağımlı heterojenite.**
- ★ **Falsifikatör-kolu (ham≈ağırlıklı mı):** A1'de HAYIR (düzeltilmemiş ANLAMLI-düşük); A2'de HAYIR (prior-yetersiz); B1'de KISMEN/HAYIR (initial-weight en-düşük-varyans diye seçildi, temsiliyet-iyileşmedi); B2'de HAYIR/kısmi (non-ignorable + attenüasyon + complete-case-sapması) → **şiddetli-obezite trendi için tek-hüküm ham≈ağırlıklı VERİLEMEZ (ağırlık-duyarsızlık hipotezi Fig-düzeyinde SARSILDI).**

### V5. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- Fakhouri-2020 (PMID 33541513): NCHS Ser-2 No.185 Fig/Tab'ları (respondent-içi varyasyon eğrileri; ACS/NHIS-benchmark Tabloları; prior-vs-enhanced alternatif-ağırlık karşılaştırma-Tablosu; 30-county vs önceki-cycle + stratum-içi-PSU + 5000-simülasyon Fig'leri) — HANGİ Fig no, ham/ağırlıklı tahminler, CI/p → Stage-3'e borç (bu dosyaya sayı YAZILMADI; CDC-403 kapalı).
- McQuillan-2021 (PMID 37201135): mülakat-%68→%53 / çocuk-%81→%65 / muayene|mülakat->%93 sayıları abstract-düzeyidir; yanıt-Fig/Tab'ı Stage-3'e borç (`PMC10191170/fullTextXML` bu turda 500 → çekilemedi).
- Salerno-2025 (PMID 41055541): simülasyon bias/MSE/coverage Fig'leri + telomer ACD Forest/Tablo'ları + Appendix-A proof → borç (RHR-örnek-sayısı bu dosyaya YAZILMADI).
- Antoun-2025 (PMID 41164738): LISS + NHANES-2013-14 katılımcı/nonkatılımcı aktivite-dağılım Fig'i + propensity-öncesi/sonrası Tablo'su → borç (`PMC12560259/fullTextXML` bu turda 500 → çekilemedi).
- Zivich-2026 (PMID 41513267): sentez-model Fig'i + complete-case/ekstrapolasyon karşılaştırma-Tablosu + diagnostik → borç (abstract 100.5 [99.9–101.0] dışında sayı YAZILMADI).
- db508 (PMID 39808758): Fig 2/Fig 4 trend-eğrileri + Tablo-satırları (yaş-düzeltmeli %7.7→%9.7 CI/p + 2017–Mar2020-vs-Ağu2021–23 t-testleri) → borç (core-Key-findings dışında sayı YAZILMADI).
- Stierman-2021 prepandemik (PMID 39380201) + Stierman-2026 DB561 (PMID 42214109): PSU-düzeltme + ACS-benchmark Tablosu + ortogonal-polinom trend-Tablosu → borç.
- Ward-supplement (S1 File Tablo A/B/C/D/E/F + Fig 1/Fig 2 eyalet-hücreleri) + OverviewBrief dört-alternatif-ağırlık varyans/etkin-n Tablosu + Response-Rates yaş-cinsiyet satırları → borç.
- Tohum-üstü not: NHANES şiddetli-obezite trendinin ham-vs-ağırlıklı eğim-farkını DOĞRUDAN test eden bir kayıt bu havuzda başlık/özet-düzeyinde BULUNAMADI (dilim-kısıtı, yokluk kanıtı değil).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V2-A1) Fig-düzeyinde tersinme: öz-bildirim/telefon-kapsama yanlılığı obeziteyi -%5.34 puan (-%16), şiddetliyi (BKİ≥35) -%3.23 puan (-%23) EKSİK-ölçer (χ² 225.0/170.6, p<.001); regresyon-düzeltmeler bile ANLAMLI-düşük kalır; yalnızca non-parametrik-eşleştirme NHANES'ten farksızlaşır. Eyalet-haritasi çoğunluk-<%30 görünümü TERSİNE döner (yalnızca-4-<%30, 4-eyalet->%40, 12M/6.7M yanlış-sınıf). Yanıt-yanlılığı DÜZEYİ ve SIRALAMAYI değiştirir → ham-trend hükmü ağırlıksız VERİLEMEZ.
  - (V2-A2) NHANES-spesifik doğrudan malzeme: 2017–18'de prior-ağırlık YETERSİZ, enhanced-eğitim+gelir AZALTTI, konum-değişkenliği BÜYÜTTÜ → ham≈ağırlıklı (prior) reddi; ağırlık-SEÇİMİ sonucu değiştirir (büyüklük Fig-borcu).
  - (V3-B1) 2021–23 dalgası sonucu değiştirir: en-düşük-yanıt (%25.7 muayene / %34.6 mülakat / %65.6 tarama) + ırk/gelir-örneklemesizliği (beyaz↑/siyah↓, 60+↑/genç↓, SE↑/CI-geniş) + ilk-çok-modlu-tarama + 1.5-yıl-gözlenmeyen-boşluk varsayımı + birleştirme-uyarısı/unexpected-patterns; dört-alternatif-ağırlık temsiliyeti İYİLEŞTİRMEDİ, varyansı artırdı → yayınlanan initial-weight EN-DÜŞÜK-VARYANS seçimidir, temsiliyet-garantisi DEĞİL. db508'in %7.7→%9.7 anlamlılığı eşitsiz-aralık-polinom MODELİNE şartlıdır (orta-noktalar 2014/2016/2018.6/2022.7).
  - (V3-B2) Mekanizma-zinciri: seçilim tarama+mülakat basamağında yoğunlaşır (muayene|mülakat >%93 korunmuş) ve tarama-düzeltmesi BMI-görünmezini İÇERMEZ → propensity TAM-DÜZELTMEDİ (non-ignorable), uygun-weight ATTENÜE-eder, complete-case NOTABLY-YÜKSEK → ham≈ağırlıklı outcome-bağımlıdır, genel-geçer DEĞİLDİR.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Ward-sapması "NHANES-ölçülmüş şiddetli-obezite trendi YANLIŞTIR" DEMEK DEĞİLDİR (Ward BRFSS-öz-bildirimi düzeltir; NHANES-ölçülmüş altın-standarttır; NHANES-nonresponse-bias'ı DEĞİL telefon/öz-bildirim-bias'ıdır — şiddet-ölçeği kanıtıdır, birebir-falsifikasyon DEĞİL).
  - Yanıt-oranı-düşüşü **yanlılık-kanıtı DEĞİLDİR** (katılım-düşüşü ≠ seçilim-yanlılığı): tarama-düzeltmesi + rake (eğitim/tract-gelir/kentillik) kısmi-telafi eder; 2017–18-soruşturması bias+varyasyon bulup ek-ağırlık getirdi (ağırlık-öncesi ham-karşılaştırma GEÇERSİZ, ağırlık-sonrası NCHS-hükmü ayrı).
  - Fakhouri-"enhanced-azalttı" cümlesi "obezite-trendi bias'lıdır" DEMEK DEĞİLDİR (Fig-borcu; hangi tahmin ne kadar oynadı YOK).
  - S-dizeleri-hitCount'ları (12/45/46/1) "literatürde bu-kadar-kanıt-var" DEMEK DEĞİLDİR (çoğu MR/antropometri/konu-dışı jeton-gürültüsü; V1-dürüstlük-notu L1'den devralınır).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama-derlemesidir; A1 gözlemseldir (eşleştirme-nedensel DEĞİL), A2/B gözetim/tasarım-ekolojisidir (müdahale yok); hiçbiri şiddetli-trendi nedensel-ayrıştırmaz, yalnızca "temiz-ağırlıksız-artış" okumasına artefakt-şüphesi düşürür
- **Ters nedensellik (K7):** uygulanabilir değil (trend-artefaktı taraması) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** A1/B doğrudan-ABD (ölçülmüş/öz-bildirim ABD-sivil-kurumsal-olmayan; dış-geçerlik ABD-içi güçlü); şiddetli-tanım-farkı (Ward BKİ≥35 vs db508 BKİ≥40) + yaş/pencere-farkı nedeniyle bireysel-tahmin mesafesi BÜYÜK (ekolojik + ağırlık-modeli-bağımlı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - Ward-2016: "self-reported BRFSS underestimated obesity by 16% / severe by 23%; our method not significantly different from NHANES, previous methods underestimated both; 12M misclassified incl 6.7M severe" (tam-metin-hükmü; Tablo 1/2 ile uyumlu).
  - Fakhouri-2020: "Weighting adjustments used in prior cycles were not sufficient ... Instead, enhanced weighting adjustments for education and income reduced the bias" + konum-değişkenliği NRB'yi exacerbate-etti (abstract-hükmü; Fig-borcu).
  - McQuillan-2021: "interview response dropped (adult 68%→53%, child 81%→65%); downstream consent/participation mixed (exam >93%)" (abstract-hükmü; Fig-borcu).
  - OverviewBrief (NCHS-kurumsal): birleştirme-uyarısı + unexpected-patterns + tasarım-tarihçesi + 4-alternatif-ağırlık-değerlendirmesi + initial-weight-yayını (web-birincil-hüküm).
  - db508: "obesity did not change significantly, severe increased 7.7%→9.7%" + eşitsiz-aralık-polinom-metodu (core-hüküm; saldırı-altındaki trend).
  - Antoun-2025: overestimates "not fully corrected by propensity score weighting (i.e., non-ignorable selection bias)" (abstract-hükmü; Fig-borcu).
  - Salerno-2025: "evidence of racial differences in telomere ... attenuates after accounting for confounding ... and utilizing appropriate propensity score and survey weighting" (abstract-hükmü; Fig-borcu).
  - Zivich-2026: synthesis 100.5 "notably lower than either a complete-case analysis or extrapolation" (abstract-hükmü; Fig-borcu).
- **Veriyle uyumlu mu:** Ward-tam-metin evet (Tablo 1/2-sayıları iddia-yönüyle birebir; bağımsız doğrulama YOK); OverviewBrief evet (yanıt-% + tasarım-maddeleri + ağırlık-değerlendirmesi iç-tutarlı); Fakhouri/McQuillan/Salerno/Antoun/Zivich/db508-detayları için **uyum-hükmü VERİLEMEZ** (Fig-borcu) · **Fark nerede:** yazar-cümleleri mekanizma-iddiasına çevrilemez (gözetim/bias-analizleri maruziyet-mekanizma kurmaz).
- **Fark nerede:** hedef-hipotezin genelleştirilmiş hali ("ağırlıklandırma dönem-karşılaştırılabilirliği garantiler / ham≈ağırlıklı") Ward-Tablo 1/2 + Fakhouri-prior-yetersizliği + OverviewBrief-alternatif-ağırlık-varyansı + Antoun-non-ignorable-zinciri ile UYUMSUZDUR — yazar-metinler düzeltmeyi kısmi/koşullu verir, genel-garantiye genelletmez.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - (1) Üç-kanıt-seviyesi tek-kayıtta toplandı (A1-tam-metin + B1-web-birincil + B2-abstract) — sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR.
  - (2) Ward BKİ≥35-şiddetli-tanımı db508-BKİ≥40 ile BİREBİR-DEĞİL (şiddet-ölçeği kanıtıdır; eşik-farkı düzey-farkı yaratır; eğim-taşınamaz).
  - (3) Fakhouri NCHS-raporu akran-değerlendirmeli makale DEĞİL, teknik rapordur (yöntemleri SUDAAN/ağırlıklı, güçlü; ama iddia-defterine birincil-kanıt statüsünde girmez).
  - (4) Doğrudan-CDC çekişi bazı-PDF'lerde 403 verebilir → OverviewBrief-markdown + search-ayna-tutarlılığına dayanır (yanıt-% üç-ayna birebir-tutarlı).
  - (5) S-dizeleri geniş-jeton-OR gürültüsü taşır (S_A2'nin 45'inin ~30'u MR/antropometri; S_B1'in 46'sının çoğu pediatri/BMI-tanım-farklı; V1-elektronik-notu).
- **İstatistik sorunlar:** Ward χ²/K-S testleri çoklu-karşılaştırma düzeltmesiz (alt-grup × 2-sonlanım × 3-yöntem); eşleştirme 100-iterasyon ortalaması varyansı DARALTIR (tekrar-belirsizliği raporlanmadı); OverviewBrief-alternatif-ağırlık karşılaştırması ACS-demografi/sigorta-benchmarkla SINIRLI (BMI-gradyanlı-yanıtsızlık doğrudan-test edilmedi); db508-polimon-trend eşitsiz-aralık varsayımına + son-nokta-ağırlığına duyarlı (duyarlılık raporlanmadı — açık).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Ward: JPB-Vakfı + NCI R01CA172814; Fakhouri/McQuillan/NCHS-intramural (kamu); Salerno: NIH/Fred-Hutch; Antoun: NICHD P2C-HD041041; Zivich: NIAID/NIGMS — çıkarılmadı (Fig-borcu ile bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar KISMEN — Ward-eşleştirme NHANES-ulusal-dağılımı KORUR (iç-tekrar) ama dış-tekrar YOK; yanıt-oranı-serisi NCHS-PDF'lerinde iç-tutarlı + web-dış-tutarlı (güçlü-tekrar); ham-hücre yaş-standardize-tekrarı + 2017-18-modu-ağırlıklarla-yeniden-hesap + yanıtsızlık-BKİ-gradyanı YOK (açık-veri-açığı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "NHANES şiddetli-obezite trendi ağırlıklandırmaya duyarsızdır (ham≈ağırlıklı)" (A1: düzeltilmemiş ANLAMLI-düşük + regresyon-bile-eksik + harita-tersinmesi; A2: prior-ağırlık-yetersiz + enhanced-değişim; B1: son-dalga tasarım/yanıt-kırılması + birleştirme-uyarısı + alternatif-ağırlık-varyansı; B2: non-ignorable + attenüasyon + complete-case-sapması) ; "Ağu2021–Ağu2023 dalgası önceki-dalgalarla doğrudan-karşılaştırılabilir" (B1: örneklemesizlik + n-kayması + 1.5-yıl-boşluk + unexpected-patterns + initial-weight-varyans-seçimi) ; "ağırlıklandırma tüm-dönem-karşılaştırılabilirliği garantiler" (A2+B1: 2017–18-bias+varyasyon-bulgusu + 2021–23-temsiliyet-iyileşmemesi — garanti-değil, metot-güvencesi)
- **Bu çalışmanın zayıflatMAdığı (dürüstlük-sınırı):** "ABD-yetişkin-BKİ≥40-kuyruğu 2013–23'te %7.7→%9.7 arttı" (db508-Fig yön-hükmü bu üç-kolla çürütülmedi; Ward-tanım-farkı + Fakhouri-büyüklük-borcu + OverviewBrief-"ağırlıkla-giderilemeyen-major-bias-bulunamadı"-hükmü + B-parametre-farkı nedeniyle falsifikasyon TAMAMLANMADI — T317-falsifikatör hattı AÇIK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Fakhouri tam-rapor Fig/Tab'ları (prior-vs-enhanced tahmin-tablosu + county-simülasyon Fig'i; CDC-kütüphane borcu); McQuillan tam-metin (yanıt-Fig/Tab); Ward S1-File (Tablo A–F + Fig 1/2-hücreleri); db508 Fig 2/Fig 4 + Tablo-satırları (CI/p + t-testleri); OverviewBrief dört-alternatif-ağırlık Tablosu + Response-Rates yaş-cinsiyet satırları; Salerno simülasyon-Fig'leri + telomer-Forest; Antoun ham-vs-propensity Fig/Tab; Zivich sentez-Fig; Stierman-2021 PSU-düzeltme + ACS-benchmark Tablosu
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) B1-ağırlık-duyarlılığı (db508-kuyruğunun 2017-18-modu-ağırlıklarla yeniden-hesabı + yanıtsızlık-BKİ-gradyanı); B2-baskı-miktarı (dalga-dışı-benchmarkla trend-duyarlılığı: son-nokta-dahil/hariç polinom-eğim farkı); C-birebir-karşı-seri (BKİ≥40 ham-vs-ağırlıklı eğim-farkı; NHANES-mikroverisiyle hesaplanabilir)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(NHANES)%20AND%20TITLE_ABS:(nonresponse%20OR%20%22non-response%22%20OR%20%22response%20rate%22)%20AND%20TITLE_ABS:(bias%20OR%20trend)
  &format=json&pageSize=25&resultType=core
# hitCount=12 (2026-11-04) · isabet: Fakhouri PMID 33541513 + McQuillan PMID 37201135

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(NHANES)%20AND%20TITLE_ABS:(nonresponse%20OR%20%22non-response%22%20OR%20weighting)%20AND%20TITLE_ABS:(trend%20OR%20bias)%20AND%20PUB_YEAR:%5B2000%20TO%202026%5D
  &format=json&pageSize=100&resultType=core
# hitCount=45 (2026-11-04, T317-L1 ile birebir) · 45/45 tek dilim

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22severe%20obesity%22)%20AND%20TITLE_ABS:(NHANES)%20AND%20PUB_YEAR:%5B2000%20TO%202026%5D
  &format=json&pageSize=100&resultType=core
# hitCount=46 (2026-11-04) · isabet: db508 PMID 39808758 + Stierman-2021 PMID 39380201

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:26954566&format=json&resultType=core
# hitCount=1 (2026-11-04) · Ward vd. 2016, DOI 10.1371/journal.pone.0150735, PMC4782996, inPMC=Y/inEPMC=Y
# Tablo 1: %34.01(32.71-35.31) vs %28.67(28.38-28.96) [225.0 p<.001] — tam-metin hukmu
# Tablo 2: %14.26(13.45-15.07) vs %11.03(10.83-11.23) [170.6 p<.001] — tam-metin hukmu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4782996/fullTextXML
# Ward tam-metin: Methods (n=386795 + n=16924) + Results (ortalama-BKI + Tablo 1/2 + 12M/6.7M) bu kayda alindi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:39808758&format=json&resultType=core
# hitCount=1 (2026-11-04) · db508 Emmerich vd. 2024, DOI 10.15620/cdc/159281
# %40.3 obezite (NS) / %9.4 siddetli / %7.7->%9.7 artis + esitsiz-aralik-polinom — core-hukmu (Fig-borcu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:33541513&format=json&resultType=core
# hitCount=1 (2026-11-04) · Fakhouri vd. 2020, Vital Health Stat 2(185), inPMC=N/inEPMC=N
# prior-yetersiz + enhanced-azaltti + 30-county/5000-simulasyon — abstract-yonu (Fig-borcu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:37201135&format=json&resultType=core
# hitCount=1 (2026-11-04) · McQuillan vd. 2021, PMID 37201135, PMC10191170
# mulakat %68->%53 / cocuk %81->%65 / muayene|mulakat >%93 — abstract-duzeyi (Fig-borcu)

WEB (birincil, Europe PMC-disi):
- https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/OverviewBrief.aspx?Cycle=2021-2023 (mulakat %34.6/muayene %25.7/tarama %65.6; orneklemesizlik; birlestirme-uyarisi; 4-alternatif-agirlik; orta-nokta 2022.7 — bu turda web-duzeyinde dogrulandi)
- https://wwwn.cdc.gov/Nchs/data/ResponseRates/NHANES-August-2021-August-2023-Response-Rates.pdf (tarama %65.6; toplam mulakat %34.5/muayene %25.6)
- https://www.cdc.gov/nchs/data/series/sr_02/sr02-190.pdf (Fakhouri tam-rapor; CDC-kutuphane borcu)
```

(End of file — T317-K5, 2026-11-04)
