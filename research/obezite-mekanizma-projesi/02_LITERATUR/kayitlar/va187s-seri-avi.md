# ÇALIŞMA KAYDI — va187s-seri-avi (T435 GERÇEK VA-187: kesintisiz-tahıl-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (rafine-tahıl/glisemik/tam-tahıl × trend/cohort × obezite/BMI/weight; analit: GI/GL/tam-tahıl).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/INDEX/chunk/peer/trap'a dokunulmadı; H-kartı/omurga yeniden okunmadı.
> T435 va187-*.md kayıtları açılmadı, okunmadı, atıf yapılmadı (va187s prefix çakışmayı önler; görev-etiketindeki iz-cümlesi doğrulanmadı, sayı taşınmadı).

---

## KÜNYE
- **Başlık:** Kesintisiz tahıl-obezite zaman-serisi var mı? (Europe PMC + web-denemesi, 2026-11-06 damgalı; analit: GI/GL/tam-tahıl)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik 3 PMID Europe PMC EXT_ID-core ile doğrulandı, geri çekilme izi `hitCount=0`)
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (50/50 başlık) + 3 kritik PMID'de `core` başlık/özet düzeyi; Fig/Tab açılmadı → bu kayıt **taslak-av, iddia üretmez**
- **Supplement okundu mu:** hayır (açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T435 VA-187s altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar başlık/özet + hitCount düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok (bu turda kurulmadı) ; oran = kurulamaz
- **İlgili katman(lar):** L2 (maruziyet-trendi / tahıl-kalite izi) + L1 (insan kohort-avı) — kesin katman eşleşmesini ana oturum yapar
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (tek-noktalı kesitler + derlemeler + hayvan + tek-kohort-ağırlık-değişimi insan-popülasyon-serisi SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (`resultType=lite`, 2 sayfa cursor-ile) + 3 kritik PMID'de `core` doğrulama + PubMed E-utilities esearch tamamlayıcı-sayım + web-denemesi; damga tarihi 2026-11-06
- **n:** ana sorgu **50 isabet** (Europe PMC REST, lite, `hitCount=50`); 50/50 başlık tek-tek tarandı (25 + 25, cursor-ile)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(refined grain OR glycemic OR whole grain) AND TITLE_ABS:(trend OR cohort) AND TITLE_ABS:(obesity OR BMI OR weight)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID-core: 40445392 Revheim-2025, 34255848 Sawicki-2021-Framingham, 33978192 Lim-2021-Singapur) + retraction taraması (`hitCount=0`) + PubMed E-utils serbest-metin sayımı (`count=4474`) + web-denemesi (kota-başarısızlığı)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) rafine-tahıl/glisemik (GI/GL/glisemik-indeks-yük) veya tam-tahıl maruziyeti + trend/zaman-serisi + obezite/BMI/ağırlık eş-zamanlı ölçümü (aynı popülasyon, ulusal-kayıt/kohort/sentinel/claims; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda + dönem + n) Fig/Tab/tam-metin-gövdeden, (c) tek-noktalı kesit + derleme/meta-özet + hayvan + tek-kohort-içi-ağırlık-değişimi + sonlanımı-diyabet/KV/kanser/uyku olan kayıtlar eklemli-seri SAYILMAZ; tekrarlı-tahıl-kalitesi + DXA/kilo kohortu ayrı satırda izlenir
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü (yalnızca 3 açık/çekirdek özette) + PMID Europe PMC doğrulaması + PubMed E-utils sayımı; Fig/Tab dörtlü (maruziyet+yöntem+dönem+n) kontrolü YAPILMADI (D4/E3 tavanı)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Av-sorguları (verbatim, tekrar-üretilebilir)
- **Q0 (görev sorgusu):** `TITLE_ABS:(refined grain OR glycemic OR whole grain) AND TITLE_ABS:(trend OR cohort) AND TITLE_ABS:(obesity OR BMI OR weight)` → **`hitCount=50`** (`resultType=lite`, 2 sayfa: `*` → `AoIIP9oPRCg0NzQzOTQ3Nw==` → `AoIIPtVQmygxMzkxNTM5OQ==`, 50/50 başlık tarandı). URL-sayfa-1: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(refined%20grain%20OR%20glycemic%20OR%20whole%20grain)%20AND%20TITLE_ABS:(trend%20OR%20cohort)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=lite`
- **PMID doğrulama (tekil `EXT_ID`, core):** 40445392 ✓ / 34255848 ✓ / 33978192 ✓ (3/3 bulundu; `inEPMC:Y`, açık/kapalı karışık, suppl-durumu taşınmadı)
- **Retraction-iz:** `EXT_ID:40445392 OR EXT_ID:34255848 OR EXT_ID:33978192 OR EXT_ID:30638909 OR EXT_ID:30947337 AND PUB_TYPE:"Retraction"` → **`hitCount=0`**
- **PubMed serbest-metin tamamlayıcı (E-utils):** `("refined grain" OR glycemic OR "whole grain") AND (trend OR cohort) AND (obesity OR BMI OR weight)` → **E-utils `count=4474`** (2026-11-06, `retmax=0`); fark (4474 vs 50) serbest-metin vs TITLE_ABS indeks-kapsam-farkıdır
- **Web kanalı:** denendi 2026-11-06 (1 sorgu: `refined grain glycemic whole grain trend cohort obesity BMI weight 2026`) → sağlayıcı kotası (`402 Exa free allowance exhausted`) → web-tamamlayıcı **yapılamadı**, başarısızlık kayıtlı. Av Europe-PMC-birincil + PubMed-Eutils-ikamelidir.
- **Limit:** Başlık/özet düzeyi; tam-metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 50 kayıt (2026-11-06 Europe PMC REST, lite, `hitCount=50`) — 50/50 başlık okundu (s.1: 1-25, s.2: 26-50), üç-kavramı Fig/Tab düzeyinde birlikte taşıyan eklemli seri YOK | — | — | — | Europe PMC REST (hitCount=50, cursor `*` → `AoIIP9oPRCg0NzQzOTQ3Nw==` → `AoIIPtVQmygxMzkxNTM5OQ==`) |
| Uygun tahıl-obezite/BMI zaman-serisi (≥2 nokta + eş-ölçüm) | beklenen ≥1 | 0 (sıfır) | — | — | — | bu kayıt (tarama) |
| En yakın aday-1: Revheim-ekmek/tam-tahıl kilo-değişimi [TASLAK — kapalı-derinlik, Fig açılmadı] | — | Revheim ve ark. Eur J Nutr 2025;64:197 (PMID 40445392, doğrulanmış; PMCID PMC12125146 açık, citedBy 4, `hasSuppl:Y` açılmadı). Hordaland 2.-3. dalga n=1764, ~47 yaş-baz, 20-yıl izlem. Özet-iz: toplam-ekmek-ilişkisiz; beyaz-ekmek × kilo-alımı pozitif-yön; tam-tahıl × daha-az-alım ters-yön; plazma-alkilresorsinol × daha-az-alım ters-yön (sayılar özet-izdir, Fig-doğrulanmadı) | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK, hükme girmez) |
| En yakın aday-2: Sawicki-Framingham tam/rafine-tahıl kardiyometabolik [TASLAK — Fig açılmadı] | — | Sawicki ve ark. J Nutr 2021;151:2790-2799 (PMID 34255848, doğrulanmış; PMCID PMC8417925 açık, citedBy 37, `hasSuppl:Y` açılmadı). Framingham-Offspring n=3121, ~55 yaş-baz, medyan 18-yıl, ~4-yıl-aralıklı tekrar-ölçüm. Özet-iz: yüksek-tam-tahıl × daha-küçük-bel/artış + daha-küçük-glukoz/SKB-artışı; yüksek-rafine × daha-büyük-bel-artışı (sayılar özet-izdir, Fig-doğrulanmadı). Tek-kohort-uzunlamasına; ulusal-eklemli-seri DEĞİL | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK) |
| En yakın aday-3: Lim-Singapur rafine-pirinç kilo-değişimi [TASLAK — kapalı, Fig açılmadı] | — | Lim ve ark. J Nutr 2021;151:2372-2382 (PMID 33978192, doğrulanmış; kapalı, citedBy 12). Singapur-Multi-Etnik-Kohort n=3064, 21-65 yaş, ortalama 6,0-yıl izlem. Özet-iz: beyaz-pirinç-artışı × kilo-alımı; 1-porsiyon-beyaz-pirinç→tam-tahıl-ikamesi × daha-az-alım (sayılar özet-izdir, Fig-doğrulanmadı). Tek-kohort-uzunlamasına; ulusal-eklemli-seri DEĞİL | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK) |
| Aday-4: karbonhidrat-kalitesi SRMA [TASLAK — kapalı, başlık] | — | Reynolds ve ark. Lancet 2019;393:434-445 (PMID 30638909, doğrulanmış zincirde; kapalı, citedBy >1000-başlık-düzeyi). "Carbohydrate quality and human health: a series of systematic reviews and meta-analyses" — derleme-serisi; popülasyon-zaman-serisi DEĞİL | — | — | — | başlık (derleme; birincil seri değil) |
| Aday-5: rafine-tahıl-şüpheci perspektif [TASLAK — başlık] | — | Gaesser Adv Nutr 2019;10:361-371 (PMID 30947337): "Refined Grains and Health: Genuine Risk, or Guilt by Association?" — perspektif/derleme; seri DEĞİL | — | — | — | başlık (görüş; birincil seri değil) |
| Aday-6: ekmek-kilo derlemesi [TASLAK — başlık] | — | Bautista-Castaño & Serra-Majem Nutr Rev 2012;70:218-233 (PMID 22458695): ekmek × kilo/santral-yağ epidemiyoloji-derlemesi; seri DEĞİL | — | — | — | başlık (derleme) |
| Kohort-ağırlık-uzunlamasına kümesi (eklemli-seri DEĞİL) [TASLAK] | — | Liu ve ark. Am J Clin Nutr 2003 (PMID 14594777, lif/tahıl × kilo-değişimi, NHS-kadın); Koh-Banerjee ve ark. 2004 (PMID 15531671, tam-tahıl/kepek/lif × 8-y-kilo-alımı, erkek); Bazzano ve ark. 2005 (PMID 16339127, tam/rafine-kahvaltılık-tahıl × kilo-alımı, erkek); McKeown ve ark. 2009 (PMID 19726588, tam-tahıl/lif × abdominal-yağlanma, yaşlı); Zhu ve ark. 2017 (PMID 28592607, gebelik-rafine-tahıl × 7-yaş-büyüme); Chen ve ark. 2025 CHILD-kohort (PMID 40530484); Tester ve ark. 2020 NHANES-ergen (PMID 33092687, kesit-ağırlıklı). Hepsi tek-kohort/kesit; ulusal-tahıl-trendi × obezite-trendi eş-serisi DEĞİL | — | — | — | başlık/lite (kohort/kesit; üçlüye giremez) |
| Sonlanımı-obezite-dışı kümeler (üçlüye giremez) [TASLAK] | — | Parker-2013 WHI-tam-tahıl × diyabet; Lee-2019 Kore × diyabet; Priebe-2008 Cochrane × diyabet; Kochar-2007 × diyabet; Shirani-2023 × inme; Ahmadijoo-2023 × KV-risk; Giovannini-2024 × arteriyel-sertlik; Kechribari-2022 × apne-indeksi; Mousavi-2022 × glioma; Brown-2018 × kolon-kanser; Daniel-2013 × renal-kanser; Zhang-2026 × bel-ağrısı-YBK; Sualeheen-2024 × kardiyometabolik-forensik; Tranidou-2025 × LGA; Smith-2021 × diyet-kalitesi; Sun-2022 × gebelik-mikrobiyom-RCT; Newby-2007 × kronik-hastalık-risk-faktörleri; Esmaillzadeh-2005 × metabolik-sendrom; Wang-2023 Tibet × metabolik-sendrom; Egeberg-2009 Danimarka × yaşam-tarzı-kesiti; Sherafat-2010 Tahran × obezite-indeks-değişimi (tek-kohort, eklemli-seri DEĞİL) | — | — | — | başlık/lite (sonlanım veya tasarım eler) |
| Gürültü/özet-kayıtlar (seri DEĞİL) | — | Yehia-2023 dallı-zincir-YA derlemesi; Holmboe-Ottesen-2012 göç-derlemesi; Ströhle-2007 derleme; Hu-2002/Jiang-2002/Zhang-2006/Schulze-2005 derlemeler; Bhutanese-2021 + CPS-3-COVID-2021 kongre-özetleri; Sawicki-2019 CDN-özeti (abdominal-obezite-önizlemesi, özet). Hiçbiri ≥2-noktalı eklemli Fig-serisi taşımaz | — | — | — | başlık (derleme/özet) |
| PubMed serbest-metin tamamlayıcı | — | `("refined grain" OR glycemic OR "whole grain") AND (trend OR cohort) AND (obesity OR BMI OR weight)` → **E-utils `count=4474`** (2026-11-06, `retmax=0`). En-yeni-10 açılmadı (sayım-izi); Europe-PMC-TITLE_ABS 50 ile fark indeks-kapsam-farkıdır | — | — | — | NCBI E-utils esearch 2026-11-06 |
| PMID doğrulama | 3/3 bulundu | 40445392, 34255848, 33978192 — Europe PMC EXT_ID-core ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (retraction-taraması `hitCount=0`) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanamaz (ortak seri yok; aday-özet sayılarına SD/SE/CI taşınmadı — iddia üretilmiyor)
- **Baz değer ve mutlak ölçek (K8):** Ortak (tahıl-kalitesi×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Kohort-tekil K8 bu turda kurulmadı (maruziyet-dönemi + n + baz-kilo/BMI + Δkg/ΔBMI dörtlüsü Fig'den çıkarılmadı). Obezite-tekil K8 bu kayda taşınmadı (önceki-tur Fig-alıntısı bu turda yeniden-iddia yazılmadı → D4 tavanı).
- **Doz–yanıt (K4):** uygulanamaz (eklemli seri yok). NOT: aday-özetlerdeki "beyaz-ekmek × +kg/g/gün" / "tam-tahıl × −kg/g/gün" / "bel-artış-farkı" beyanları doz-yanıt DEĞİLDİR (özet-iz, kapalı/açık karışık, TASLAK).
- **Zaman seyri:** ≥2 zaman-noktalı tahıl-kalitesi/obezite-BMI eş-serisi 50 + PubMed-4474-sayım-izi taramasında YOK. En yakın zaman-izi: Framingham ~4-yıl-aralıklı tekrar-ölçüm (medyan 18-yıl) + Hordaland 20-yıl iki-dalga + Singapur ~6-yıl iki-dalga — üçü de tek-kohort-içi uzunlamasına kilo/bel-değişimidir, ulusal-maruziyet-trendi × ulusal-obezite-trendi eş-serisi DEĞİL.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 ana-sorgu (50/50 başlık) + 3 PMID-doğrulama; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir
- **Raporlanan ama tabloda olmayan / yalnızca özet-düzeyinde kalan iz (K1 gereği tablo-dışı, hükümsüz):** Revheim-özetinde beyaz-ekmek × kilo-alımı-pozitif + tam-tahıl/alkilresorsinol × daha-az-alım-ters beyanı + Sawicki-özetinde tam-tahıl × daha-küçük-bel/glukoz/SKB-artışı + rafine × daha-büyük-bel-artışı beyanı + Lim-özetinde beyaz-pirinç × kilo-alımı + tam-tahıl-ikamesi × daha-az-alım beyanı — tümü özet-izdir; Fig-doğrulanmadan etki-kanıtı sayılmaz. Fig-çıkarımı yapacak kişi tam-metin Tab/Fig'den N, bazal BMI/kilo/bel, Δkg/ΔBMI/Δbel, izlem-süresi, FFQ-dönemi, ayar-kümesini çıksın.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) rafine-tahıl/glisemik/tam-tahıl-obezite/BMI eş-serisi YOK. En yakın kayıtlar gerçek eş-seri değildir: Revheim-Hordaland (n=1764, 20-yıl) + Sawicki-Framingham (n=3121, medyan 18-yıl) + Lim-Singapur (n=3064, ~6-yıl) tek-kohort uzunlamasına kilo/bel-değişimleridir (ulusal-biyomonitoring/claims/sentinel eş-serisi DEĞİL); Reynolds-Lancet karbonhidrat-kalitesi SRMA-serisidir (popülasyon-trend serisi DEĞİL).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "tahıl-kalitesi-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Kohort-özetlerindeki beyaz/rafine × pozitif-yön ve tam-tahıl × ters-yön izleri popülasyon-etki-kanıtı olarak OKUNAMAZ (özet-iz, TASLAK, Fig-görülmedi). `hitCount=50` / E-utils `4474` "kilo-sinyali" DEĞİLDİR (çoğu kesit/derleme/sonlanım-dışı + başlık-dışı tahıl-geçişi taşır).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: tam-tahıl-tüketimi ↔ SES/egzersiz/sigara/enerji-kısıtı karışması + beyaz-pirinç/ekmek ↔ toplam-enerji/öğün-yapısı karışması + FFQ-ölçüm-hatası yönü bulandırır; veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Revheim ve ark.: ekmek-karbonhidrat-kalitesi kilo-regülasyonuyla-ilişkili + tam-tahıl/alkilresorsinol kilo-regülasyonunu-iyileştirebilir iddiası (20-yıl kohort; özet-düzeyi). Sawicki ve ark.: rafine-yerine-tam-tahıl abdominal-yağlanma/dislipidemi/hiperglisemiyi-yavaşlatabilir iddiası (Framingham-uzunlamasına; özet-düzeyi). Lim ve ark.: beyaz-pirinci tam-tahıl/sebze/proteinle-değiştirme daha-az-kilo-alımıyla-ilişkili iddiası (Singapur-kohortu; özet-düzeyi). Gaesser: rafine-tahıl-riski "ilişkilendirme-suçu" olabilir şüphesi (başlık-düzeyi). Reynolds: lif/tam-tahıl × kritik-sonlanım meta-kanıtı iddiası (derleme-başlığı; TASLAK).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Üç kohort-yönü kendi-özetinde tutarlıdır ancak eklemli-ölçekte okunamaz (tek-kohort, Fig-görülmedi). Gaesser-şüphesi ile kohort-yönleri aynı-seride konamaz (derleme vs kohort, Fig-görülmedi). Diğer iddialar kapalı/başlık-metnidir ve bu kayıtta hükme girmez; yazar-iddiaları doğrulanmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Aleyhte-veri (dolu — makası/iddiaları zayıflatan her satır):**
  1. Gaesser-şüphesi (başlık): "rafine-tahıl-riski gerçek-risk mi, ilişkilendirme-suçu mu" sorusu; rafine-kırılma-beklentisini zayıflatır (perspektif, seri DEĞİL).
  2. Reynolds-tavanı (başlık): karbonhidrat-kalitesi-kanıtı lif/tam-tahıl-SRMA havuzudur; GI/GL-zaman-serisi taşımaz; popülasyon-trend-kanıtı yerine konamaz.
  3. Revheim-tavanı (TASLAK-özet): toplam-ekmek-ilişkisiz beyanı + yalnızca-beyaz/tam-tahıl-alt-kırılımında yön; 20-yıl-tek-baz-FFQ + tek-kan-alkilresorsinol; tekrarlı-maruziyet + ulusal-seri YOK; nedensel-okunamaz.
  4. Sawicki-tavanı (TASLAK-özet): HDL/trigliserid-farklarının bel-değişimi-ayarıyla-sönmesi beyanı; bel-aracılıklı-yapı + cinsiyet-farkı (kadında-güçlü) uyarısı; kohort-havuzu, eklemli-seri DEĞİL.
  5. Lim-tavanı (TASLAK-özet): DASH/AHEI-iyileşmesi + protein-ikamesi + içecek/kırmızı-et/tavuk-derili karıştırıcıları aynı-modeldedir; beyaz-pirinç-etkisi izole-tahıl-kanıtı DEĞİL; ~6-yıl-iki-nokta, ulusal-seri DEĞİL.
  6. Erken-kohort-tavanı (başlık): Liu-2003/Koh-Banerjee-2004/Bazzano-2005 üçlüsü eski-FFQ-dönemi + yalnızca-kadın/yalnızca-erkek + kahvaltılık-tahıl-özeli; güncel-GI/GL-serisi yerine konamaz.
  7. Kesit-tavanı: McKeown-2009 + Newby-2007 + Egeberg-2009 + Esmaillzadeh-2005 + Sherafat-2010-tek-kohortu tek-nokta-ağırlıklıdır; trend-kanıtı DEĞİL.
  8. Sonlanım-kayması-tavanı: Parker/Lee/Priebe/Kochar-diyabet + Shirani-inme + Ahmadijoo/Giovannini-KV + Kechribari-apne + Mousavi-glioma + Brown/Daniel-kanser + Zhang-bel-ağrısı kümeleri obezite-serisi yerine konamaz; TITLE_ABS-üçlüsüne başlık-dışı-tahıl-geçişiyle girmişlerdir.
  9. Matriks-tavanı: FFQ-tam-tahıl + plazma-alkilresorsinol (buğday/çavdar-özeli, tek-kan) ulusal-GI/GL-trendi yerine konamaz; pişirme/öğütme/porsiyon + etiket-değişimi + reformülasyon dışlanamaz (Fig-açılmadan taşınmaz).
  10. Doz-tavanı: "g/gün × kg" eğimleri tek-baz-FFQ-doğrusallığıdır; GI/GL-sürekli-doz-cevap-eğrisi DEĞİL; enerji-ayar-kümesi Fig-görülmeden taşınmaz.
  11. Atanmış-dize gürültüsü: `hitCount=50` kanıt-sayısı DEĞİLDİR; ilk-50'nin çoğu diyabet/KV/kanser/uyku sonlanımlı veya kesit/derleme/özet; `TITLE_ABS` tam-metindeki serileri kaçırır; PubMed-serbest-metin 4474 ile Europe-PMC-TITLE_ABS 50 farkı indeks-kapsam-farkıdır.
  12. Önceki-tur-makas notu (hükme girmez): tahıl-tüketimi-azalırken-obezite-artar türü ekolojik-makas bu turda kurulmadı (çift-seri YOK); tek-kol-kohortlar eklemli-kanıt DEĞİL.
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + PubMed E-utils + 3 core-özet; tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); websearch-API 402 nedeniyle genel-web tamamlayıcı yapılamadı (PubMed-E-utils ikamesi kullanıldı).
- **İstatistik sorunları:** uygulanamaz (ortak seri yok); aday-özet sayılarına CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (tarama kaydı; Sawicki General-Mills/NHLBI/USDA-destekli özet-beyanı, detayı Fig-açılmadan taşınmadı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + `hitCount` (50) + sayfa-2 cursor-izi + 3 PMID-doğrulama + 1 retraction-izi (`hitCount=0`) + E-utils-sayımı (`count=4474`) + web-402-izi bu kayıttadır; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).
- **Omurga kilidi:** H-kartı/iddia-defteri/ledger/Z/sentez/INDEX/chunk yeniden okunmadı/yazılmadı; önceki-tur Fig-sayıları bu turda yeniden-iddia olarak yazılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız popülasyon-tahıl-prevalans tahminlerine karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Revheim I ve ark. Eur J Nutr 2025 (PMID 40445392, PMCID PMC12125146 + suppl — ekmek-alt-tipi + tam-tahıl + alkilresorsinol Tab/Fig-doğrulaması için ADAY, kohort); Sawicki CM ve ark. J Nutr 2021 (PMID 34255848, PMCID PMC8417925 + suppl — Framingham tekrar-ölçüm Tab/Fig için ADAY, kohort); Lim CGY ve ark. J Nutr 2021 (PMID 33978192, kapalı — Singapur ikame-analizi Tab/Fig için ADAY, kohort); Reynolds A ve ark. Lancet 2019 (PMID 30638909, kapalı — karbonhidrat-kalitesi SRMA Tab için ADAY, derleme); Gaesser GA Adv Nutr 2019 (PMID 30947337, PMCID PMC6520038 — şüpheci-perspektif Tab için ADAY, görüş).
- **Açtığı veri açığı:** rafine-tahıl/GI/GL (yöntem+dönem+n dörtlülü) + obezite/BMI eş-ölçümlü, ≥2 zaman-noktalı, ulusal/kohort/sentinel eş-seri YOK; tekrarlı-GI/GL + DXA/kilo prospektif-kohortu ayrıca YOK; bu açık kapatılmadan VA-187 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

- **Birim:** tarama kaydı (Fig-doğrulanmadı → TASLAK; önceki-tur alıntısı yok, D4 tavanı) · **Evren:** Europe PMC atanmış-dize 50 (50/50 başlık tarandı, 2 sayfa) + PubMed-E-utils 4474 (sayım-izi) + 3 PMID hedef-doğrulama · **Dönüm:** eklemli-seri YOK (D4/E3 tavanı, abstract-hüküm YOK)
- **Arama damgası:** TEK atanmış-sorgu (yukarıda verbatim) + s.2 cursor-izi + 3 EXT_ID-doğrulama + 1 retraction-izi (`hitCount=0`) + E-utils-sayımı (`count=4474`) + web-402-izi, 2026-11-06
- **Arama kaydı dosyada:** KÜNYE + TASARIM + VERİ (hitCount/cursor/URL-iz/E-utils-sayımı) + web-402-izi bu dosyadadır; harici ledger/Z/sentez/INDEX'e yazılmadı

[Europe PMC tekrar-üretim URL'si (sayfa-1)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(refined%20grain%20OR%20glycemic%20OR%20whole%20grain)%20AND%20TITLE_ABS:(trend%20OR%20cohort)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=lite)
