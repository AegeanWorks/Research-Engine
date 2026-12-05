# ÇALIŞMA KAYDI — va190s-seri-avi (T438 VA-190 GERÇEK: kesintisiz-demir-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (demir/ferritin/hepsidin × obezite/BMI/CRP × trend/kohort).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama.

---

## KÜNYE
- **Başlık:** Kesintisiz demir-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı; analit: ferritin/hepsidin/IL-6/CRP)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC lite ile doğrulandı, geri çekilme taraması yapılmadı)
- **Tam metne erişildi mi:** kısmi (Shields-vd. 2026 tam-metin Frontiers gövdesi + Fig 1 okundu, yeniden-digitize edilmedi; Aguree-derleme/RCT yalnızca özet düzeyinde → TASLAK; diğer adaylarda yalnızca başlık/lite)
- **Supplement okundu mu:** Shields'ta suppl=Y (lite `hasSuppl=Y`); supplement-PDF açılmadı → supplement-sayısı YOK
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T438 VA-190
- **Beklenen iz:** `ferritin/obesity/CRP 835` (veri-aciklari VA-190 satırı, 2026-10-30 Europe PMC) + Aguree-2026-review (aşağıda doğrulandı: PMID 42700347 + PMID 42613905 + PMID 42702832)

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tarama + bir tam-metin-gövde okuması, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** demir-inflamasyon-adipozite ekseni (kesin katman eşleşmesini ana oturum yapar)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda H-kartı/omurga yeniden okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=lite) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu hitCount **1310** (2026-11-06 anlık; indeks değişir); ilk-25 lite-kayıt başlık-düzeyinde elendi + 1 tam-metin-gövde (Shields) + web ~13 tekil aday
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (görev-emri, değiştirilmeden, aynen):
  `TITLE_ABS:(ferritin OR iron OR hepcidin) AND TITLE_ABS:(trend OR cohort) AND TITLE_ABS:(obesity OR BMI OR CRP)`
- **Europe PMC REST sorgu-izi (verbatim URL):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(ferritin%20OR%20iron%20OR%20hepcidin)%20AND%20TITLE_ABS:(trend%20OR%20cohort)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20CRP)&format=json&pageSize=25&resultType=lite`
- **Kontrol grubu:** ilk-25 başlık tek-tek okuma + en-yakın adayın (Shields 2026, PMID 42539493, PMCID PMC13423644) tam-metin-gövde + Fig 1 okuması + web tamamlayıcı sorgular (`ferritin obesity CRP cohort trend 2024 2025 2026`; `Aguree 2026 review iron ferritin obesity`)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) demir/ferritin/hepsidin + obezite/BMI eş-zamanlı ölçümü AYNI popülasyonda + ≥2 zaman noktası Fig/Tab (kesintisiz-seri), (b) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (c) kesitsel ferritin×BMI / tek-dalga NHANES / tek-kohort-tek-sonlanım / hastalık-seçili-kohort SERİ SAYILMAZ (AYRI notu düşülür)
- **Ölçüm yöntemi:** başlık/lite taraması + aday özet kontrolü + en-yakın seride tam-metin gövde + Fig 1 okuma (yeniden-digitize yok) + web adaylarında özet-düzeyi eleme (abstract-hüküm YOK)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan-literatür taraması).
Hücre çalışması ise (§3.4): uygulanamaz.
> Not: bu kayıt seri-avı olduğundan §3.3/§3.4 işletilmedi. FERRİTİN≠DEMİR-TAVANI + EKLEMLİ≠AYRI + CRP-ayar etiketi HER satırda uygulandı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | **1310** kayıt (2026-11-06 Europe PMC REST, lite) — ilk-25 başlık listesi tek-tek okundu (döküm aşağıda) | — | — | — | Europe PMC REST hitCount=1310 (2026-11-06 anlık) |
| Uygun kesintisiz demir-obezite eş-serisi (≥2 zaman noktası + aynı-popülasyon demir×adipozite Fig/Tab) | beklenen ≥1 | **0 (sıfır)** | − | − | — | bu kayıt (tarama) |
| En-yakın seri-1 (BMI-tabakalı 5-yıllık inflamasyon-trajektorisi, demir-serisi DEĞİL) | sağlıklı-kilo referans (BMI 18,5–24,9) | Shields-vd. 2026, Front Endocrinol, Optum Labs EHR, n=**17.710** (CD 4.235 + UC 4.139 + PsO 9.724 + PsA 3.656); ≥2 BMI ölçümü + 1/3/5-yıl izlem; obez (≥30) bazal CRP **%49–83 yüksek** (CD +%49 [34–66], UC +%59 [40–80], PsA +%79 [61–99], PsO +%83 [67–100]; tümü p<0,001); ESR **%24–48 yüksek** (CD +%24 [16–34], UC +%42 [29–55], PsA +%47 [36–58], PsO +%48 [39–58]); 5-yılda CRP/ESR atenüe ama çoğu kohortta anlamlı; **ferritin near-null** (obez-vs-sağlıklı oran 0,97–1,24 aralığı; CD/UC'de hiçbir zaman-noktasında anlamlı DEĞİL; aşırı-kilolu+komorbidite bazal oranları CD 1,01 [0,93–1,10], UC 1,00 [0,91–1,10], PsO 1,00 [0,89–1,12], PsA 1,10 [0,92–1,32] — tümü anlamsız) | CRP +%49–83; ESR +%24–48; ferritin ~0 | — | yukarıdaki %95 CI'lar + p<0,001 (CRP/ESR) / anlamsız (ferritin) | Shields 2026 tam-metin gövde + Fig 1 (PMID 42539493, PMCID PMC13423644; figürler yeniden-digitize edilmedi → D4 tavan) |
| Seri-1'de genel-popülasyon demir×adipozite eklemliliği | beklenen ≥1 | **0** — IMID-seçili 4 hastalık-kohortu (genel-popülasyon DEĞİL); ferritin IBD-dışı-kohortlarda rutin DEĞİL (diferansiyel-ascertainment; yazar-notu); CRP/ESR-serisi VAR ama demir-serisi YOK → EKLEMLİ-kritere girmez | − | − | — | Shields 2026 tam-metin (Methods + Discussion kısıtları) |
| Beklenen-iz kontrolü (veri-aciklari VA-190) | 2026-10-30: ferritin/obesity/CRP 835 | bu tur sorgusu farklı-kesişim (üçlü-TITLE_ABS + trend/cohort) → 1310 (2026-11-06); 835-sayısı ayrı-sorgu izidir, birleştirilmedi | — | — | — | sorgu-izi (yukarıda) |
| Aguree-2026-review izi (web, özet-düzeyi → TASLAK, VERİ DEĞİL) | — | Aguree & Meng 2026, Curr Obes Rep, PMID **42700347** (derleme; PubMed/Web of Science ~Haz-2026'ya kadar; IL-6→JAK/STAT3→hepsidin→ferroportin-degradasyonu → hipoferremi + normal/yüksek-ferritin; ferritin+CRP+TSAT+sTfR çoklu-belirteç önerisi) + Aguree-vd. 2026 EGCG pilot-RKÇ, PMID **42613905** (n=**17**, BMI≥30 kadın, 400 mg/gün EGCG vs plasebo, 8-hafta; demir-stabil) + Aguree & Tadikonda 2026 mektup, PMID **42702832** (ABD-kadın inflamasyon-maskelemesi) — tam-metin açılmadı → iddia YOK | — | — | — | PubMed özet-düzeyi (2026-11-06 web) |
| Aleyhte-veri-1 (Fig-düzeyinde doğrulanmış, önceki tur) | non-obez baz | Yanoff-vd. 2007, n=**406** (DEXA n=332): obez ferritin **81,1 vs 57,6 µg/L** (+23,5/+%40,8, p=0,009; alım-null: gıda p=0,91); CRP **0,75 vs 0,34 mg/dL** (2,2-kat, p<0,0001); demir −%12,4 (p=0,002); ferritin-BMI univariate-null (Fig 1c/2c r²≈0,001–0,002, p=0,11/0,59) | +23,5 µg/L ferritin; +0,41 mg/dL CRP | +%40,8; +%120,6 | yukarıdaki p'ler | PMID 17438557, Fig 1/2 + Tablo 1/2 (T353 K5a kaydından devir; yeniden-okunmadı) |
| Aleyhte-veri-2 (Fig-düzeyinde doğrulanmış, önceki tur) | BKİ-sürekli, CRP-öncesi | Davis-vd. 2022, ABD WRA n=**3024**: toplam-etki **+%1,3**/BKİ-birimi [0,6–2,0] → CRP-sonrası doğrudan-etki **−%0,03** [−1,0–0,08] (anlamsız); aracılık **%100** CRP-üzerinden [1,0–1,7] | −1,33 puan (sönüm) | %100 aracılık | yukarıdaki CI'lar | PMID 36475018, Tablo 1/3 + Fig 1/2 (T353 K5b kaydından devir) |
| Aleyhte-veri-3 (Fig-düzeyinde doğrulanmış, önceki tur) | plasebo/kontrol | STRIDE donör-RKÇ n=**692** (2-yıl): ferritin-Δ +18,3/+16,7/+10,3 ng/mL (p<0,0001; 19-vs-38 mg eşdeğer) ama **kilo/BMI/yağ ölçülmedi** (yalnızca model-kovaryatı) → DONÖR-ADİPOZİTE-YOK | — | — | p<0,0001 (demir); adipozite YOK | PMID 26813849, Tablo 3–6 + Fig 1/2 (T353 donör kaydından devir) |
| İlk-25 lite-döküm (neden-AYRI; başlık-düzeyi, VERİ DEĞİL) | — | 1) 42216118 adenotonsil-hipertrofi çocuk-kesit (trend yok); 2) 42867295 maternal-adiposite derlemesi (seri yok); 3) 42933603 PRATHAM yaşlı-anemi RKÇ (obezite-seri yok); 4) 42539493 Shields (yukarıda seri-1, EKLEMLİ-DEĞİL); 5) 42100995?/42100998 demir-kanser kohortu (sonlanım adipozite DEĞİL); 6) 42353094 Kazak TF/TMPRSS6 pilotu (genetik, trend yok); 7) 42822528 hepsidin-aşı-yanıtı 6-ay çocuk (sonlanım adipozite DEĞİL); 8) 42062773 RODAM akut-faz→KBH kohortu (sonlanım KBH); 9) 42739203 Orta-Asya ferritin-MetS kohortu (kesit-ağırlıklı, trend-seri yok); 10) 42353970 pediatrik-obezite Zn/Fe kesit (CRP-tavanlı); 11) 42157133 hepsidin-yaşlı kesit; 12) PPR1307546 astım-demir preprinti (sonlanım akciğer); 13) PPR1274911 MHF-bariatrik kesit (trend yok, FERRİTİN-tavanı); 14) 42551002 REM-ferritin longitudinal (sonlanım uyku); 15) 42807210 ferritin-sinovite RA (sonlanım sinovit); 16) 41932199 hepsidin-meme-kanseri 2-kohort (obez/nonobez tabakalı AMA sonlanım prognoz, adipozite-trend DEĞİL → en-yakın prospektif-hepsidin AYRI); 17) 42951108 SANAD-ASD kesit; 18) 41711229 ferritin-HF mortalite; 19) 42485105 gebelik-IV-vs-oral kesit; 20) 39779726 obezite-demir-IV-supplement (terapi, popülasyon-trend DEĞİL); 21) 40036737 RDEB-anemi (nadir-hastalık); 22) 42739110 şiddetli-obezite multivaryat kesit (trend yok); 23) 42481186 gebelik-demir→GDM retrospektif (sonlanım GDM); 24) 42549456 KBH-renal kohort (sonlanım renal); 25) 42797027 de-Cuevillas Akdeniz-enerji-kısıtlı longitudinal (R3-ailesi; müdahale-içi korelat, popülasyon-trend DEĞİL) | — | — | — | Europe PMC lite ilk-25 (2026-11-06) |
| Web-tamamlayıcı (özet-düzeyi; VERİ DEĞİL) | — | `ferritin obesity CRP cohort trend 2024 2025 2026` → Gambiya hepsidin/obezite-T2D kesiti 2025 (n=48 obez + 30 obez-T2D; IL-6/CRP-yüksek, hepsidin-demir-ilişkili; trend YOK → ters-yönle uyumlu AYRI) + ABD-NHANES demir-vs-overweight 2025 (ferritin-ilişkisiz p>0,05, CRP-kovaryat-eksik → null-AYRI) + KPC-kohort 2026 (kesit, trend YOK) + Fron-Endocrinol Shields-özeti (seri-1 ile aynı) — sürekli genel-popülasyon eş-serisi web'de de YOK | — | — | — | web (2026-11-06) |

- **Dağılım ölçüsü:** Shields oranları model-tabanlı ortalama-oranları (%95 CI); geometrik/aritmetik ayrımı gövdede model-notunda (yeniden-hesap yok). Tarama-sayıları (1310/835) hitCount'tur, dağılım taşımaz.
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (demir×adipozite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Seri-1 kısmi-K8 (IMID-seçili, EKLEMSİZ): n=17.710 + BMI-dağılımı (%37–53 obez) + bazal CRP/ESR oranları yukarıda; demir-mutlakları (serum-demir/TSAT) bu seride YOK.
- **Doz–yanıt (K4):** kurulamaz (eş-seri yok). Seri-1'de BMI-kategorik gradyan VAR (sağlıklı < aşırı-kilolu+komorbidite < obez) ancak demir-dozu YOK.
- **Zaman seyri:** ≥2 zaman-noktalı demir-obezite eş-serisi 1310+web taramasında YOK. Demir-DIŞI seri (CRP/ESR×BMI IMID-kohortlarında 0/1/3/5-yıl) 5-yıllık nokta taşır ancak demir-kolu taşımaz.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok).
- **Dropout / kayıp veri:** tarama %100 değil (1310 isabetin yalnızca ilk-25 lite-dilimi elendi; 1285 isabet tek-tek elenmedi → `taranmadı` notu). Shields: 69.932 uygun başlangıçtan 17.710 (%25,3) tüm-izlem-kriterini karşıladı (eksik-veri MAR-varsayımıyla GLMM; imputasyon yok).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figürler yeniden-digitize edilmedi — K1).
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-06 anlık hitCount=1310 geçerlidir, indeks zamanla değişir. Beklenen-iz 835 (2026-10-30, ayrı-sorgu) ile birleştirilmedi.
- **Geri çekilme:** taranmadı (lite `isRetracted` alanı yok; formal RetractionWatch/PubMed-retraction sorgusu yapılmadı → TASLAK-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla bu TEK-sorguda Fig/Tab düzeyinde doğrulanmış kesintisiz (≥2 zaman-noktalı, aynı-popülasyon) demir/ferritin/hepsidin × obezite/BMI eş-serisi YOK (EKLEMLİ-sıfır). En-yakın seri (Shields 2026, n=17.710, 5-yıllık BMI-tabakalı CRP/ESR-trajektorisi) gerçek bir longitudinal seridir AMA (i) IMID-seçili kohorttur (genel-popülasyon DEĞİL), (ii) demir-kolu taşımaz — ferritin near-null ve diferansiyel-ascertainment'lıdır, (iii) serum-demir/TSAT/hepsidin/IL-6-trendi yoktur. Prospektif-hepsidin en-yakını (Cescon 2026, 2-kohort meme-kanseri) sonlanımı adipozite-trend DEĞİL. Aguree-2026 izleri (derleme + n=17 EGCG-RKÇ + AJH-mektubu) özet-düzeyinde mekanizma/ölçüm-çerçevesini doğrular ama eş-seri taşımaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, demir-obezite ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış eş-serinin bu sorguda bulunamadığını gösterir. Shields'taki CRP +%49–83 / ESR +%24–48 gradyanları demir-nedeni kanıtı DEĞİLDİR (ferritin near-null + CRP/ESR inflamasyon-belirteci; yazarlar da nedensellik kurmaz). KPC/Gambiya/NHANES kesit-β'larından trend çıkarılamaz (K1 + TERS-TAVANI + CRP-borcu). Aguree-özet cümlelerinden (IL-6→hepsidin→hipoferremi) Fig-sayısı çıkarılamaz. 1310-sayısı AYRI-havuz büyüklüğüdür, birleştirilemez.
- **Nedensellik etiketi (K6):** **K6-uygulanamaz** (eş-seri yok; nedensellik kurulamaz). Seri-1 tek-başına K6-alsaydı dahi **KORELE** tavanını aşamazdı (gözlemsel EHR-kohortu, IMID-seçilimi, ferritin-ascertainment-yanlılığı, non-IMID-karşılaştırma yok).
- **Ters nedensellik kontrolü (K7):** **Değerlendirilemez** (eş-seri yok). Mevcut en-yakın veri ters-yöne açıktır (obezite/inflamasyon→hepsidin/ferritin; Aguree-çerçevesi + Davis-%100-aracılık + Yanoff-CRP-paralelliği K7'yi kapatmaz, ters-yönle uyumludur).
- **İnsana çeviri mesafesi:** çok-uzak — Fig-doğrulanmış kesintisiz demir→adipozite eş-serisi sıfırdır (Fig-düzeyi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Bu taramada abstract okunarak iddia çıkarılmadı** (figures+supplement-only kuralı). Shields yazar-iddiası (tam-metin gövdeden, VERİ DEĞİL): obezite/aşırı-kilo 4 IMID'de de kalıcı CRP/ESR-yükselmesiyle ilişkili; ferritin near-null (demir-depolarıyla değil inflamasyonla birlikte-yorumlanır); adipoz-doku kalıcı inflamasyon-kaynağı olabilir (ilişki, nedensellik DEĞİL — gözlemsel tasarım). Uyum: değerlendirilemedi (Fig yeniden-digitize edilmedi; D4-tavan).
- **Aguree-vd. yazar-iddiaları (özet-düzeyi, VERİ DEĞİL):** obezite sistemik demir-işleyişini bozar + ferritin tek-başına güvenilmez → ferritin+CRP+TSAT+sTfR çoklu-belirteç (derleme); EGCG 400 mg/gün 8-haftada demir-durumunu maddi-bozmaz (pilot-RKÇ, n=17); obezite-inflamasyonu ABD-kadınında demir-eksikliğini maskeler (mektup). Uyum: değerlendirilemedi (tam-metin açılmadı).
- **Elenen adayların yazar-iddiaları** bu kaydın konusu dışındadır; uyum-değerlendirmesi yapılmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Ana-sorgu TITLE_ABS-kısıtlıdır; başlıkta geçmeyen gerçek-eş-seriyi kaçırır. (2) 1310 isabetin yalnızca ilk-25 lite-dilimi elendi; 1285 isabet tek-tek elenmedi. (3) Seri-1 IMID-seçili (Optum-EHR, %86–90 beyaz, ticari-sigorta-ağırlıklı) + ferritin diferansiyel-ascertainment'lı (IBD'de rutin, psoriatik-hastalıkta değil) + non-IMID-karşılaştırma YOK. (4) Ferritin akut-faz-reaktanıdır; CRP-ayarsız katsayı inflamasyon-karışımlıdır (TERS-TAVANI). (5) Core/EXT_ID doğrulama + geri-çekilme taraması yapılmadı (TEK-sorgu sınırı). (6) Aguree/RCT/mektup tam-metinleri açılmadı (özet-tavanı).
- **İstatistik sorunlar:** hitCount anlıktır; lite/özet-sayılarına CI/güç uygulanamaz. Sıfır-eş-seri-bulgusu, yokluğun-kanıtı değildir. Shields oranları IPW+GLMM model-oranlarıdır (yeniden-hesap yok; zamanla-atenuasyon + çoklu-karşılaştırma notu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon-beyanı çekilmedi (tarama düzeyi; Shields: AMGA/Optum-ağı + yazar-beyanları tam-metinde, bu kayda alınmadı) → değerlendirilemedi.
- **Tekrarlanabilirlik (K10):** sorgu-dizesi + REST-URL + tarih (2026-11-06) + hitCount (1310) + PMID-doğrulamalar (lite) bu kayıtta; aynı REST ile tekrarlanabilir. Ancak indeks değişir; hitCount anlıktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK + tarama; iddia-defterine satır yazılmadı — görev yasağı: ledger/Z/sentez/iddia/INDEX'e dokunulmadı).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi eş-seri YOK; aleyhte-kanıt taşınmadı — aleyhte Fig-sayıları VERİ tablosunda devir-notuyla tutulur, hüküm kurulmaz).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (görev TEK-arama ile sınırlı; yeni okuma önerilmedi).
- **Açtığı veri açığı:** (1) Shields-tam-metinde serum-demir/TSAT/hepsidin/IL-6-trend Fig-tablosu YOK (CRP/ESR-serisi var, demir-serisi yok); (2) Aguree-çerçevesinde CRP-ayarlı prospektif ferritin→adipozite kohortu Fig-tablosu (bu taramada YOK); (3) genel-popülasyon (IMID-dışı) ≥2-noktalı demir×BMI eş-serisi Fig/Supplement (bu sorguda YOK; ilk-25-dışı 1285 kayıt + başlık-dışı eş-seriler taranmadı — öncelik: KNHANES/NHANES-tekrarlı-dalga Fig/Supplement eklemlilik kontrolü).

---
*Arama kaydı (dosyada): Europe PMC REST hitCount=1310 (2026-11-06) + ilk-25 lite-döküm (yukarıda) + web sorguları (`ferritin obesity CRP cohort trend 2024 2025 2026`; `Aguree 2026 review iron ferritin obesity`) + Shields tam-metin-gövde + Fig 1 okuması (yeniden-digitize yok). Abstract-hüküm YOK (D4/E3 tavanı).*
*Beklenen-iz notu: `ferritin/obesity/CRP 835` (2026-10-30, ayrı-sorgu) + Aguree-2026-review (PMID 42700347 / 42613905 / 42702832, özet-düzeyi) doğrulandı; eş-seri taşımıyor.*
