# ÇALIŞMA KAYDI — va184s-seri-avi (T432 GERÇEK VA-184: kesintisiz-stres-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (saç-kortizol + kronik-stres / iş-gerginliği × trend/time-series/prevalence × obezite/BMI).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/INDEX/chunk/peer/trap'a dokunulmadı; H-kartı/omurga yeniden okunmadı.
> T426 va184-*.md kayıtları açılmadı, okunmadı, atıf yapılmadı (va184s prefix çakışmayı önler).

---

## KÜNYE
- **Başlık:** Kesintisiz stres-obezite zaman-serisi var mı? (Europe PMC + PubMed-Eutils, 2026-11-06 damgalı; analit: saç-kortizol + iş-gerginliği)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (+ 2 kritik PMID'de `core` başlık/özet düzeyi); Fig/Tab açılmadı → bu kayıt **taslak-av, iddia üretmez**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T432 VA-184s altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık + hitCount düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok (bu turda kurulmadı) ; oran = kurulamaz
- **İlgili katman(lar):** L2 (maruziyet-trendi / biyomonitoring) + L1 (insan kohort-avı) — kesin katman eşleşmesini ana oturum yapar
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (tek-noktalı kesitler + derlemeler + hayvan çalışmaları insan-obezite-serisi SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (`resultType=lite`, 4 sayfa cursor-ile) + 2 kritik PMID'de `core` doğrulama + PubMed E-utilities esearch tamamlayıcı; damga tarihi 2026-11-06
- **n:** ana sorgu **96 isabet** (Europe PMC REST, lite, `hitCount=96`); 96/96 başlık tek-tek tarandı (25 + 25 + 25 + 21, cursor-ile)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:("hair cortisol" OR "chronic stress") AND TITLE_ABS:(trend OR "time series" OR prevalence) AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 26041697 Kivimäki-IPD, 28229550 Jackson-ELSA) + retraction taraması (`hitCount=0`) + PubMed E-utils serbest-metin (`count=290`) + alt-sorgular (saç-kortizol-özel 11 / iş-gerginliği 251)
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) saç-kortizol (saç-segmenti) veya kronik-stres/iş-gerginliği ölçümü + ≥2 zaman-noktalı seri + obezite/BMI eş-zamanlı ölçümü (aynı popülasyon, ulusal-kayıt/kohort/sentinel; ≥2 nokta Fig/Tab), (b) K8 (mutlak + baz + payda + dönem + n) Fig/Tab/tam-metin-gövdeden, (c) tek-noktalı kesit + derleme + hayvan + tek-matrisli-kesit + BMI-yalnızca-kovaryat seri SAYILMAZ; tekrarlı-saç-kortizol + DXA/kilo kohortu ayrı satırda izlenir
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması + PubMed E-utils sayımı; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü YAPILMADI (D4/E3 tavanı)
- **Kayıt (registry) no ve protokol uyumu:** uygulanamaz

### Av-sorguları (verbatim, tekrar-üretilebilir)
- **Q0 (görev sorgusu):** `TITLE_ABS:("hair cortisol" OR "chronic stress") AND TITLE_ABS:(trend OR "time series" OR prevalence) AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=96`** (`resultType=lite`, 4 sayfa: `*` → `AoIIP+Mgsyg1MjMwNTI1OQ==` → `AoIIP4BBnSg0NzY4NDY5Mg==` → `AoIIPwm34CgzMDM5MjMyNg==` → `AoIIPkypKCgxMzA4NDc3OQ==`, 96/96 başlık tarandı). URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22hair%20cortisol%22%20OR%20%22chronic%20stress%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20prevalence)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- **Q1 (saç-kortizol-özel):** `("hair cortisol") AND TITLE_ABS:(trend OR biomonitoring OR NHANES) AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=11`** (11/11 tarandı; seri YOK; en yakın Larsen-2021 NoHoW prospektif + Tenk-2016 HPA-meta + Kuckuck-2025 obez-kesitleri buradan)
- **Q2 (iş-gerginliği-geniş):** `("job strain" OR "work stress") AND TITLE_ABS:(trend OR prevalence OR "time series") AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=251`** (ilk-25 tarandı; eklemli seri YOK; en yakın Ervasti-2025 iş-yeri-zaman-serisi + Zhou-2026 BMI-mediation-kesiti buradan)
- **PMID doğrulama (tekil `EXT_ID`, core):** 26041697 ✓ / 28229550 ✓ (her biri `hitCount=1` zincirinde doğrulandı; `inEPMC:Y/inPMC:Y`, açık, `hasSuppl:Y/N`)
- **Retraction-iz:** `EXT_ID:26041697 OR EXT_ID:28229550 OR EXT_ID:34659105 OR EXT_ID:27870910 AND PUB_TYPE:"Retraction"` → **`hitCount=0`**
- **PubMed serbest-metin tamamlayıcı:** `("hair cortisol" OR "chronic stress") AND (trend OR "time series" OR prevalence) AND (obesity OR BMI)` → **E-utils `count=290`** (2026-11-06, `retmax=0`); fark (290 vs 96) serbest-metin vs TITLE_ABS indeks-kapsam-farkıdır
- **Web kanalı:** denendi 2026-11-06 (1 sorgu: `hair cortisol trend obesity BMI time series prevalence 2026`) → sağlayıcı kotası (`402 Exa free allowance exhausted`) → web-tamamlayıcı **yapılamadı**, başarısızlık kayıtlı. Av Europe PMC-birincil + PubMed-Eutils-ikamelidir.
- **Limit:** Başlık/özet düzeyi; tam-metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 96 kayıt (2026-11-06 Europe PMC REST, lite, `hitCount=96`) — 96/96 başlık okundu (s.1: 1-25, s.2: 26-50, s.3: 51-75, s.4: 76-96), üç-kavramı Fig/Tab düzeyinde birlikte taşıyan eklemli seri YOK | — | — | — | Europe PMC REST (hitCount=96, cursor `*` → `AoIIP+Mgsyg1MjMwNTI1OQ==` → `AoIIP4BBnSg0NzY4NDY5Mg==` → `AoIIPwm34CgzMDM5MjMyNg==` → `AoIIPkypKCgxMzA4NDc3OQ==`) |
| Uygun stres-obezite/BMI zaman-serisi (≥2 nokta + eş-ölçüm) | beklenen ≥1 | 0 (sıfır) | — | — | — | bu kayıt (tarama) |
| En yakın aday-1: Jackson-ELSA saç-kortizol × adipozite [TASLAK — kapalı, Fig açılmadı] | — | Jackson ve ark. Obesity 2017;25:539-544 (PMID 28229550, doğrulanmış; `inEPMC:Y/inPMC:Y`, PMCID PMC5324577 açık, citedBy 101, retraction `hitCount=0`). ELSA 54-87y n=2527 saç-yakın-2cm. Kesitsel-assosiasyon + 4-yıl-geriye-dönük-obezite-persistansı; tekrarlı-saç-kortizol + DXA serisi DEĞİL | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK, hükme girmez) |
| En yakın aday-2: Kivimäki-IPD iş-gerginliği × obezite meta-analizi [TASLAK — kapalı, Fig açılmadı] | — | Kivimäki ve ark. Int J Obes 2015;39:1597-1600 (PMID 26041697, doğrulanmış; PMCID PMC4579559 açık, citedBy 46, `hasSuppl:Y` açılmadı, retraction `hitCount=0`). 8 kohort kilo-alımı (N=18240) + obezite-insidansı (N=42222) havuzu; kohort-havuzu, popülasyon-serisi DEĞİL | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK) |
| Aday-3: saç-kortizol-prospektif (NoHoW) [TASLAK] | — | Larsen ve ark. Front Endocrinol 2021 (PMID 34659105, doğrulanmış; PMCID PMC8511813 açık): NoHoW-tabanlı prospektif saç-kortizol × kilo-koruma + kilo-değişkenliği; kilo-kayıp-sonrası kohort, ulusal stres-trend serisi DEĞİL | — | — | — | Q1 lite başlık (Fig açılmadı) |
| Aday-4: HPA-aktivite-meta [TASLAK] | — | Tenk ve ark. PLoS One 2016 (PMID 27870910, doğrulanmış; PMCID PMC5117724 açık): obezitede HPA-aktivite meta-analizi ("BMI-ile-artmaz, yaşla-azalır" başlık-yönü, TASLAK); seri DEĞİL, derleme | — | — | — | Q1 lite başlık (derleme) |
| Aday-5: obez-hasta kesitleri [TASLAK] | — | Kuckuck 2025 Obes Facts (PMID 39433032, açık, `hasSuppl:Y`): algılanan-stres + saç-kortizol/kortizon × iştah-hormonları, obez-hasta-kesiti. Kuckuck 2025 Psychoneuroendocrinology (PMID 39509754, kapalı): uzun-dönem saç-kortizon + algılanan-stres × hedonik-yeme, obez-hasta-kesiti. Romero 2023 Physiol Int (PMID 37651281, kapalı): akademik-stres + saç/tükürük-kortizol × BMI/yağ-%, tıp-öğrenci-kesiti. Mazgelytė 2019 Med Sci Monit (PMID 31086129, açık): saç-kortizol × KV-risk-prevalansı + allostatik-yük, kesit. Isasi 2017 Child Obes (PMID 28398853, açık): ebeveyn-kronik-stresi × genç-obezitesi (SOL-Youth), kesit | — | — | — | Q0/Q1 başlık + lite (hepsi kesit; üçlüye giremez) |
| Aday-6: iş-gerginliği kolu [TASLAK] | — | Brunner 2007 Whitehall-II (PMID 17244635, s.4 listesinde): iş-gerginliği × genel/santral-obezite prospektif (tek-kohort, ulusal-seri DEĞİL). Ervasti 2025 JOEM (PMID 39663981, kapalı): COVID-dönemi iş-yeri-psikososyal-risk zaman-serisi (kesitler-serisi, BMI-eş-kolu YOK). Zhou 2026 BMC Public Health (PMID 41832442, açık): mesleki-stres × metabolik-sendrom-prevalansında BMI-mediation (kesit-mediation, trend DEĞİL). Arruda 2025 Front Public Health (PMID 41341448, açık): vardiya/mesleki-stres × abdominal-obezite, kadın-işçi-kesiti | — | — | — | Q2 lite + s.4 başlık (kesit/kohort; eş-seri DEĞİL) |
| Derlemeler (seri DEĞİL) | — | Scott 2012 Curr Obes Rep (kronik-sosyal-stres × obezite derlemesi). Piątkowska-Chmiel 2023 Nutrients (COVID-kronik-stres × yeme/obezite derlemesi). Tamashiro 2011 Stress (kronik-stres/metabolik-sendrom derlemesi). Ans 2018 Cureus (stres × iştah-nörohormon mini-derleme). Licinio 2025 Mol Psychiatry (COIDS-dörtlüsü derlemesi). Tenk-2016 yukarıda | — | — | — | başlık (derleme; birincil seri değil) |
| Hayvan/vekil (seri DEĞİL) | — | Nowacka-Chmielewska 2022 Nutrients (dişi-sıçan temporal-korteks proteomu: kronik-stres × Western-diyet). Chuang 2011 JCI (farede ghrelin-aracılı stres × ödül-yeme). Kunin-Batson 2024 Pediatr Obes (kümülatif-çevresel-stres × kardiyometabolik-risk, çocuk-kohortu, saç-kortizol YOK) | — | — | — | başlık (AYRI) |
| Saç-kortizol-özel alt-sorgu | — | `("hair cortisol") AND TITLE_ABS:(trend OR biomonitoring OR NHANES) AND TITLE_ABS:(obesity OR BMI OR adiposity)` → **`hitCount=11`** (11/11 tarandı). Eklemli popülasyon-serisi YOK; liste NoHoW-prospektif + obez-kesitler + MI-öncesi-artış (Kosmas-2025, kardiyak-kesit) + meta/derleme | — | — | — | Europe PMC REST lite 2026-11-06 |
| İş-gerginliği alt-sorgu | — | `("job strain" OR "work stress") AND TITLE_ABS:(trend OR prevalence OR "time series") AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=251`** (ilk-25 tarandı, gürültülü: vardiya/meslek-kesitleri + hemşire/öğretmen-prevalansları + teknostres/TyG-kesitleri). Eklemli iş-gerginliği-prevalansı × obezite-prevalansı serisi YOK | — | — | — | Europe PMC REST lite 2026-11-06 |
| PubMed serbest-metin tamamlayıcı | — | `("hair cortisol" OR "chronic stress") AND (trend OR "time series" OR prevalence) AND (obesity OR BMI)` → **E-utils `count=290`** (2026-11-06, `retmax=0`). En-yeni-10 açılmadı (E-utils-sayım-izi); Europe-PMC-TITLE_ABS 96 ile fark indeks-kapsam-farkıdır. Eklemli seri web'de de YOK (web-kota-başarısızlığı notuyla) | — | — | — | NCBI E-utils esearch 2026-11-06 |
| PMID doğrulama | 2/2 bulundu | 26041697, 28229550 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (retraction-taraması `hitCount=0`) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanamaz (ortak seri yok; seri-1 oranlarına CI hesaplanmadı — iddia üretilmiyor)
- **Baz değer ve mutlak ölçek (K8):** Ortak (stres×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Saç-kortizol-tekil K8 bu turda kurulmadı (matriks+yöntem+dönem+n dörtlüsü Fig'den çıkarılmadı). Obezite-tekil K8 bu kayda taşınmadı (önceki-tur Fig-alıntısı bu turda yeniden-iddia yazılmadı → D4 tavanı).
- **Doz–yanıt (K4):** uygulanmaz (eklemli seri yok). NOT: Jackson-özetindeki "r≈0,10 korelasyon + obezlerde-yüksek" beyanı doz-yanıt DEĞİLDİR (kesitsel, kapalı, TASLAK).
- **Zaman seyri:** ≥2 zaman-noktalı saç-kortizol/kronik-stres-obezite/BMI eş-serisi 96 + Q1-11 + Q2-251 + PubMed-290 taramasında YOK. En yakın zaman-izi: Jackson'da 4-yıl-geriye-dönük-persistans (tekrarlı-kortizol YOK) + NoHoW-prospektif (kilo-koruma-kohortu, popülasyon-serisi DEĞİL) + Ervasti-iş-yeri-kesitler-serisi (BMI-eş-kolu YOK).
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 ana-sorgu (96/96 başlık) + Q1 %100 (11/11) + Q2 ilk-25/251 + 2 PMID-doğrulama; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir
- **Raporlanan ama tabloda olmayan / yalnızca özet-düzeyinde kalan iz (K1 gereği tablo-dışı, hükümsüz):** Jackson-özetinde saç-kortizol × kilo/BMI/bel-çevresi pozitif-korelasyon + obezlerde-yüksek + 4-yıl-persistans-pozitifliği beyanı + Kivimäki-özetinde iş-gerginliği × kilo-alımı OR 1,04 (%95 GA 0,99-1,09, N=18240) + obezite OR 1,00 (%95 GA 0,89-1,13, N=42222) + gerilim-azalması × obezite OR 1,13 (%95 GA 0,90-1,41, N=6507) beyanı — tümü özet-izdir; Fig-doğrulanmadan etki-kanıtı sayılmaz. Fig-çıkarımı yapacak kişi tam-metin Tab/Fig'den N, bazal BMI/kilo, Δkg/ΔBMI, izlem-süresi, ayar-kümesini çıksın.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) saç-kortizol/kronik-stres-obezite/BMI eş-serisi YOK. En yakın kayıtlar gerçek eş-seri değildir: Jackson-ELSA (n=2527) kesitsel saç-kortizol × adipozite + geriye-dönük-persistans beyanıdır (tekrarlı-kortizol + DXA YOK); Kivimäki-IPD 8-kohort havuzudur (popülasyon-trend serisi DEĞİL); NoHoW-prospektif kilo-koruma-kohortudur (ulusal-biyomonitoring serisi DEĞİL); Ervasti-iş-yeri-serisi kesitler-serisidir (BMI-eş-kolu YOK).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "stres-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Jackson'daki r≈0,10-korelasyonlar popülasyon-etki-kanıtı olarak OKUNAMAZ (kesitsel, kapalı, TASLAK). Kivimäki'deki OR≈1,00-null'lar "iş-gerginliği-obezite-kanıtı" olarak OKUNAMAZ (havuz-null, kapalı, TASLAK; ters-yön-kanıtı DEĞİL, eş-seri-YOK-kanıtıdır). Q0 `hitCount=96` / Q2 `251` / PubMed `290` "kilo-sinyali" DEĞİLDİR (çoğu kesit/derleme/hayvan/meslek-kesiti + başlık-dışı stres-geçişi taşır).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: obezite → saç-kortizol-yıkama/terleme/depo-etkisi + kilo-değişimi → kortizol-mobilizasyonu + iş-gerginliği ↔ SES/vardiya/uyku karışması yönü bulandırır; veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Jackson ve ark.: kronik-yüksek-kortizol saçta adipozite-göstergeleriyle-ilişkili + obezite-persistansıyla-ilişkili iddiası (kesitsel + geriye-dönük; özet-düzeyi). Kivimäki ve ark.: iş-gerginliği kilo-alımı/obezite-riskiyle-ilişkili-değil + gerilim-azalması obezite-riskini-düşürmez iddiası (kohort-havuzu; özet-düzeyi). Kuckuck ve ark.: stres/kortizol iştah-hormonları/hedonik-yeme-ile-ilişkili iddiası (obez-hasta-kesiti; başlık-düzeyi). Tenk ve ark.: obezitede-HPA BMI-ile-artmaz iddiası (meta-başlığı; TASLAK).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Jackson-yönü kendi-özetinde tutarlıdır ancak eş-seri kolu taşımadığı için eklemli-ölçekte okunamaz. Kivimäki-null'u kendi-havuzunda tutarlıdır ancak popülasyon-trend-kanıtı değildir. Diğer üç iddia kapalı-metindir (Fig-görülmedi) ve bu kayıtta hükme girmez; yazar-iddiaları doğrulanmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Aleyhte-veri (dolu — makası/iddiaları zayıflatan her satır):**
  1. Kivimäki-null (TASLAK-özet): iş-gerginliği × kilo-alımı OR 1,04 (0,99-1,09, N=18240) + obezite OR 1,00 (0,89-1,13, N=42222) + gerilim-azalması OR 1,13 (0,90-1,41, N=6507) — beklenen pro-yönün TERSİNE null-havuz; iş-gerginliği-obezite-kırılma-beklentisini zayıflatır (havuz, seri DEĞİL).
  2. Brunner-Whitehall notu (başlık-düzeyi): tek-kohort prospektif iş-gerginliği × obezite; Kivimäki-havuzuna dahil-öncül; ulusal-seri yerine konamaz.
  3. Jackson-tavanı (TASLAK-özet): r≈0,10-korelasyonlar + geriye-dönük-persistans (F=12,70 beyanı) kesitsel/retrospektiftir; tekrarlı-saç-kortizol + DXA kohortu DEĞİL; nedensel-okunamaz.
  4. Tenk-tavanı (başlık-yönü): "obezitede-HPA BMI-ile-artmaz, yaşla-azalır" meta-başlığı; kronik-kortizol-obesojen-yönünün TERSİNE iz + yaş-karıştırıcı uyarısı (derleme, TASLAK).
  5. NoHoW-tavanı (başlık): saç-kortizol × kilo-koruma prospektiftir ancak kilo-kayıp-sonrası-özel-kohorttur; popülasyon-obezite-serisi yerine konamaz.
  6. Obez-hasta-kesit-tavanı: Kuckuck-2025 ×2 + Romero-2023 + Mazgelytė-2019 + Isasi-2017 hepsi tek-nokta-kesittir; hedonik-yeme/iştah-hormonu/allostatik-yük korelasyonları trend-kanıtı DEĞİLDİR.
  7. İş-yeri-seri-tavanı: Ervasti-2025 kesitler-serisi (psikososyal-risk-trendi) BMI-eş-kolu taşımaz; Zhou-2026 BMI-mediation-kesiti trend taşımaz; Arruda-2025 vardiya-kesiti tek-noktadır.
  8. Hayvan-tavanı: sıçan-korteks-proteomu + fare-ghrelin-ödül çalışmaları insan-serisi yerine konamaz.
  9. Matriks-tavanı: saç-yakın-2cm ~2-ay-penceredir; tek-segment ulusal-yıllık-trend yerine konamaz; yıkama/kozmetik/terleme/mevsimsellik + yaş/cinsiyet/SES tabakalanması dışlanamaz (Fig-açılmadan taşınmaz).
  10. Kesit-derleme-tavanı: Scott-2012 + Piątkowska-2023 + Tamashiro-2011 + Ans-2018 + Licinio-2025 derlemeleri trend taşımaz; atıf-sayıları (Jackson 101 / Kivimäki 46) kanıt-ağırlığı DEĞİLDİR.
  11. Atanmış-dize gürültüsü: `hitCount=96` kanıt-sayısı DEĞİLDİR; ilk-96'nın çoğu diyabet/KV/uyku/tiroid/psikiyatri sonlanımlı veya kesit/derleme/hayvan/preprint; `TITLE_ABS` tam-metindeki serileri kaçırır; PubMed-serbest-metin 290 ile Europe-PMC-TITLE_ABS 96 farkı indeks-kapsam-farkıdır.
  12. Önceki-tur-makas notu (hükme girmez): stres-azalırken-obezite-artar türü ekolojik-makas bu turda kurulmadı (çift-seri YOK); tek-kol-trendler eklemli-kanıt DEĞİL.
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + PubMed E-utils + 2 core-özet; tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Q2-251'in ilk-25'i tarandı (uzun-kuyruk kaçmış olabilir); websearch-API 402 nedeniyle genel-web tamamlayıcı yapılamadı (PubMed-E-utils ikamesi kullanıldı).
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); seri-1 oranlarına CI/güç hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (tarama kaydı; ELSA NIA-destekli, Kivimäki MRC/NordForsk/ESRC-destekli, detayı Fig-açılmadan taşınmadı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + `hitCount`lar (96 / 11 / 251) + sayfa-2/3/4 cursor-izleri + 2 PMID-doğrulama + 1 retraction-izi (`hitCount=0`) + E-utils-sayımı (`count=290`) + web-402-izi bu kayıttadır; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).
- **Omurga kilidi:** H-kartı/iddia-defteri/ledger/Z/sentez/INDEX/chunk yeniden okunmadı/yazılmadı; önceki-tur Fig-sayıları bu turda yeniden-iddia olarak yazılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız popülasyon-prevalans tahminlerine karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Jackson SE ve ark. Obesity 2017;25:539-544 (PMID 28229550, PMCID PMC5324577 — saç-segment + BMI/bel + 4-yıl-persistans Tab/Fig-doğrulaması için ADAY, kesit); Kivimäki M ve ark. Int J Obes 2015;39:1597-1600 (PMID 26041697, PMCID PMC4579559 + suppl — 8-kohort-havuz Tab/Fig-doğrulaması için ADAY, havuz); Larsen SC ve ark. Front Endocrinol 2021 (PMID 34659105, PMCID PMC8511813 + suppl — NoHoW prospektif Tab/Fig için ADAY); Tenk J ve ark. PLoS One 2016 (PMID 27870910, PMCID PMC5117724 + suppl — HPA-meta Tab/Fig için ADAY); Ervasti J ve ark. JOEM 2025 (PMID 39663981, kapalı — iş-yeri-kesitler-serisi Tab için ADAY, BMI-eş-YOK teyidi için).
- **Açtığı veri açığı:** saç-kortizol (saç-segmenti, yöntem+dönem+n dörtlülü) + obezite/BMI eş-ölçümlü, ≥2 zaman-noktalı, matriks+yöntem+dönem+n dörtlülü ulusal/kohort/sentinel eş-seri YOK; tekrarlı-saç-kortizol + DXA/kilo prospektif-kohortu ayrıca YOK; bu açık kapatılmadan VA-184 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

- **Birim:** tarama kaydı (Fig-doğrulanmadı → TASLAK; önceki-tur alıntısı yok, D4 tavanı) · **Evren:** Europe PMC atanmış-dize 96 (96/96 başlık tarandı, 4 sayfa) + alt-sorgular (saç-kortizol-özel 11/11 + iş-gerginliği ilk-25/251) + PubMed-E-utils 290 (sayım-izi) + 2 PMID hedef-doğrulama · **Dönüm:** eklemli-seri YOK (D4/E3 tavanı, abstract-hüküm YOK)
- **Arama damgası:** TEK atanmış-sorgu (yukarıda verbatim) + s.2/s.3/s.4 cursor-izleri + 2 EXT_ID-doğrulama + 1 retraction-izi (`hitCount=0`) + E-utils-sayımı (`count=290`) + web-402-izi, 2026-11-06
- **Arama kaydı dosyada:** KÜNYE + TASARIM + VERİ (hitCount/cursor/URL-iz/E-utils-sayımı) + web-402-izi bu dosyadadır; harici ledger/Z/sentez/INDEX'e yazılmadı

[Europe PMC tekrar-üretim URL'si (sayfa-1)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22hair%20cortisol%22%20OR%20%22chronic%20stress%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20prevalence)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=lite)
