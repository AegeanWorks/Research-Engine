# ÇALIŞMA KAYDI — va160-seri-avi (T406 VA-160: kesintisiz-H2RA-kilo-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (H2RA × reçete/trend × kilo/BMI/obezite, yetişkin, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).

---

## KÜNYE
- **Başlık:** Kesintisiz H2RA-kilo zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T406 VA-160)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri/aday VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır (bu turda tam-metin Fig açılmadı; yalnızca Europe PMC REST lite/core başlık-özet + web özetleri) → **kayıt TASLAK, iddia üretmez**
- **Supplement okundu mu:** uygulanmaz (seri bulunamadı; aday suppl durumu Europe PMC core'dan: Ranjbar hasSuppl=N, Choi hasSuppl=Y ancak kilo kolu yok)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T406 VA-160 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; VA-160 H2 ekseni)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core/lite) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu 16 isabet (core); daraltılmış lite 11; tamamlayıcı TITLE taramaları 13 + 25; web ~10 tekil aday
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(H2RA OR "H2 blocker" OR ranitidine OR famotidine) AND TITLE_ABS:(trend OR prescription) AND TITLE_ABS:(weight OR BMI OR obesity)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 23984393, 39788691, 37935487, 37269368, 36519289, 15163444, 8388286, 8388285) + başlık-özet üç-kavram eşleşme kontrolü + web (tamamlayıcı sorgular)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) yetişkin H2RA reçete/kullanım + kilo/BMI/obezite eş-zamanlı ölçümü, (b) ≥2 zaman noktası Fig/Tab (kesintisiz seri: ulusal-kayıt, claims, reçete-veritabanı, sentinel-ağ), (c) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (d) antipsikotik-zeminli kilo RKÇ'leri SERİ SAYILMAZ (tek-dönem müdahale, popülasyon serisi değil)
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması; Fig açılmadı (figür düzeyi hüküm yok → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam) | — | 16 kayıt (2026-11-06 Europe PMC REST, resultType=core) — başlık listesi tek-tek okundu, üç-kavramı birden taşıyan kesintisiz seri YOK | — | — | — | Europe PMC REST (hitCount=16) |
| Ana-sorgu daraltılmış (ranitidine/famotidine) | — | 11 kayıt (aynı tarih, resultType=lite) — 5 fark H2RA/"H2 blocker" text-mining yalancı-pozitifleri | — | — | — | Europe PMC REST (hitCount=11) |
| Uygun kesintisiz-H2RA-kilo-serisi (≥2 zaman + reçete/kullanım + kilo/BMI eş-ölçümü, yetişkin) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| Tek gerçek üç-kavram isabeti (ağırlık-RKÇ, seri DEĞİL) | — | Ranjbar ve ark. Biomed Res Int 2013 (PMID 23984393, PMCID PMC3745912, doğrulanmış; hasSuppl=N): "The effect of ranitidine on olanzapine-induced weight gain." — olanzapin-zeminli RKÇ, popülasyon reçete-serisi değil, ≥2 zaman-noktalı ulusal seri değil | — | — | — | özet/başlık (tam-metin Fig açılmadı → TASLAK) |
| Diğer 10 lite isabeti | — | 10/11 yalancı-pozitif (text-mined): Álvarez 2026 visual-synaptic (PMID 41980750), Cho 2024 pharmacy-inquiry ML (PMID 38452610), Yan 2021 gastritis-formula (PMID 34194556), Mannino 1998 ocular-H2 (PMID 15073985), Chen 2014 duodenitis (PMID 24761646), Odabasoglu 2006 ulcer-rat (PMID 16169175), Fraser 1992 alcohol-absorption (PMID 1600045), Weston 2005 spectrometry (PMID 16316164), Barbier 1993 reflux-esophagitis (PMID 8239492), Lucena 1992 geriatric-schedules (PMID 1583960) — başlığında trend+reçete+kilo üçlüsünü birlikte taşımaz | — | — | — | Europe PMC lite başlık listesi 2026-11-06 |
| En yakın seri-1 (reçete-trend var, kilo YOK) | — | Choi ve ark. J Prev Med Public Health 2025 (PMID 39788691, PMCID PMC11824620, doğrulanmış): ranitidin geri-çekilmesi sonrası Kore asit-süpresan ITS — H2RA DDD/100.000/gün geri-çekilme öncesi +6,9/ay (%95 CI 4,7–9,0), geri-çekilmede −1041,7 (%95 CI −1115,8 – −967,7), sonrası trend +6,6/ay; PPI +19,3/ay, sıçrama +235,2. Kilo/BMI/obezite kolu YOK | −1041,7 DDD (kesinti) | — | CI yukarıda (özet) | özet (ITS Fig var ancak kilo Figi yok → seri-kritere giremez) |
| En yakın seri-2 (reçete-trend var, kilo YOK) | — | Levy ve ark. CMAJ Open 2023 (PMID 37935487, PMCID PMC10635705, doğrulanmış): 6 Kanada eyaleti reçeteli ranitidin kullanımı 1996–2019 seri-kesitsel — ulusal seri Fig taşır, kilo/BMI kolu YOK | — | — | — | özet/başlık (kilo Figi yok) |
| En yakın seri-3 (kullanım-kayması var, kilo YOK) | — | Gunning ve ark. Dig Dis Sci 2023 (PMID 37269368, PMCID PMC10238237, doğrulanmış): 2019 ranitidin geri-çağrıları sonrası Kanada+ABD asit-süpresyon kayması — kullanım Fig taşır, kilo/BMI kolu YOK | — | — | — | özet/başlık (kilo Figi yok) |
| En yakın seri-4 (reçete-değişimi, kilo YOK) | — | Ku & Je Curr Med Res Opin 2023 (PMID 36519289, doğrulanmış): ranitidin çekilmesi sonrası GI-hastal news kohortunda reçete-değişimi — kilo/BMI sonlanımı YOK | — | — | — | özet/başlık |
| Tamamlayıcı TITLE trend/utilization | — | `TITLE:(ranitidine OR famotidine OR cimetidine OR H2RA) AND TITLE:(trend OR prescription OR utilization)` → 13 isabet (2026-11-06, lite); yukarıdaki 4 + Valent 2018 Udine PPI+ranitidin reçete, Good 2000 cimetidine-substitüsyon, Schmidt 1986 Danimarka cimetidine-utilization — hiçbirinde kilo/BMI Figi yok | — | — | — | Europe PMC REST (hitCount=13) |
| Tamamlayıcı TITLE weight | — | `TITLE:(ranitidine OR famotidine OR cimetidine) AND TITLE:(weight OR BMI OR obesity OR "weight gain")` → 25 isabet (2026-11-06, lite); ilgili yetişkin: Ranjbar 2013, Gu 2018 meta (PMID 28718688), Mehta 2016 doz-yanıt (PMID 25529756), Poyurovsky 2004 famotidin-olanzapin (PMID 15163444), López-Mato 2003 ranitidin-dozları (PMID 12883589), Rasmussen 1993 negatif (PMID 8388286), Støa-Birketvedt 1993 pozitif (PMID 8388285), Birketvedt 2000 42-ay (PMID 11208394), Støa-Birketvedt 1998 T2D (PMID 9822940) — tümü RKÇ/kesit/meta, popülasyon reçete+kilo eş-serisi değil | — | — | — | Europe PMC REST (hitCount=25) |
| Aleyhte veri-1 (negatif RKÇ, seri-karşıtı) | — | Rasmussen ve ark. BMJ 1993 (PMID 8388286, va160-1993-rasmussen kaydı): orta-obez 8 hf simetidin+diyet vs plasebo+diyet kilo kaybı 5,7 vs 5,9 kg, fark −0,2 kg, %95 CI −2,0 – +1,5, p=0,78 (abstract; Fig doğrulanmadı → TASLAK) | −0,2 kg | — | p=0,78 | abstract (TASLAK, Fig yok) |
| Aleyhte veri-2 (negatif pilot RKÇ) | — | Poyurovsky ve ark. 2004 (PMID 15163444, va160-2004-poyurovsky kaydı): famotidin 40 mg/gün + olanzapin 6 hf kilo artışı 4,8 (SD 3,2) vs 4,9 (SD 1,6) kg, gruplar-arası 0,14 (SD 1,3) kg, anlamsız; ≥%7 alım 4/7 vs 3/7 (abstract; Fig doğrulanmadı → TASLAK) | +0,14 kg | — | anlamsız beyan | abstract (TASLAK, Fig yok) |
| Tamamlayıcı web araması | — | `H2RA ranitidine famotidine trend prescription weight BMI obesity` + `ranitidine withdrawal utilization interrupted time series weight` (deep, 2026-11-06) — dönen tekil adaylar yukarıdakilerle aynı (Choi ITS, Mohyuddin 2020 kanser-kohortunda BMI>%30 kovaryat, Frontiers BMD-kohortunda BMI kovaryat, Davis 1990 ranitidin-PK obez); H2RA × reçete × kilo eş-serisi web'de de YOK | — | — | — | web (2026-11-06) |
| PMID doğrulama | 8/8 bulundu | 23984393, 39788691, 37935487, 37269368, 36519289, 15163444, 8388286, 8388285 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (8/8) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (ortak seri yok; aleyhte RKÇ SD/CI'ları abstracttan taşınmadı — Fig doğrulanmadı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (H2RA-reçete × kilo) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Reçete-tekil K8 yalnızca seri-1/2'de kısmi (DDD paydası, reçete sayıları) ancak kilo kolu olmadığı için üçlü-kritere girmez.
- **Doz–yanıt (K4):** uygulanmaz (seri yok)
- **Zaman seyri:** ≥2 zaman-noktalı H2RA-kilo eş-serisi 16+13+25+web taramasında YOK. Reçete-tekil seriler 6–23 yıllık nokta taşır (Levy 1996–2019; Choi ITS aylık DDD) ancak kilo kolu taşımaz.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 (16 ana-sorgu başlığı + 13+25 tamamlayıcı başlık + web adayları; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) yetişkin H2RA-kilo/BMI eş-serisi YOK. Tek gerçek üç-kavram isabeti (Ranjbar 2013) popülasyon serisi değil, olanzapin-zeminli RKÇ'dir. En yakın reçete-trend serileri (Choi 2025 ITS, Levy 2023 1996–2019, Gunning 2023 kayma, Ku 2023 kohort) gerçek reçete/kullanım zaman-serileridir ancak kilo/BMI kolu taşımaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "H2RA-kilo ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Ranjbar/Poyurovsky null'ları popülasyon-seri null'u olarak OKUNAMAZ (antipsikotik-zemin + küçük n + kısa süre). Choi/Levy/Gunning trend Figleri kilo Figi olarak OKUNAMAZ. Mohyuddin 2020'deki BMI>%30 kovaryatları (ranitidin %8,9, famotidin %10,8) H2RA-kilo etkisi kanıtı değildir (konfounder tablosu, seri değil).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: kod-varlığı ≠ reçete-sürekliliği; geri-çekilme sonrası ikame (PPI'ye kayma) serilerde sınıflama-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Ranjbar ve ark.: ranitidin olanzapin-kaynaklı kilo alımında etkililik sinyali (özet düzeyi, Fig açılmadı). Choi ve ark.: ranitidin çekilmesi H2RA DDD'de keskin düşüş + PPI'ye sıçrama, ardından toparlanma. Levy ve ark.: Kanada'da reçeteli ranitidin maruziyeti 1996–2019 serisi. Gunning ve ark.: 2019 geri-çağrıları sonrası asit-süpresyonda büyük kayma. Hiçbir yazar-iddiasında H2RA × kilo eş-serisi yoktur.
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — Fig açılmadı) · **Fark nerede:** tam-metin Fig/Tab okunmadan uyum hükmü verilemez (D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS/TITLE + web; 16+13+25 isabetin tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Figler yeniden-digitize edilmedi (D4 tavan); claims/reçete serileri yalnızca geri-çekilme dönemine yığılmış (Choi/Gunning/Ku/Levy) + validasyonsuz kod riski.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); seri-1 DDD CI'ları özet düzeyinde taşındı, iddia üretilmiyor.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama kaydının kendisi için fon beyanı yok; adayların fon beyanı bu turda okunmadı.
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount'lar (16 / 11 / 13 / 25) + PMID-doğrulamalar (8/8) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur; NOT: "kesintisiz H2RA-kilo serisi var" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Choi JP ve ark. 2025 (PMID 39788691, PMCID PMC11824620, açık-erişim) — reçete-tekil ITS Fig K8 adayı (kilo kolu YOK, doğrulandı); Levy AR ve ark. 2023 (PMID 37935487, PMCID PMC10635705) — 1996–2019 seri-kesitsel Fig adayı (kilo kolu YOK); Ranjbar F ve ark. 2013 (PMID 23984393, PMCID PMC3745912, açık-erişim) — ağırlık-RKÇ Fig adayı (seri değil, bu turda Fig açılmadı).
- **Açtığı veri açığı:** yetişkin H2RA reçete/kullanım + kilo/BMI eş-zamanlı ulusal-kayıt/claims/sentinel serisi (≥2 zaman noktası, K8'li) YOK; bu açık kapatılmadan VA-160 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)
