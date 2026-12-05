# ÇALIŞMA KAYDI — va185s-seri-avi (T433 GERÇEK VA-185: kesintisiz-BMR-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (BMR/REE/organ/FFM × trend/time-series × obezite/BMI/weight; beklenen iz: Speakman-DLW + Elia-organ + prospektif-RMR).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/INDEX/chunk/peer/trap'a dokunulmadı; H-kartı/omurga yeniden okunmadı.
> T426 va185-*.md kayıtları açılmadı, okunmadı, atıf yapılmadı (va185s prefix çakışmayı önler).

---

## KÜNYE
- **Başlık:** Kesintisiz BMR-obezite zaman-serisi var mı? (Europe PMC + PubMed-Eutils, 2026-11-06 damgalı; analit: BMR/REE/organ/FFM)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; retraction-izi `hitCount=0`, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (başlık/özet düzeyi); Fig/Tab açılmadı → bu kayıt **taslak-av, iddia üretmez**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T433 VA-185s altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık + hitCount düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok (bu turda kurulmadı) ; oran = kurulamaz
- **İlgili katman(lar):** L1 (insan kohort-avı) + L2 (maruziyet-trendi / biyomonitoring) — kesin katman eşleşmesini ana oturum yapar
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (tek-noktalı kesitler + derlemeler + hayvan/bitki çalışmaları + müdahale-kohortları insan-obezite-serisi SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (`resultType=lite`, 5 sayfa cursor-ile) + PubMed E-utilities esearch tamamlayıcı + 2 alt-sorgu (DLW-kolu, organ/FFM-kolu) + 1 retraction-izi; damga tarihi 2026-11-06
- **n:** ana-sorgu **101 isabet** (Europe PMC REST, lite, `hitCount=101`); 101/101 başlık tek-tek tarandı (25 + 25 + 25 + 25 + 1, cursor-ile)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana-sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(basal metabolic rate OR BMR OR "resting energy") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI OR weight)`
- **Kontrol grubu:** retraction taraması (`hitCount=0`) + PubMed E-utils serbest-metin (`count=584`) + alt-sorgular (DLW-özel 8 / organ-FFM 532-ilk-25)
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) BMR/REE (indirect-calorimetry veya DLW) veya organ-kütle/FFM-katsayılı REE + ≥2 zaman-noktalı seri + obezite/BMI/ağırlık eş-zamanlı ölçümü (aynı popülasyon, ulusal-kayıt/kohort/sentinel; ≥2 nokta Fig/Tab), (b) K8 (mutlak + baz + payda + dönem + n) Fig/Tab/tam-metin-gövdeden, (c) tek-noktalı kesit + derleme + hayvan/bitki + müdahale-kohortu + BMI-yalnızca-kovaryat seri SAYILMAZ; tekrarlı-REE + DXA/FFM prospektif-kohortu ayrı satırda izlenir
- **Ölçüm yöntemi:** başlık-özet taraması + Europe PMC doğrulaması + PubMed E-utils sayımı; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü YAPILMADI (D4/E3 tavanı)
- **Kayıt (registry) no ve protokol uyumu:** uygulanamaz

### Av-sorguları (verbatim, tekrar-üretilebilir)
- **Q0 (görev sorgusu):** `TITLE_ABS:(basal metabolic rate OR BMR OR "resting energy") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI OR weight)` → **`hitCount=101`** (`resultType=lite`, 5 sayfa: `*` → `AoIIP8csvig1MDYwNDQ1OQ==` → `AoIIPy75zygzMjYyNTcyMw==` → `AoIIPrxbPCgzMDY0MDcyNQ==` → `AoIIPaPwdigzNjY1NDkyMA==` → `AoIIPSKwLigzODY1NTA1OA==`, 101/101 başlık tarandı). URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(basal%20metabolic%20rate%20OR%20BMR%20OR%20%22resting%20energy%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=lite`
- **Q1 (DLW-kolu, beklenen Speakman-DLW izi):** `TITLE_ABS:("doubly labeled water" OR DLW) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=8`** (8/8 tarandı; popülasyon BMR-serisi YOK; liste: sigara-TEE, vahşi-avcılık-enerji, Ebbeling-düşük-karbonhidrat-RCT, uyku-enerji, çocuk-enerji-alımı)
- **Q2 (organ/FFM-kolu, beklenen Elia-organ + prospektif-RMR izi):** `TITLE_ABS:("organ mass" OR "fat-free mass" OR FFM) AND TITLE_ABS:(resting OR basal) AND TITLE_ABS:(obesity)` → **`hitCount=532`** (ilk-25 tarandı; ulusal kesintisiz eş-seri YOK; en yakınlar müdahale/prospektif-kohortlar: Thivel-adölesan-adaptif-termogenez, Popp-sleeve-REE-adaptasyon, POWELL-2-10-ay-REE, Filippi-Arriaga-semaglutid-boyuna, Kanaan-FFM-REE-adaptasyon, Mazzola-FFM-katsayısı — tümü TASLAK-başlık)
- **Retraction-iz:** `TITLE_ABS:(basal metabolic rate OR BMR) AND PUB_TYPE:(Retraction)` → **`hitCount=0`**
- **PubMed serbest-metin tamamlayıcı:** `(basal metabolic rate OR BMR OR "resting energy") AND (trend OR "time series") AND (obesity OR BMI OR weight)` → **E-utils `count=584`** (2026-11-06, `retmax=0`); fark (584 vs 101) serbest-metin vs TITLE_ABS indeks-kapsam-farkıdır
- **Web kanalı:** denendi 2026-11-06 (1 sorgu: `basal metabolic rate BMR resting energy expenditure trend time series obesity BMI 2025 2026`) → sağlayıcı kotası (`402 Exa free allowance exhausted`) → web-tamamlayıcı **yapılamadı**, başarısızlık kayıtlı. Av Europe-PMC-birincil + PubMed-Eutils-ikamelidir.
- **Limit:** Başlık/özet düzeyi; tam-metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 101 kayıt (2026-11-06 Europe PMC REST, lite, `hitCount=101`) — 101/101 başlık okundu (s.1: 1-25, s.2: 26-50, s.3: 51-75, s.4: 76-100, s.5: 101), üç-kavramı Fig/Tab düzeyinde birlikte taşıyan eklemli seri YOK | — | — | — | Europe PMC REST (hitCount=101, cursor `*` → `AoIIP8csvig1MDYwNDQ1OQ==` → `AoIIPy75zygzMjYyNTcyMw==` → `AoIIPrxbPCgzMDY0MDcyNQ==` → `AoIIPaPwdigzNjY1NDkyMA==` → `AoIIPSKwLigzODY1NTA1OA==`) |
| Uygun BMR/REE-obezite/BMI eş-zaman-serisi (≥2 nokta + eş-ölçüm) | beklenen ≥1 | 0 (sıfır) | — | — | — | bu kayıt (tarama) |
| En yakın Q0-içi adaylar [TASLAK — kapalı, Fig açılmadı] | — | Luo-2026 Front Med (PMID 40959437, açık, `hasSuppl:N`): BMR × MASLD 5-yıllık-boyuna-kohort, obez-olmayan-Çin-kohortu; BMR risk-faktörü-kohortu, popülasyon-BMR-trend serisi DEĞİL. Zhuang-2026 Front Nutr (PMID 42769990, açık, `hasSuppl:Y`): 1-aylık-5:2-fasting fizyolojik-parametre-trendi, Çin-erişkin-gözlemsel; müdahale-penceresi, ulusal-seri DEĞİL. Lloret-Linares-2013 Int J Obes (PMID 23318724, kapalı): PWS/hipotalamik-lezyon vs primer-obezite BMR-karşılaştırması, tek-nokta-kesit | — | — | — | Q0 lite başlık (Fig/Tab açılmadı → TASLAK, hükme girmez) |
| Aday-4: tarihsel BMR-kohortları [TASLAK] | — | Hayter-Henry-1993 (PMID 8269887, kapalı): tropikal-ılıman-göç BMR-boyuna + derleme; göç-kohortu, obezite-eş-serisi DEĞİL. Shah-1988 (PMID 3181107, kapalı): post-obez vs zayıf-kadın termogenez/BMR; tek-nokta-karşılaştırma. Lissner-1990 (PMID 2361814, kapalı): erkek-ağırlık-değişkenliği × metabolik-hız; ağırlık-değişkenlik-kohortu, BMR-trend-serisi DEĞİL | — | — | — | Q0 s.3-s.4 lite başlık (TASLAK) |
| Q1 DLW-kolu (8/8) [TASLAK] | — | Gonseth-2014 Nutr Metab (PMID 25309614, açık): sigara × toplam-enerji-harcaması çok-ülkeli; DLW-kesiti, trend DEĞİL. Coker-2018 Physiol Rep (PMID 30430767, açık): Alaska-vahşi-avcılık enerji-gereksinimi; saha-kohortu, obezite-serisi DEĞİL. Ebbeling-2018 BMJ (PMID 30429127, açık, `hasSuppl:Y`): düşük-karbonhidrat × kilo-koruma-enerji-harcaması RCT; müdahale-RCT'si, popülasyon-serisi DEĞİL. Patterson-2014 J Nutr (PMID 24523490): kısa-uyku × enerji-alımı/harcaması; kesit. Alessa-2017 MSSE, McGloin-2002, Salbe-1997, Millward-2013-derleme: kesit/derleme | — | — | — | Q1 lite 2026-11-06 (Fig açılmadı) |
| Q2 organ/FFM-kolu ilk-25 [TASLAK — müdahale/prospektif, seri DEĞİL] | — | Mazzola-2026 Nutr Metab Cardiovasc Dis (PMID 42760236, kapalı): obez-yatan-hastada FFM-metabolik-katsayı boyuna-validasyonu. Kanaan-2026 Int J Obes (PMID 42527624, kapalı): kilo-kaybında FFM-artışı vs REE-adaptasyonu, rekreatif-sporcu. Thivel-2026 Br J Nutr (PMID 41365814, kapalı): kilo-kaybı/geri-alımında adaptif-termogenez, ağır-obez-ergen (ilk-kanıt). Popp-2026 Obes Surg (PMID 41912835, kapalı): sleeve-sonrası REE + metabolik-adaptasyon, Hispanik-erişkin. Siroux/POWELL-2-2026 Clin Nutr ESPEN (PMID 42409173, kapalı): 10-ay-multidisipliner kilo-kaybında dinlenim-enerji-adaptasyonları, obez-ergen. Filippi-Arriaga-2026 Obes Facts (PMID 42640861, açık, `hasSuppl:Y`): semaglutidde vücut-kompozisyonu + adaptif-termogenez + kas-gücü boyuna. Schiavo-2025 Nutrients (PMID 40218974, açık): tirzepatid + keto-vs-düşük-kalori FFM/RMR-koruma | — | — | — | Q2 lite ilk-25 2026-11-06 (Fig/Tab açılmadı → TASLAK) |
| Derlemeler (seri DEĞİL) | — | Schutz-1995 Metabolism (makro-besin/enerji-dengesi derlemesi). Dufour-2008 Am J Hum Biol (çiftçi-enerji-harcaması derlemesi). Millward-2013 Nutr Res Rev (enerji-dengesi-obezite gluttony/sloth derlemesi). Wang-2011 Int J Body Compos Res (PMID 25309131, açık): kütle-özgül-BMR mekanistik-modeli (Elia-tarzı organ-modeli AİLESİ, seri DEĞİL) | — | — | — | başlık (derleme/model; birincil seri değil) |
| Hayvan/bitki/vekil (seri DEĞİL) | — | Deve-buzağı-bazal-rasyon (PMID 39871270), bıldırcın/broyler-enerji (PMID 42119408, 39721274), inek-PUFA (PMID 26651949), kedi-ağırlık-kayıp-metabolik-hız (PMID 9557799), alabalık-bakır (AGR), domuz-buğday-enerjisi (PMID 27554360) — `basal ration`/`basal diet` BMR-kısaltma-gürültüsü + tür-dışı | — | — | — | başlık (AYRI) |
| DLW-özel alt-sorgu | — | `TITLE_ABS:("doubly labeled water" OR DLW) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=8`** (8/8 tarandı). Eklemli DLW-popülasyon-serisi YOK | — | — | — | Europe PMC REST lite 2026-11-06 |
| Organ/FFM alt-sorgu | — | `TITLE_ABS:("organ mass" OR "fat-free mass" OR FFM) AND TITLE_ABS:(resting OR basal) AND TITLE_ABS:(obesity)` → **`hitCount=532`** (ilk-25 tarandı, kuyruk kaçmış olabilir). Eklemli ulusal/kayıt eş-serisi YOK; en yakınlar müdahale/prospektif-kohort | — | — | — | Europe PMC REST lite 2026-11-06 |
| PubMed serbest-metin tamamlayıcı | — | `(basal metabolic rate OR BMR OR "resting energy") AND (trend OR "time series") AND (obesity OR BMI OR weight)` → **E-utils `count=584`** (2026-11-06, `retmax=0`). En-yeni-10 açılmadı (E-utils-sayım-izi); Europe-PMC-TITLE_ABS 101 ile fark indeks-kapsam-farkıdır. Eklemli seri web'de de YOK (web-kota-başarısızlığı notuyla) | — | — | — | NCBI E-utils esearch 2026-11-06 |
| Retraction-izi | 0 geri çekme | `TITLE_ABS:(basal metabolic rate OR BMR) AND PUB_TYPE:(Retraction)` → **`hitCount=0`** | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanamaz (ortak seri yok; seri-1 oranlarına CI hesaplanmadı — iddia üretilmiyor)
- **Baz değer ve mutlak ölçek (K8):** Ortak (BMR×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). BMR-tekil K8 bu turda kurulmadı (matriks+yöntem+dönem+n dörtlüsü Fig'den çıkarılmadı). Obezite-tekil K8 bu kayda taşınmadı (önceki-tur Fig-alıntısı bu turda yeniden-iddia yazılmadı → D4 tavanı).
- **Doz–yanıt (K4):** uygulanmaz (eklemli seri yok). NOT: kohort-başlıklarındaki REE-adaptasyon beyanları doz-yanıt DEĞİLDİR (müdahale-kohortu, kapalı, TASLAK).
- **Zaman seyri:** ≥2 zaman-noktalı BMR/REE-organ/FFM-obezite/BMI eş-serisi 101 + Q1-8 + Q2-532(ilk-25) + PubMed-584 taramasında YOK. En yakın zaman-izi: Luo-5-yıllık-BMR-kohortu (tek-analit-kohort, popülasyon-serisi DEĞİL) + Zhuang-1-aylık-fasting-trendi (müdahale-penceresi) + Thivel/Popp/Siroux/Filippi-prospektif-REE-adaptasyonları (müdahale-kohortları, ulusal-seri DEĞİL).
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 ana-sorgu (101/101 başlık) + Q1 %100 (8/8) + Q2 ilk-25/532 + retraction-izi + E-utils-sayımı; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir
- **Raporlanan ama tabloda olmayan / yalnızca özet-düzeyinde kalan iz (K1 gereği tablo-dışı, hükümsüz):** Q2-başlıklarındaki "FFM-artışı-beklenenden-fazla-REE-düşüşünü-önlemez" (Kanaan-2026), "ergen-ağır-obezitede adaptif-termogenez-ilk-kanıt" (Thivel-2026), "sleeve-sonrası-REE-adaptasyonu" (Popp-2026), "10-ayda-dinlenim-enerji-adaptasyonları" (POWELL-2), "semaglutidde-boyuna-adaptif-termogenez" (Filippi-Arriaga-2026), "BMR-bağımsız-MASLD-riski" (Luo-2026) beyanları — tümü başlık/özet-izidir; Fig-doğrulanmadan etki-kanıtı sayılmaz. Fig-çıkarımı yapacak kişi tam-metin Tab/Fig'den N, bazal BMR/REE, Δkcal/gün, FFM/organ-kütle, izlem-süresi, ayar-kümesini çıksın.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) BMR/REE-organ/FFM-obezite/BMI eş-serisi YOK. En yakın kayıtlar gerçek eş-seri değildir: Luo-2026 5-yıllık BMR-kohortu tek-analit risk-kohortudur (popülasyon-BMR-trendi DEĞİL); Zhuang-2026 1-aylık fasting-trendi müdahale-penceresidir (ulusal-seri DEĞİL); Thivel/Popp/Siroux/Filippi/Kanaan/Mazzola/Schiavo Q2-kohortları prospektif/müdahale-kohortlarıdır (ulusal-kayıt/sentinel eş-serisi DEĞİL); Q1-DLW kolu 8 kayıtta DLW-trend-obezite serisi taşımaz; Wang-2011 kütle-özgül-BMR modeli mekanistik-modeldir (seri DEĞİL).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "BMR-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Q2'deki REE-adaptasyon başlıkları popülasyon-etki-kanıtı olarak OKUNAMAZ (müdahale-kohortu, kapalı, TASLAK). Luo'daki BMR-risk başlığı popülasyon-BMR-trendi olarak OKUNAMAZ (tek-kohort, TASLAK). Q0 `hitCount=101` / Q2 `532` / PubMed `584` "kilo-sinyali" DEĞİLDİR (çoğu kesit/derleme/hayvan/bitki/müdahale + başlık-dışı BMR-geçişi taşır).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: obezite → FFM/organ-kütle-artışı → mutlak-REE-artışı + kilo-kaybı → adaptif-termogenez + yaş/cinsiyet/FFM-karışması yönü bulandırır; veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Luo ve ark.: BMR'nin non-obezde MASLD-bağımsız-riski iddiası (kohort-başlığı; TASLAK). Thivel ve ark.: ergen-ağır-obezitede adaptif-termogenez-ilk-kanıt iddiası (kohort-başlığı; TASLAK). Popp ve ark.: sleeve-sonrası-REE-adaptasyonu iddiası (kohort-başlığı; TASLAK). Siroux ve ark. (POWELL-2): 10-ayda-dinlenim-adaptasyonları iddiası (kohort-başlığı; TASLAK). Ebbeling ve ark.: düşük-karbonhidrat × kilo-koruma-enerji iddiası (RCT-başlığı; TASLAK). Wang ve ark.: kütle-özgül-BMR-modeli iddiası (model-başlığı; TASLAK).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** her başlık kendi-kohortunda tutarlı olabilir ancak eş-seri kolu taşımadığı için eklemli-ölçekte okunamaz. Tüm iddialar kapalı/baŞlık-metindir (Fig-görülmedi) ve bu kayıtta hükme girmez; yazar-iddiaları doğrulanmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Aleyhte-veri (dolu — makası/iddiaları zayıflatan her satır):**
  1. Atanmış-dize gürültüsü: `hitCount=101` kanıt-sayısı DEĞİLDİR; ilk-101'in çoğu veteriner/bitki/preprint/kesit/derleme + `basal ration/basal diet` kısaltma-gürültüsü + özet-dışı BMR-geçişi taşır; `TITLE_ABS` tam-metindeki serileri kaçırır; PubMed-serbest-metin 584 ile Europe-PMC-TITLE_ABS 101 farkı indeks-kapsam-farkıdır.
  2. DLW-kolu-null (TASLAK-liste): 8/8'de DLW-trend-obezite serisi YOK; en yakınlar sigara-TEE-kesiti + avcılık-saha-kohortu + Ebbeling-RCT + uyku-kesiti; beklenen Speakman-DLW-kırılma-beklentisini zayıflatır (havuz/derleme-var, seri-YOK).
  3. Organ/FFM-kolu-tavanı (TASLAK-başlık): 532'lik havuzun ilk-25'i müdahale/prospektif-kohorttur (Thivel/Popp/Siroux/Filippi/Kanaan/Mazzola/Schiavo); ulusal-kayıt/sentinel eş-serisi DEĞİL; beklenen Elia-organ-kırılma-beklentisini zayıflatır (kohort-var, seri-YOK).
  4. Prospektif-RMR-tavanı (TASLAK-başlık): adaptif-termogenez/REE-adaptasyon beyanları kilo-kaybı-sonrası-özel-kohortlardır (ergen, sleeve, semaglutid, sporcu); popülasyon-obezite-serisi yerine konamaz; ters-yön-kanıtı DEĞİL, eş-seri-YOK-kanıtıdır.
  5. Luo-tavanı (TASLAK): BMR × MASLD 5-yıllık-kohort non-obez-Çin-kohortudur; obezite-eş-trendi taşımaz; nedensel-okunamaz.
  6. Zhuang-tavanı (TASLAK): 1-aylık-5:2-fasting fizyolojik-trendi müdahale-penceresidir; kesintisiz-popülasyon-serisi DEĞİL.
  7. Kesit-tavanı: Lloret-Linares-PWS, Shah-post-obez, Lissner-ağırlık-değişkenliği, Patterson-uyku hepsi tek-nokta/tek-kohorttur; trend-kanıtı DEĞİLDİR.
  8. Model/derleme-tavanı: Wang-2011-mekanistik-model + Schutz/Dufour/Millward-derlemeleri trend taşımaz; atıf-sayıları kanıt-ağırlığı DEĞİLDİR.
  9. Matriks/yöntem-tavanı: indirect-calorimetry vs DLW vs BIA-FFM-katsayısı bir-arada-okunamaz; FFM-katsayı-validasyonu (Mazzola) yöntem-çalışmasıdır; yıkama/terleme yok ama yaş/cinsiyet/FFM-tabakalanması Fig-açılmadan taşınmaz.
  10. Hayvan/bitki-tavanı: deve-buzağı/broyler/inek/kedi/alabalık/domuz çalışmaları insan-serisi yerine konamaz.
  11. Q2-kuyruk-riski: 532'nin 507'si taranmadı (ilk-25/532); başlığında sinyal taşımayan organ/FFM-eş-serisi kaçmış olabilir.
  12. Önceki-tur-makas notu (hükme girmez): BMR-azalırken-obezite-artar türü ekolojik-makas bu turda kurulmadı (çift-seri YOK); tek-kol-trendler eklemli-kanıt DEĞİL.
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + PubMed E-utils + 2 alt-sorgu; tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Q2-532'nin kuyruğu taranmadı; websearch-API 402 nedeniyle genel-web tamamlayıcı yapılamadı (PubMed-E-utils ikamesi kullanıldı).
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); seri-1 oranlarına CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (tarama kaydı; Fig-açılmadan taşınmadı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + `hitCount`lar (101 / 8 / 532) + sayfa-2/3/4/5 cursor-izleri + 1 retraction-izi (`hitCount=0`) + E-utils-sayımı (`count=584`) + web-402-izi bu kayıttadır; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).
- **Omurga kilidi:** H-kartı/iddia-defteri/ledger/Z/sentez/INDEX/chunk yeniden okunmadı/yazılmadı; önceki-tur Fig-sayıları bu turda yeniden-iddia olarak yazılmadı; T426 va185-*.md açılmadı/okunmadı/atıf yapılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız popülasyon-BMR-trend tahminlerine karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Luo J ve ark. Front Med 2025 (PMID 40959437, PMCID PMC12434760 — 5-yıllık-BMR-kohort Tab/Fig-doğrulaması için ADAY, kohort); Zhuang Y ve ark. Front Nutr 2026 (PMID 42769990, PMCID PMC13330151 + suppl — 1-aylık-fasting-trend Tab için ADAY, müdahale-penceresi); Thivel D ve ark. Br J Nutr 2026 (PMID 41365814 — adaptif-termogenez Tab/Fig için ADAY, ergen-kohort); Popp CJ ve ark. Obes Surg 2026 (PMID 41912835 — sleeve-REE-adaptasyon Tab için ADAY); Siroux J ve ark. Clin Nutr ESPEN 2026 POWELL-2 (PMID 42409173 — 10-ay-REE-adaptasyon Tab için ADAY); Filippi-Arriaga F ve ark. Obes Facts 2026 (PMID 42640861, PMCID PMC13623382 + suppl — semaglutid-boyuna Tab için ADAY); Ebbeling CB ve ark. BMJ 2018 (PMID 30429127, PMCID PMC6233655 + suppl — düşük-karb-enerji-RCT Tab için ADAY, RCT); Wang Z ve ark. Int J Body Compos Res 2011 (PMID 25309131, PMCID PMC4192648 — kütle-özgül-BMR-model Tab için ADAY, model).
- **Açtığı veri açığı:** BMR/REE (yöntem+dönem+n dörtlülü) + organ-kütle/FFM-katsayısı + obezite/BMI eş-ölçümlü, ≥2 zaman-noktalı, ulusal/kohort/sentinel eş-seri YOK; tekrarlı-REE + DXA/FFM prospektif-kohortu ayrıca müdahale-dışı-popülasyonda YOK; bu açık kapatılmadan VA-185 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

- **Birim:** tarama kaydı (Fig-doğrulanmadı → TASLAK; önceki-tur alıntısı yok, D4 tavanı) · **Evren:** Europe PMC atanmış-dize 101 (101/101 başlık tarandı, 5 sayfa) + alt-sorgular (DLW-özel 8/8 + organ-FFM ilk-25/532) + PubMed-E-utils 584 (sayım-izi) + 1 retraction-izi · **Dönüm:** eklemli-seri YOK (D4/E3 tavanı, abstract-hüküm YOK)
- **Arama damgası:** TEK atanmış-sorgu (yukarıda verbatim) + s.2/s.3/s.4/s.5 cursor-izleri + 2 alt-sorgu + 1 retraction-izi (`hitCount=0`) + E-utils-sayımı (`count=584`) + web-402-izi, 2026-11-06
- **Arama kaydı dosyada:** KÜNYE + TASARIM + VERİ (hitCount/cursor/URL-iz/E-utils-sayımı) + web-402-izi bu dosyadadır; harici ledger/Z/sentez/INDEX'e yazılmadı

[Europe PMC tekrar-üretim URL'si (sayfa-1)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(basal%20metabolic%20rate%20OR%20BMR%20OR%20%22resting%20energy%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=lite)
