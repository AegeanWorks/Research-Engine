# ÇALIŞMA KAYDI — va167-seri-avi (T412 VA-167: kesintisiz-arz-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (enerji-arzı/porsiyon × trend/zaman-serisi × obezite/BMI).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı), registry-kaydı veya Europe PMC REST sayaçlarından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.

## KÜNYE
- **Başlık:** Kesintisiz enerji-arzı/porsiyon-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen yeni birincil makale yok; en yakın seri VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** kısmi (Young-Nestle 2002 özet-düzeyi + Europe PMC çekirdek kaydı okundu, tam-metin Fig yeniden açılmadı; ERS gri-literatürü T288-L1 kaydında tam-metinli, burada yeniden okunmadı)
- **Supplement okundu mu:** uygulanmaz (bu turda Fig/supplement yeniden-digitize edilmedi → D4 tavan)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T412 VA-167 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar tam-metin-gövde/özet + REST sayaç düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** L1 (popülasyon-düzeyi enerji arzı/porsiyon; bireysel alım değil)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (M-EBM arz tarafı; bu kayıt hüküm vermez)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core) + web tamamlayıcı tarama; damga tarihi 2026-11-06
- **n:** ana sorgu 1485 isabet; daraltılmış sorgular 56 ve 924 isabet; ilk-dilim başlık taraması
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(energy supply OR calories OR portion OR "serving size") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 11818300) + daraltılmış-sorgu çapraz taraması + T288-L1/L2 kayıtlarıyla çakışma kontrolü
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) enerji-arzı/kalori/porsiyon/serving-size etiketi + trend/zaman-serisi + obezite/BMI eş-ölçümü, AYNI popülasyonda ≥2 zaman noktası, Fig/Tab düzeyinde; (b) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden; (c) deneysel porsiyon RKÇ'leri SERİ SAYILMAZ (T288-L2'de kayıtlı, burada tekrarlanmaz); (d) arz-tekil seriler (obezite kolu yok) SERİ SAYILMAZ
- **Ölçüm yöntemi:** başlık-özet taraması (ilk dilim) + aday özet kontrolü + Europe PMC çekirdek-kayıt doğrulaması + T288 kayıtlarıyla çakışma eleme
- **Kayıt (registry) no ve protokol uyumu:** uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 1485 kayıt (2026-11-06 Europe PMC REST, core, pageSize=25 ilk dilim) — sorgu bilinçli geniş OR'lu; ilk-dilim başlıkları fals-pozitif ağırlıklı | — | — | — | Europe PMC REST (hitCount=1485) |
| Daraltılmış sorgu-1 isabeti | — | 56 kayıt: `TITLE_ABS:(portion OR "serving size") AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity)` — örneklenen başlıklar "portion of population/cases" anlamında (örn. KERCADRS, gut-derlemesi, PAR2-fare, robotik-terapi); porsiyon-büyüklüğü zaman-serisi örneklemde YOK | — | — | — | Europe PMC REST (hitCount=56) |
| Daraltılmış sorgu-2 isabeti | — | 924 kayıt: `TITLE_ABS:("energy supply" OR "food supply" OR "food availability") AND TITLE_ABS:(obesity OR BMI)` — ilk isabet oosit-derlemesi (Lin 2026); fals-pozitif ağırlıklı | — | — | — | Europe PMC REST (hitCount=924) |
| Uygun üçlü seri (arz/porsiyon + trend + obezite/BMI, ≥2 zaman noktası, aynı popülasyon, Fig/Tab) | beklenen ≥1 | 0 (sıfır) — tarama kapsamında ölçütü karşılayan TEK birincil Fig/Tab serisi YOK | — | — | — | bu kayıt (tarama) |
| En yakın seri-1 (porsiyon-büyüme + paralel-kilo, eklemli Fig YOK) | — | Young LR, Nestle M. Am J Public Health 2002;92:246-249 (PMID 11818300, doğrulanmış; ppublish, geri çekilme bayrağı YOK; citedBy 556): pazar-yiyecekleri tartımı + tarihsel karşılaştırma; "porsiyonlar 1970'lerde büyümeye başladı, 1980'lerde keskin yükseldi ve artan vücut ağırlıklarına paralel sürdü" (özet düzeyi; eklemli arz-obezite Fig/Tab hücresi bu kayda çıkarılmadı → D4 tavan) | — | — | — | Europe PMC çekirdek kayıt + özet (tam-metin Fig yeniden açılmadı) |
| En yakın seri-2 (arz-tekil, obezite-kolu YOK) | — | Bentley 2017 EIB-166 (1970-2014 LAFA), Buzby-Wells-Hyman 2014 EIB-121 (2010 kesiti), Rehkamp 2016 (2000→2010) — T288-L1 kaydında tam-metin Fig/Tab'lı; obezite/BMI eş-serisi taşımazlar → üçlüye giremez | — | — | — | 2026-s01-09-T288-L1-arz-serisi.md (yeniden okunmadı) |
| Deneysel kol (seri DEĞİL) | — | Rolls 2002 (PMID 12450884, +161 kcal tek-öğün), Rolls 2007 (PMID 17557991, +423 kcal/gün 11-gün), Zlatevska 2014 meta (%35) — T288-L2 kaydında Fig-düzeyli; zaman-serisi değil → üçlüye giremez | — | — | — | 2026-s01-09-T288-L2-porsiyon.md (yeniden okunmadı) |
| ALEYHTE-veri 1 (ters-yön, Avustralya) | — | Rafine-şeker arzı −%23 ∥ obezite ~3 kat (ters-yön); SSB −64 ML ∥ obezite artışı (Barclay) — T288 kapanış kaydından devralındı, bu turda birincil Fig yeniden açılmadı | — | — | — | T288 sentez-mirası (iddia 1165; Fig-borcu ana oturumda) |
| ALEYHTE-veri 2 (küresel uyumsuzluk) | — | 56/69 ülke eş-artış (HIC P<0.001); 8/69 uyumsuz (Türkiye dahil) — ekolojik zamanlama sentezi; bu turda birincil Fig yeniden açılmadı | — | — | — | T288 sentez-mirası (iddia 1165; Fig-borcu ana oturumda) |
| PMID doğrulama | 1/1 | 11818300 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK | — | — | — | Europe PMC REST 2026-11-06 |
| Tamamlayıcı web araması | — | Europe PMC-dışı tekil aday taraması bu turda Europe PMC ilk-dilim + T288 mirasıyla sınırlı tutuldu; bağımsız web-üçlüsü çıkarılmadı (kısıt notu) | — | — | — | bu kayıt (kapsam notu) |

- **Dağılım ölçüsü:** uygulanamaz (seri yok; oranlara CI hesaplanmadı — iddia üretilmiyor)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (arz/porsiyon × obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Arz-tekil K8 yalnızca T288-L1'de mevcuttur (bu kayda taşınmadı).
- **Doz–yanıt (K4):** uygulanamaz
- **Zaman seyri:** ≥2 zaman-noktalı ortak arz/porsiyon-obezite eş-serisi taramada YOK. En yakın anlatı (Young-Nestle) "1970'ler-başlangıç / 1980'ler-keskin / paralel-sürme" dönemselidir, eklemli sayısal seri değildir.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama kısmi (1485 isabetin ilk-dilimi + 2 daraltılmış sorgu örneklemi; başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, verilen aynen-sorgu kapsamında, aynı popülasyonda enerji-arzı/porsiyon ile obezite/BMI'yi eş-zamanlı taşıyan kesintisiz (≥2 zaman-noktalı) Fig/Tab-düzeyi birincil seri YOK. En yakınlar tek-kolludur: arz-tekil ERS gri-serileri (T288-L1) veya porsiyon-paralel anlatı (Young-Nestle 2002) veya deneysel porsiyon RKÇ'leri (T288-L2).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "arz/porsiyon-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Young-Nestle'deki "paralel" ifadesi eklemli seri OKUNAMAZ (özet-düzeyi dönemsel anlatı). Avustralya ters-yönü ve 8/69 uyumsuzluğu küresel-sürücü okumasını zayıflatır ama ABD-içi çakışmayı çürütmez (ekolojik düzeyde kalır).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Young-Nestle: "pazar porsiyonları büyüdü ve federal standartları aştı; enerji içeriği porsiyonla arttığı için obezite çabaları küçük porsiyona odaklanmalı." (özet-düzeyi; tam-metin Discussion bu kayda taşınmadı.)
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** porsiyon-büyüme yönü çekirdek-kayıtla tutarlıdır, ancak "paralel" kilo-artışı bu kayıtta sayısal Fig/Tab ile doğrulanmadı (D4 tavan); obezite-kolu eklemli seri olarak okunamaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; ana sorgu aşırı geniş OR'lu (1485 isabet, fals-pozitif ağırlıklı); 1485'in tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Young-Nestle tam-metin Fig'leri yeniden açılmadı; web tamamlayıcı tarama bu turda T288 mirasıyla sınırlı tutuldu.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); oranlara CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılar):** arama kaydının kendisi için fon beyanı yok; Young-Nestle "Non-U.S. Gov't" araştırma-desteği (çekirdek kayıt).
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tarih (2026-11-06) + hitCount'lar (1485 / 56 / 924) + PMID-doğrulama (11818300) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız "arz≈alım" okumalarına karşı fren olarak T288-L1 O5 brüt-vs-net tablosu (%31 / ~1.250 kcal, 2010) ana oturumca kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Young LR, Nestle M. 2002 (PMID 11818300) — tam-metin Fig/Tab K8 çıkarımı için ADAY (bu turda figürler yeniden açılmadı); EIB-166 ara-yıl hücreleri (T288-L1 açığı aynen durur).
- **Açtığı veri açığı:** aynı-popülasyonda kayıp-düzeltmeli arz + NHANES-tipi bireysel-alım/BMI eş-serisi (Fig/Tab eklemli) YOK; bu açık kapatılmadan VA-167 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)
