# ÇALIŞMA KAYDI — va172-seri-avi (T416 VA-172: kesintisiz-NNS-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (NNS/tatlandırıcı × obezite/BMI/weight × trend/time-series).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.

---

## KÜNYE
- **Başlık:** Kesintisiz NNS-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T416 VA-172)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri ve aleyhte-veri VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** kısmi (CARDIA 37443272 özet + PMC10511315 açık-erişim varlığı doğrulandı, bu turda Fig yeniden-digitize edilmedi; SALSA 25780952 PMC4498394 açık-erişim varlığı doğrulandı, Fig yeniden-digitize edilmedi; diğer 29-vuruş adaylarında yalnızca başlık/özet düzeyi)
- **Supplement okundu mu:** uygulanmaz (bu turda Fig/Tab yeniden-açılmadı; CARDIA Europe PMC core `hasSuppl: Y`, SALSA `hasSuppl: N` olarak kayıtlı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T416 VA-172 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar tam-metin-gövde + önceden Fig-düzeyinde çıkarılmış kayıtlar düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** tatlandırıcı-maruziyet bağlam katmanı (NNS-tüketim-trendi × kilo-serisi eklemlilik kontrolü); mekanizma katman eşleşmesini ana oturum yapar
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (AYRI-trendler eklemli-kanıt SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM
- **Model sistemi:** Europe PMC REST (resultType=core) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu 29 isabet; ilk 25 başlık tek-tek okundu; tamamlayıcı web taraması webfetch üzerinden (aşağıda)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:("non-nutritive sweetener" OR NNS OR aspartame OR sucralose OR stevia) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI OR weight)`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** PMID doğrulama (Europe PMC `EXT_ID:... AND SRC:MED`, `resultType=core`: 37443272, 25780952 doğrulandı 2026-11-06; 22854409, 25804272, 30283913, 30932727, 28716847 önceden 2026-11-04 doğrulanmış, bu turda yeniden okunmadı) + tam-metin varlık kontrolü (PMC10511315, PMC4498394) + webfetch tamamlayıcı
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) NNS/tatlandırıcı etiketi + trend/time-series + obezite/BMI/weight eş-zamanlı ölçümü (ulusal-kayıt, NHANES, claims, satış-paneli, atık-su; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda/dönem) Fig/Tab/tam-metin-gövdeden, (c) kesit/RCT/derleme/tek-zamanlı kohort eklemli-seri SAYILMAZ; BMI-tabakalı tüketim-prevalansı (aynı-NHANES içi stratifikasyon) trend×trend SAYILMAZ
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + en yakın seride tam-metin varlık kontrolü + PMID Europe PMC doğrulaması; Figür-düzeyi sayılar yalnızca önceden Fig-düzeyinde çıkarılmış VA-172 kayıtlarından taşınır (bu turda yeniden-digitize YOK → D4 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 29 kayıt (2026-11-06 Europe PMC REST, core) — ilk 25 başlık tek-tek okundu, üç-kavramı birden taşıyan eklemli-seri YOK | — | — | — | Europe PMC REST (hitCount=29) |
| Uygun NNS-obezite/BMI/weight zaman-serisi (≥2 zaman noktası + eş-ölçüm, aynı Fig/Tab) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| İlk-25 dökümü (sıralama: varsayılan relevance; kaynak \| PMID \| başlık-kırpıntı) | — | 1. MED 40939275 pediatrik-hipertansiyon tatlandırıcı (trend-seri yok → AYRI) / 2. MED 40127735 CPS-3 NNS-metabolik/inflamatuvar kesit-alt-çalışma (seri yok → AYRI) / 3. MED 42568329 neonicotinoid-gonadal (konu-dışı) / 4. MED 37443272 CARDIA aspartam/sakarin-adipoz prospektif (trend-seri DEĞİL, aşağıda aleyhte-veri) / 5. MED 39245170 yoğurt-tüketici-algısı (seri yok) / 6. MED 33868167 pediatrik-NNS derleme (seri yok) / 7. MED 42514406 14-gün sukroz/NNS glukoz-lipid RCT (trend yok) / 8. MED 34389515 POINT-yorum NNS-obezite (görüş, seri yok) / 9. MED 40401256 pirinç-puding stevia-kalite (konu-dışı) / 10. MED 37490630 NutriNet-Santé NNS-T2D prospektif (kilo-serisi yok → AYRI) / 11. MED 37544714 clothianidin-transgenerasyonel (konu-dışı) / 12. MED 36500986 NHANES-1988-2018 LCS-kanser (trend var ama sonlanım kanser, BMI kovaryat → AYRI) / 13. MED 35324894 NutriNet-Santé NNS-kanser (trend×kilo yok) / 14. MED 40873130 koyun-hindgut-asidoz (konu-dışı) / 15. MED 33967331 sıçan-kronik-tatlandırıcı 104/197/288-gün (insan-serisi yok) / 16. MED 28347724 fare-aralıklı-tatlı-çözelti (trend yok) / 17. MED 30388004 steviol-glikozit fizyolojisi (konu-dışı) / 18. MED 30019656 hindistan-cevizi-jöle-stevia 12-kişi akut (trend yok) / 19. MED 29209495 yavru-köpek-supplement (konu-dışı) / 20. MED 32910867 Portekiz-içecek NNS-maruziyet-tahmini (obezite-serisi yok → AYRI) / 21. MED 25879513 şeker-aşırı-tüketim görüş (seri yok) / 22. MED 12230233 Avustralya-1995 ebeveyn-BMI kesiti (NNS yok) / 23. AGR IND43812822 aspartam-kilo-kontrol derlemesi (seri yok) / 24. MED 9449223 asesülfam-K sitogenetik-fare (trend yok) / 25. MED 16507461 aspartam-karsinojenisite Ramazzini (trend yok) | — | — | — | Europe PMC REST ilk-25 (2026-11-06) |
| Kalan 4 kayıt | — | açılmadı (`taranmadı` notu; TASLAK sayılmaz, yalnızca kapsam-dışı) | — | — | — | K12f notu |
| En yakın AYRI-trend-1 (NNS-trend var, obezite-serisi YOK) | — | Sylvetsky 2012 AJCN (PMID 22854409, 2026-11-04 doğrulanmış, PMC3417218): NHANES 1999–2008 LCS-trend var (çocuk-herhangi %8,7→%14,9; yetişkin %26,9→%32,0), ancak Fig1/Fig2 yalnızca tüketim-serisi; kilo-serisi aynı-Fig/Tab'de zaman-serisi olarak YOK → AYRI | — | — | P-trend<0,001 / <0,001 | önceden Fig-düzeyi kayıt `va172-nns-tuketim-trend.md` (bu turda yeniden-digitize YOK) |
| En yakın AYRI-trend-2 (NNS-trend var, ortak Fig/Tab YOK) | — | Drewnowski-Rehm 2015 EJCN (PMID 25804272, 2026-11-04 doğrulanmış): NHANES 1999–2008 yetişkin ~%30 LCS, içecek-trend artışı + BMI-kovaryat ayarlı, ortak Fig/Tab'da tüketim×obezite iki-serisi YOK → AYRI | — | — | — | önceden Fig-düzeyi kayıt (yukarıdaki dosya) |
| Aleyhte-veri-1 (prospektif, seri DEĞİL — en güçlü) | non-user interval ΔWC 0,77 cm (%95 GA 0,29–1,23) | DS-kullanıcı interval ΔWC 2,11 cm (%95 GA 1,45–2,76), p<0,001 (~2,7 kat); occasional 1,76 cm (0,96–2,57); daily 3,04 cm (1,82–4,26); trend p=0,002; kümülatif 0,80 / 1,83 / 3,16 inç | +1,34 cm (tümü vs non-user); daily vs non-user +2,27 cm | — | p<0,001; p-trend=0,002 | Fowler SALSA 2015 (PMID 25780952, PMC4498394; 2026-11-06 EXT_ID doğrulandı, hasSuppl N; sayılar önceden Fig-düzeyi `va172-k5a-aleyhte-en-guclu-aday.md` + 2026-11-06 abstractText çapraz-kontrol) |
| Aleyhte-veri-2 (prospektif BT-hacim, seri DEĞİL) | referans: tüketmeyen (kovaryat-düzeltmeli) | Total-ArtSw/aspartam/sakarin/diyet-içecek → VAT/SAT/IMAT hacmi pozitif (tümü p-trend ≤0,001); sukraloz null (p-trend>0,05). Aynı maruziyetler BKİ/kilo/bel ve 25-yıllık artışla ilişkili. Sakkarin hariç (p-trend=0,13) ArtSw/diyet-soda insidans-obezite riskiyle ilişkili (medyan 17,5 yıl) | — | — | p-trend ≤0,001 vs >0,05 | Steffen CARDIA 2023 (PMID 37443272, PMC10511315; 2026-11-06 EXT_ID doğrulandı, hasSuppl Y; sayılar önceden Fig-düzeyi `va172-nns-prospektif-bag.md` + 2026-11-06 abstractText çapraz-kontrol) |
| Aleyhte-veri-3 (meta, kohort-kolu pozitif / RCT-kolu null) | referans: tüketmeyen | Kohort: sürekli-NNS-BMI korelasyon 0,05 (%95 GA 0,03–0,06; I² %0; 2 kohort n=21.256); kantil: günlük-tüketen 8-yıllık BMI artışı MD +0,77 kg/m² (%95 GA 0,47–1,07; n=3.371 tek-çalışma). RCT-kolu (tez lehine): BMI MD −0,37 kg/m² (%95 GA −1,10 ila 0,36; I² %9; n=242) — anlamsız | +0,77 kg/m² (kohort-kantil); −0,37 kg/m² (RCT, anlamsız) | — | yukarıda | Azad 2017 CMAJ (PMID 28716847, PMC5515645; 2026-11-04 EXT_ID doğrulandı; sayılar önceden Fig-düzeyi `va172-k5a-aleyhte-en-guclu-aday.md`; bu turda yeniden-digitize YOK) |
| Tamamlayıcı web araması | — | `NHANES non-nutritive sweetener consumption trend obesity BMI time series` + `aspartame sucralose stevia consumption trend obesity time series joint figure` — Exa-kotası 2026-11-06'da dolu (`402: Exa free allowance exhausted`), webfetch ile Europe PMC fullText/DOI linkleri üzerinden tamamlandı; NNS × obezite/BMI eş-zamanlı eklemli-serisi web'de de YOK | — | — | — | web (2026-11-06; kota-hatası + webfetch) |
| PMID doğrulama (2026-11-06 taze) | 2/2 bulundu | 37443272 (CARDIA, PMCID PMC10511315, ppublish, OA), 25780952 (SALSA, PMCID PMC4498394, ppublish) — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (2/2) | — | — | — | Europe PMC REST 2026-11-06 |
| PMID doğrulama (2026-11-04 önceden, yeniden okunmadı) | 6/6 bulunmuştu | 22854409, 25804272, 30283913, 30932727, 33254907, 28716847 — EXT_ID ile doğrulanmış, geri-çekilme YOK | — | — | — | `va172-nns-tuketim-trend.md` + `va172-k5a-aleyhte-en-guclu-aday.md` |

- **Dağılım ölçüsü:** uygulanmaz (ortak seri yok; aleyhte-veri GA'ları yukarıda aynen taşındı, yeniden-hesap YOK)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (NNS×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). AYRI-K8 yalnızca atıf-kayıtlarda: NHANES-trend mutlak + baz + dönem tam (Sylvetsky/Drewnowski), CARDIA/SALSA mutlak + GA + dönem tam — ancak ortak-seri üçlüsüne girmez, birleştirilemez.
- **Doz–yanıt (K4):** ortak-seride uygulanmaz; aleyhte-veride SALSA doz-gradyanı var (non-user 0,77 → occasional 1,76 → daily 3,04 cm, p-trend=0,002) ancak gözlemsel + kalori-düzeltmesiz (aşağıda)
- **Zaman seyri:** ≥2 zaman-noktalı NNS-obezite/BMI eş-serisi 29 + web taramasında YOK. NNS-tekil seri 10-yıllık nokta taşır (NHANES 1999–2008) ancak obezite kolu taşımaz; CARDIA/SALSA prospektif-takip taşır ancak ulusal-trend-serisi değildir.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama ilk-25 %100 (başlık) + kalan-4 taranmadı (K12f); tam-metin madenciliği yalnızca varlık-kontrolü düzeyinde — başlığında sinyal taşımayan eş-seri kaçmış olabilir
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, verilen aynen-sorgu kapsamında kesintisiz (≥2 zaman-noktalı, aynı Fig/Tab'da) NNS-obezite/BMI/weight eş-serisi YOK (29 vuruş, ilk-25 tarandı, 0 uygun). En yakın kayıtlar AYRI'dır: NNS-tüketim-trendi (Sylvetsky/Drewnowski/NHANES) obezite-kolu taşımaz; prospektif NNS-kilo sinyali (CARDIA/SALSA/Azad-kohort) ulusal-trend-serisi taşımaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "NNS-kilo ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. AYRI-trend yönleri (Sylvetsky-artış, Drewnowski-artış) eklemlilik-kanıtı sayılmaz. CARDIA/SALSA pozitif yönü + Azad-RCT null yönü bu kayıtta birleştirilip nedensel-hükme dönüştürülemez (D4/E3 tavan + K7 açık).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz (eş-seri yok); ayrıştırıcı veri yok. NOT (aleyhte-veri için, hüküm değil): SALSA kalori-alımı düzeltmesizdir (yazar beyanı); CARDIA/Azad gözlemsel-kolda artık-karıştırma + ters-nedensellik dışlanamaz, RCT-kolu null/ters-yöndedir — detay önceden Fig-düzeyi kayıtlarda.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Steffen-CARDIA 2023: uzun-süreli aspartam/sakarin alımı daha büyük VAT/IMAT/SAT + insidans-obezite riskiyle ilişkili olabilir. Fowler-SALSA 2015: artan diyet-soda alımı artan abdominal-obeziteyle ilişkili, kardiyometabolik-risk yolu olabilir (nedensellik iddia etmez). Azad-2017: RCT'ler kilo-yararını desteklemez; gözlemsel alım artmış BMI ile ilişkili olabilir, deneysel doğrulama yok. Sylvetsky-2012: LCS-içecek-tüketimi çocuklarda on-yılda ikiye katlandı, sağlık-etkisi için ek-araştırma gerekir.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Yazar-iddiaları kendi kohort/trend-paydasında tutarlıdır, ancak hiçbir yazar-iddiasında NNS-tüketim + ulusal-obezite eklemli-trend-serisi Fig/Tab-düzeyinde yoktur; bu kayıt yazar-iddialarını doğrulamaz, yalnızca eklemli-trend yokluğunu raporlar.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS aynen-sorgu + webfetch-tamamlayıcı; 29'un ilk-25'i başlık-düzeyinde, kalan-4 açılmadı; tam-metin Fig/Tab madenciliği bu turda yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); websearch-Exa kotası dolu (402) → web-kapsamı webfetch ile sınırlı.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); aleyhte-veri CI/p'leri yeniden-hesaplanmadı, aynen taşındı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** CARDIA: NHLBI R01/R21/HHSN hibeleri (Europe PMC grantsList); SALSA: NIA/NCATS/NCRR/NIDDK hibeleri; bu arama kaydının kendisi için fon beyanı yok.
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount (29) + PMID-doğrulamalar (2/2 taze + 6/6 önceden) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).
- **Erişim:** Doğrulanmış 2 PMID açık-erişim PMC taşır (PMC10511315, PMC4498394); 29-vuruş ilk-25'ten kapalı-erişim adaylarda tam-metin Fig/Tab-id bu kayda alınmadı; erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız NNS-trend anlatılarına karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Steffen BT ve ark. Int J Obes 2023 (PMID 37443272, PMCID PMC10511315, OA) — prospektif BT-hacim adayı (seri değil); Fowler SP ve ark. J Am Geriatr Soc 2015 (PMID 25780952, PMCID PMC4498394) — prospektif bel-çevresi adayı (seri değil); Sylvetsky AC ve ark. Am J Clin Nutr 2012 (PMID 22854409, PMCID PMC3417218, OA) — NNS-tekil-trend Fig/Tab K8 adayı (bu turda figürler yeniden açılmadı).
- **Açtığı veri açığı:** ICD/NHANES/satış/atık-su-tabanlı seride NNS-tüketim + ulusal-obezite/BMI eş-tabakası + aynı-Fig/Tab eş-seri YOK; bu açık kapatılmadan VA-172 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)
- **Arama kaydı (dosyada):**
  - Sorgu (aynen): `TITLE_ABS:("non-nutritive sweetener" OR NNS OR aspartame OR sucralose OR stevia) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI OR weight)`
  - Europe PMC REST: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22non-nutritive%20sweetener%22%20OR%20NNS%20OR%20aspartame%20OR%20sucralose%20OR%20stevia)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=core`
  - Damga: 2026-11-06; hitCount=29; ilk-25 tarandı, kalan-4 taranmadı
  - Web: Exa-402 kota-hatası (2026-11-06) + webfetch-tamamlayıcı; eklemli-seri web'de de bulunamadı
  - Kural notu: defter/ledger/Z-skoru/senteze dokunulmadı; chunk/INDEX/peer/trap dosyasına dokunulmadı; abstract-hüküm kurulmadı (D4/E3 tavan)
