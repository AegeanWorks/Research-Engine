# ÇALIŞMA KAYDI — va179-seri-avi (T421 VA-179: kesintisiz-doğum-ağırlığı-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (doğum-ağırlığı/makrozomi/maternal-yaş × trend/prevalans × offspring-obezite/child-BMI eş-serisi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.

## KÜNYE
- **Başlık:** Kesintisiz doğum-ağırlığı-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** kısmi (Bond 2026 tam-metin PMC13289933 varlığı doğrulandı, Fig/Tab yeniden-digitize edilmedi; diğer adaylarda yalnızca başlık/özet taraması)
- **Supplement okundu mu:** uygulanmaz (bu turda Fig açılmadı → D4 tavan)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T421 VA-179 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet + önceki Fig-kayıtlarından alıntı düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** doğum-ağırlığı dağılımı → çocukluk obezitesi/BMI (kesin katman eşleşmesini ana oturum yapar)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (ayrı makrozomi-prevalans eğrisi + ayrı çocuk-obezite kesiti = eklemli SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=lite + core doğrulama) + web tamamlayıcı (PubMed web-arayüzü strict-alan çapraz-kontrolü); damga tarihi 2026-11-06
- **n:** ana sorgu 101 isabet (2026-11-06 Europe PMC REST, lite); ilk 25 başlık tek-tek okundu + 4 daraltma-sorgusu ilk-10'ları tarandı + PubMed strict-alan 0 isabet
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:("birth weight" OR macrosomia OR "maternal age") AND TITLE_ABS:(trend OR prevalence) AND TITLE_ABS:(offspring obesity OR child BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC `EXT_ID:` 42335027 hit=1; `pubType` içinde retraction/retraction-notice YOK) + PubMed strict-alan çapraz-kontrolü (0 sonuç) + daraltma-sorguları (A/B/C/D)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) doğum-ağırlığı/makrozomi/maternal-yaş etiketi + (b) prevalans/insidans/zaman-serisi (ulusal-kayıt, claims, sentinel-ağ; ≥2 zaman noktası Fig/Tab) + (c) AYNI popülasyonda offspring-obezite/child-BMI eş-ölçümü (eş-zamanlı eğri/tabaka); K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden; ayrı prevalans-eğrisi + ayrı obezite-kesiti = EKLEMLİ DEĞİL
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + en yakın adayda PMC-varlık kontrolü (gövde-digitize YOK) + PMID Europe PMC doğrulaması + PubMed strict-alan yokluk-kontrolü
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3): uygulanmaz (insan-seri avı).

Hücre çalışması ise (§3.4): uygulanmaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 101 kayıt (2026-11-06 Europe PMC REST, lite, `hitCount=101`) — ilk 25 başlık tek-tek okundu, üç-kavramı birden taşıyan eklemli-seri YOK | — | — | — | Europe PMC REST (hitCount=101; webfetch ile bağımsız doğrulandı) |
| Uygun eklemli-seri (≥2 zaman noktası + offspring-obezite/child-BMI eş-ölçümü, aynı popülasyon) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| Daraltma-A `macrosomia AND (trend OR prevalence) AND (offspring obesity OR child BMI)` | — | 32 isabet; ilk 10 başlık okundu (Obesity in Pregnancy StatPearls; Zanardo geç-fertilite/GDM-makrozomi; GO MOMs LGA-öngörü; paternal/maternal-BW→makrozomi ulusal-çalışma; GDM-metabolik-profil; IVF-paternal-BMI makrozomi/LGA; IOM-GWG Malezya) — eklemli-seri YOK | — | — | — | Europe PMC REST 2026-11-06 (hitCount=32) |
| Daraltma-B `"maternal age" AND (trend OR prevalence) AND (offspring obesity OR child BMI)` | — | 41 isabet; ilk 10 başlık okundu (gestasyonel-glukoz-intoleransı→çocukluk-obezitesi; GDM-prevalans; Akdeniz-diyeti→çocuk-overweight; JECS-orofasiyal-yarık; telomer; D-vitamini-epigenom; kortizol-nörogelişim; GDM-konjenital-anomali) — maternal-yaş × çocuk-BMI eş-serisi YOK | — | — | — | Europe PMC REST 2026-11-06 (hitCount=41) |
| Daraltma-C `"birth weight" AND (trend OR prevalence) AND (offspring obesity OR child BMI)` | — | 53 isabet; ilk 10 başlık okundu (MoBa-parental-BMI; GO MOMs; one-carbon-nutrient; geç-fertilite; GWG→yavru-ağırlık; bariatrik-cerrahi-LBW; toddler-danışmanlık; maternal-obezite→düşük-testosteron) — eklemli-seri YOK | — | — | — | Europe PMC REST 2026-11-06 (hitCount=53) |
| Daraltma-D `"maternal age" AND (trend) AND (obesity)` | — | 96 isabet; ilk 10 başlık okundu (hepsi maternal-komplikasyon/GDM/preeklampsi/sezaryen-trendleri; çocuk-BMI eş-ölçümü YOK) | — | — | — | Europe PMC REST 2026-11-06 (hitCount=96) |
| PubMed strict-alan çapraz-kontrol | — | `(birth weight OR macrosomia OR maternal age) AND (trend OR prevalence) AND (offspring obesity OR child BMI)` → **No results were found** (strict-alan, 2026-11-06 web-arayüzü) | — | — | — | PubMed webfetch 2026-11-06 |
| En yakın isabet-1 (kesit/kohort, seri DEĞİL) | — | Bond ve ark. PLoS Med 2026 (PMID 42335027, doğrulanmış; ppublish; geri çekilme bayrağı YOK; PMCID PMC13289933): MoBa prospektif kohort, parental-BMI → doğum-ağırlığı + 8-yaşa BMI/yeme-davranışı; SEM genetik-karıştırma bulgusu özet-düzeyinde. Zaman-serisi (≥2 popülasyon-yılı prevalans-eğrisi) DEĞİL → üçlüye giremez | — | — | — (özet-sayıları VERİ sayılmaz → TASLAK) | özet (Fig açılmadı → D4 tavan) |
| En yakın isabet-2 (öngörü, seri DEĞİL) | — | GO MOMs Study Group, Diabetes Care 2026 (PMID 42251767, doğrulanmış, PMC13594796): erken-gebelik glisemik-test → GDM + LGA öngörüsü. LGA-giriş-ucu; offspring-obezite eş-serisi YOK | — | — | — | özet (seri değil → elenir) |
| En yakın isabet-3 (toddler-kesit, seri DEĞİL) | — | Limauro ve ark. Ital J Pediatr 2024 (PMID 38872179, PMC11170809): standart-beslenme-danışmanlığı altında toddler OW/OB %28,1 vs olağan-bakım %36,9 (p=0,005); yüksek-doğum-ağırlığı tek-değişkenli NS (p=0,07). TEK zaman-kesiti, trend-serisi DEĞİL | — | — | — (özet-düzeyi → TASLAK) | özet (seri değil) |
| Tamamlayıcı web araması | — | Exa-kota dolu (402) nedeniyle websearch yapılamadı; yerine PubMed web-arayüzü (yukarıda, 0 sonuç) + Europe PMC webfetch-doğrulaması kullanıldı — MCAS×obezite-benzeri harici eş-seri web'de de YOK (bu sorgu-izine bağlı) | — | — | — | webfetch 2026-11-06 |
| PMID doğrulama | 1/1 çekirdek | 42335027 — Europe PMC EXT_ID ile doğrulandı; `pubType: research-article/Journal Article`, retraction/erratum bayrağı YOK | — | — | — | Europe PMC REST core 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (seri yok; oranlara CI hesaplanmadı — iddia üretilmiyor)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (doğum-ağırlığı×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Ayrı-kol K8'ler yalnızca ALEYHTE-VERİ tablosunda (önceki Fig-kayıtlarından alıntı, bu turda yeniden-digitize edilmedi → D4 tavan).
- **Doz–yanıt (K4):** uygulanmaz
- **Zaman seyri:** ≥2 zaman-noktalı doğum-ağırlığı/maternal-yaş × offspring-obezite/child-BMI eş-serisi 101+daraltmalar+PubMed taramasında YOK.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 (ana-sorgu ilk-25 başlık + 4 daraltma ilk-10'ları + PubMed strict; tam-metin madenciliği yalnızca PMC-varlık düzeyinde — başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

### ALEYHTE-VERİ (ayrı-kol Fig-düzeyi kanıtlar — bu kayıtta yeniden-digitize edilmedi, önceki VA-179 Fig-kayıtlarından alıntı; yeni iddia üretmez)

| # | Kaynak (önceki kayıt) | Bulgusu (Fig/Tab düzeyi alıntı) | Neden aleyhte (eklemli-seri iddiasına karşı) |
|---|---|---|---|
| 1 | Schellong ve ark. 2012, PMID 23082214 (`va179-dogum-u-egrisi.md` Fig2/Fig3/Tab1) | Yüksek-DA (>4000 g) OR 1,66 [1,55-1,77]; düzeltilmiş OR 1,96 [1,43-2,67]; düşük-DA OR 0,67 [0,59-0,76] koruyucu; meta-regresyon lineer-pozitif p<0,001; U YOK | Monotonik-sağ-kol maksimalizmi; trend-serisi DEĞİL, prospektif-tek-kohort DEĞİL → eklemli-seri yerine geçemez |
| 2 | Lowe ve ark. HAPO FUS 2019, PMID 30648193 (`va179-k5a-aleyhte-en-guclu-aday.md` Tab2/Tab3) | Kör-OGTT → 10-14-yaş adipozite: 1-saat glukoz OR 1,11-1,19, 2-saat 1,09-1,21 (Model-4, maternal-BMI-dahil); açlık-kolu NS'leşir; aracılık yenidoğan-adipozite %15-22 | Prediktör GLUKOZ, doğum-ağırlığı DEĞİL; mutlak-etki küçük; catch-up yok → DA-sürücüsüne sıçrayamaz |
| 3 | Yunanistan 1980-2023, PMID 42256826 (`va179-makrozomi-trend.md` #4) | Makrozomi %7,66 → %2,85 (−%63, AAPC −2,3); şiddetli 10,17→1,95/1000 (AAPC −3,9); dönem 44 yıl | Makrozomi DÜŞERKEN çocuk-obezitesi aynı dönemde YÜKSELDİ (ayrı-kol) → eklemli-sürücü anlatısına ters-yön; EKLEMLİ≠AYRI gereği elenir |
| 4 | ABD Natality 2004-2022, DOI:10.1055/a-2696-3320 (`va179-makrozomi-trend.md` #1) | Singleton n=72.879.544; ≥4000 g %8,85→%7,42 (AAPC −%0,89); dönem 19 yıl — TASLAK + K12f (Europe PMC-dışı özet) | TASLAK olduğu için sürücü-kanıtı olamaz; yön düşüş → obezite-artışıyla diverjans |
| 5 | He ve ark. NHANES 1999-2020, PMID 42175443 (`va179-2024-2026-guncelleme.md` tamamlayıcı-1) | HBW vs NBW: genel-obezite OR 2,629; santral-obezite OR 1,713/1,618; kesitsel n=6.867 | Kesitsel OR, dönem-trendi içermez → EKLEMLİ≠AYRI gereği elenir |
| 6 | Kore 1993-2010 + Japonya 1995-2020 (`va179-makrozomi-trend.md` #5/#6) | Kore HBWI %6,7→%3,5; Japonya %1,43→%0,88 (tüm milliyet-alt-gruplarında düşüş) | Aynı dönemde çocuk-obezitesi stabil/yükselen → ayrı-kol diverjansı; eklemli-birlikte-sonuç YOK |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, verilen üçlü-sorgu izinde kesintisiz (≥2 zaman-noktalı, aynı popülasyonda doğum-ağırlığı/maternal-yaş × offspring-obezite/child-BMI eş-ölçümü taşıyan) Fig/Tab-serisi YOK. 101 isabet + 4 daraltma (32/41/53/96) + PubMed strict-alan (0 sonuç) taramasında üçlüyü karşılayan aday bulunamadı. En yakın adaylar (MoBa-parental-BMI SEM, GO MOMs-LGA-öngörü, toddler-kesit) kohort/kesit/öngörü tasarımındadır, zaman-serisi değildir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "doğum-ağırlığı-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Ayrı-kol kanıtlar (yüksek-DA→obezite OR ~1,4-2,1; makrozomi-prevalans düşüşleri) eklemli-seri olarak OKUNAMAZ (EKLEMLİ≠AYRI). MoBa-SEM'deki genetik-karıştırma sinyali (%79/%94 özet-düzeyi) bu kayıtta Fig-açılmadığı için iddia değildir, yalnızca okuma-adayıdır.
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: kod-varlığı ≠ tanı-kararlılığı; sınıflama-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Bond ve ark. (özet): parent-child BMI ilişkisinin çoğunluğu genetik-karıştırmadır; intrauterin-nedensel etki güçlü değildir. GO MOMs (özet): erken-gebelik glisemik-test GDM + LGA öngörür. Limauro ve ark. (özet): standart-beslenme-danışmanlığı toddler OW/OB'yi düşürür; paternal OW/OB bağımsız-ilişkilidir.
- **Veriyle uyumlu mu:** değerlendirilemez (bu kayıt Fig-açmadı) · **Fark nerede:** özet-cümleleri VERİ sayılmaz; Fig/Tab-açılmadan uyum-hükmü kurulamaz (D4/E3 tavanı).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + PubMed strict-alan + PMC-varlık kontrolü; 101 isabetin tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Figürler yeniden-digitize edilmedi (D4 tavan); MarketScan-benzeri claims-tabanlı doğum-kayıt × çocuk-BMI eş-tabakası araması bu sorgu-izine sığmaz.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); oranlara CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama kaydının kendisi için fon beyanı yok; adayların fon beyanları Fig-açılmadığı için taşınmadı.
- **Tekrarlanabilirlik (K10):** sorgu dizesi (aynen) + tarih (2026-11-06) + hitCount'lar (101; 32/41/53/96; PubMed 0) + PMID-doğrulama (42335027 hit=1) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız "%X'e kadar" tipi eklemli-makrozomi-obezite popülasyon-atfı tahminlerine karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bond TA ve ark. PLoS Med 2026 (PMID 42335027, PMCID PMC13289933, açık-erişim) — parental-BMI × çocuk-BMI SEM Fig/Tab K8-çıkarımı için ADAY (bu turda figürler yeniden açılmadı); GO MOMs Diabetes Care 2026 (PMID 42251767, PMC13594796) — LGA-giriş-ucu adayı (eş-seri değil).
- **Açtığı veri açığı:** ICD/registry-tabanlı doğum-kayıt × çocuk-BMI/obezite eş-tabakalı ulusal-seri + maternal-yaş × çocuk-BMI eş-serisi YOK; bu açık kapatılmadan VA-179 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)
- **Arama-iz kaydı (dosyada):** ana-sorgu `TITLE_ABS:("birth weight" OR macrosomia OR "maternal age") AND TITLE_ABS:(trend OR prevalence) AND TITLE_ABS:(offspring obesity OR child BMI)` — Europe PMC REST `webservices/rest/search?query=...&format=json&pageSize=25&resultType=lite` 2026-11-06 `hitCount=101` (webfetch-bağımsız-doğrulamalı) + `resultType=core EXT_ID:42335027 hit=1` + daraltmalar A(32)/B(41)/C(53)/D(96) + PubMed strict-alan `No results were found`. Exa-websearch 2026-11-06 kota-dışı (402) → yerine PubMed-webfetch kullanıldı. Ledger/defter/Z-skoru/senteze dokunulmadı; chunk/INDEX/peer/trap dosyasına dokunulmadı.

(End of file — T421 VA-179 seri-avı, 2026-11-06)
