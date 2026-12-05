# ÇALIŞMA KAYDI — VA-174 cozum3 insan-prospektif-organotin avı (serum-TBT + kohort + BMI-izlem)

> Tek görev kaydı (T401 VA-174-cozum3): insan-prospektif-organotin avı — serum-TBT + kohort + BMI-izlem.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Kural: **abstract-hüküm yasak** → bu kayıt Fig/Tab doğrulaması içermez, **D4/E3 tavanı**, **TASLAK**, iddia üretmez.
> Kural: ledger / Z / sentez / iddia-defteri / chunk / INDEX / peer / trap dosyasına dokunulmadı (toplama-only).
> Kural: insan-kolu-boş-ise-**yokluk** + **aleyhte-veri dolu**; arama kaydı bu dosyadadır.
> Omurga kilidi: T258 (TBT-RXR/PPAR-mekanizma) yeniden okunmadı; zincir varsa mevcut iddia-no'ya bağlanır, yeni çıkarım yazılmadı.

---

## KÜNYE
- **Başlık:** VA-174 cozum3 insan-prospektif-organotin avı — serum-TBT + kohort + BMI-izlem (Europe PMC + web)
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (serum-kolunda dahil edilen tek çalışma yok; en-yakın-komşu PMID 24899383 plasenta-matrisli olduğu için serum-sütununa taşınmadı)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC REST metadata + başlık düzeyi → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır (açılacak Fig/Supplement adayı yok)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T401-literatür-avı (VA-174 cozum3)

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/av kaydı; birincil veri üretmez; abstract-hüküm-yasağı tavanı)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = ___ (Fig ile kurulamadı) ; insanda ölçülen aralık = ___ (serum-TBT × BMI Fig eşleşmesi yok) ; oran = ___ kat (hesaplanmadı — maruziyet-tavanı işletilemedi, TASLAK)
- **İlgili katman(lar):** L1 (insan kohort-avı: serum-TBT × BMI-izlem) / L2 (serum/biyomonitoring bağlamı)
- **İlgili hipotez kartı/kartları:** H13 (VA-174 altoturumu; prenatal/erişkin organotin-maruziyet → adiposite) — kart hükmü bu kayıtta verilmedi (TASLAK)
- **Rakip model bağlantısı:** M-ÇEVRE içinde obesojen kolu; bu kayıt model testi değil, insan-kol varlık taramasıdır

## TASARIM
- **Model sistemi:** Europe PMC REST `search` (v6.9), `resultType=core/lite`, insan-prospektif-organotin kesişimi; web-tamamlayıcı tarama (ayrı motor kotası tükendiği için Europe PMC-ağırlıklı)
- **n:** taranan başlık-düzeyi toplam = 2 (Q-A) + 15 (Q-B) + 75 (Q-C ilk-25'i tarandı) + 1 (Q-D doğrulama) ; Fig/Tab düzeyine inilen serum-kohort adayı = 0 ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı; prospektif-izlem süresi ölçülmedi — aday yok)
- **Maruziyet / müdahale:** serum-TBT (tributyltin, kan/serum/plazma matrisi); başlıkta TBT kısaltma-çarpışması elendi (terapi/kemik-transport kaydı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** — (aday kohort yok)
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** serum-TBT ölçümü + prospektif kohort tasarımı + BMI/adiposite-izlem üçlüsünü aynı kayıtta taşıyan insan-kohort sayısı (serum-sütunu)
- **Ölçüm yöntemi:** başlık + REST metadata (`hasSuppl`, `hasPDF`, `inPMC`, `pubType`) — abstract okunmadı kuralı gereği abstract cümlesi veri sayılmadı; metadata-dışı Fig açılmadı (aday yok)
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz — kohort adayı yok)

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı; hayvan hitleri kapsam-dışı olarak elendi, serum-sütununa taşınmadı).

## ARAMA KAYDI ⟵ *verbatim dizeler, URL'ler, hitCount'lar, tarih*
- **Tarih damgası:** 2026-11-06 (tüm sorgular)
- **Q-A (ana joint, serum-kısıtsız üç-blok):**
  `TITLE_ABS:(organotin OR tributyltin OR TBT) AND TITLE_ABS:(cohort OR prospective OR longitudinal) AND TITLE_ABS:(obesity OR BMI OR adiposity OR "body weight")`
  REST: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(organotin%20OR%20tributyltin%20OR%20TBT)%20AND%20TITLE_ABS:(cohort%20OR%20prospective%20OR%20longitudinal)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20adiposity%20OR%20%22body%20weight%22)&format=json&pageSize=25&resultType=core`
  **hitCount = 2** (2026-11-06, v6.9)
- **Q-B (serum/kan-kısıtlı):**
  `TITLE_ABS:(tributyltin OR organotin) AND TITLE_ABS:(serum OR blood OR plasma) AND TITLE_ABS:(BMI OR obesity OR cohort OR adiposity)`
  **hitCount = 15** (2026-11-06, `resultType=core`); ilk-30 başlık tarandı — tamamı hayvan/hücre/derleme
- **Q-C (geniş insan-serum/kan izi):**
  `TITLE_ABS:(organotin OR tributyltin) AND TITLE_ABS:(serum OR blood) AND TITLE_ABS:(human OR biomonitoring OR NHANES)`
  **hitCount = 75** (2026-11-06, `resultType=lite`); ilk-25 tarandı — BMI-izlemli kohort yok
- **Q-D (geniş joint-lite doğrulama):**
  `TITLE_ABS:(organotin OR tributyltin OR triphenyltin OR dibutyltin) AND TITLE_ABS:(BMI OR obesity OR adiposity OR overweight) AND TITLE_ABS:(prospective OR cohort OR longitudinal OR follow-up)`
  **hitCount = 2** (2026-11-06, `resultType=lite`) — Q-A ile tutarlı
- **Q-E (en-yakın-komşu doğrulama):** `EXT_ID:24899383` → **hitCount = 1** (PMID 24899383, PMCID PMC4061538, DOI 10.1186/1476-069X-13-45, `retraction` pubType YOK, geri-çekilme işareti yok; citedByCount = 66); matris = **plasenta** (serum DEĞİL) → serum-sütununa taşınmadı
- **Web-tamamlayıcı:** `serum tributyltin TBT prospective cohort BMI obesity follow-up human` sorgusu motor-kota-tükenmesi (402) nedeniyle sonuç döndürmedi; Europe PMC-ağırlıklı hüküm verildi, web-sessizliği kanıt sayılmadı

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | Kaynak (Q) | Hit (başlık düzeyi) | Serum-TBT + kohort + BMI-izlem üçlüsü | Serum-sütunu hükmü | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| 1 | Q-A hit-1: Chang vd. 2026, PMID 42644284, Endocrinology 167(10):bqag097 (fare maternal-TBT immün-dizregülasyon, F1/F3) | Hayvan (fare, transgenerasyonel kohort) | YOK — insan değil; sonlanım immün (BMI-izlem yok) | ELENDİ (kapsam-dışı) | REST metadata; Fig açılmadı |
| 2 | Q-A hit-2: Xiong vd. 2026, PPR1181443 (çok-seviyeli kemik-transport, TBT = tetrafokal-kısaltma) | TBT kısaltma-çarpışması (ortopedi pre-printi) | YOK — organotin yok; BMI kovaryet-düzeyinde | ELENDİ (çarpışma) | REST metadata; Fig açılmadı |
| 3 | Q-B (15 hit, örn. PMID 40559913 sıçan safra-asidi; 32835916 fare mikrobiyom-kilo; 26398948 insan adipoz-kök-hücre in-vitro; 39588573/37890259/39518897 derleme-toksisite) | Hayvan/hücre/derleme | YOK — hiçbirinde serum-TBT × prospektif-BMI kohortu yok | ELENDİ (üçlü tamamlanmaz) | Başlık düzeyi; Fig açılmadı |
| 4 | Q-C ilk-25 (örn. Daniel 2026 PMID 42637955 insan-immün-hücre in-vitro; Ruff 2023/Brown 2018/Lawrence 2018 insan-lenfosit in-vitro; Zendehcheshm 2026 / Milanović 2026 / Sun 2012 serum-albümin/transferrin bağlanma; Lawrence 2016 fare-serumu; NTP 2016 Danimarka-kadın organotin raporu; Ichihara 2019 mesleki trimetiltin idrar-kan) | İn-vitro / bağlanma / hayvan-serumu / rapor | YOK — BMI/adiposite-izlemli prospektif kohort yok | ELENDİ (sonlanım yok) | Başlık/metadata düzeyi; Fig açılmadı |
| 5 | Q-E: Rantakokko vd. 2014, PMID 24899383 (Finlandiya 1997–1999, n=110 erkek-bebek, plasenta MBT/DBT/TBT/TPhT GC/MS, 0–18 ay ağırlık/boy/PI) | İnsan prospektif kohort (plasenta-matrisli) | KISMİ — kohort + adiposite VAR ama matris **plasenta** (serum DEĞİL) | SERUM-SÜTUNUNA TAŞINMADI (en-yakın-komşu, ayrı-satır) | REST metadata; Fig bu kayıtta açılmadı (detay `va174-organotin-kohort-av.md`'de) |

- **Dağılım ölçüsü:** uygulanamaz (arama kaydı; Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur (serum-TBT bazı + BMI-izlem bazı Fig ile kurulamadı)
- **Doz–yanıt (K4):** yok (aday kohort yok)
- **Zaman seyri:** yok (≥2-noktalı serum-TBT × BMI serisi yok)
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** uygulanamaz (aday yok; cursor yok — Q-A/Q-D tam-taranmış, Q-C ilk-25 kuralı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (figür açılmadı — kural gereği boş bırakıldı)
- **Supplement bayrağı özeti:** serum-kohort adayı yok → `hasSuppl` özeti yok
- **joint-count (EKLEMLİ, serum-sütunu):** **0 / taranan** (Q-A 2/2 elendi; Q-B 15'te üçlü yok; Q-C ilk-25'te üçlü yok)
- **AYRI sayım (bilgi amaçlı, kanıt sayılmaz):** plasenta-matrisli 1 (Rantakokko 2014) + in-vitro/bağlanma + hayvan-serumu (sayıma girmez)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 damgalı bu avda **serum-TBT + prospektif-kohort + BMI-izlem üçlüsünü taşıyan insan kohortu YOK — bulunamadı (0)**. En-yakın insan kanıtı plasenta-matrislidir (Rantakokko 2014, n=110, 0–3 ay ağırlık-kazanımı TBT-yüksek-vs-düşük β +0.024 kg/hafta p=0.024; 3–18 ay ve PI null) ve serum-kolunu doldurmaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) hitCount=2/15/75 kohort-sinyali DEĞİLDİR (çoğunluk hayvan/hücre + TBT/DBT kısaltma-çarpışması); (ii) plasenta-TBT sinyali serum-TBT kanıtı DEĞİLDİR (matris farkı; LOQ/2-ikamesi + balık-diyet karıştırıcısı bu kayıtta yeniden-hükme bağlanmadı); (iii) serum-albümin/transferrin bağlanma + insan-lenfosit in-vitro bulguları kohort-kanıtı DEĞİLDİR; (iv) 0 sayısı yokluk-kanıtı değil, bu strict kesişimde taranacak serum-adayı yok demektir.
- **MARUZİYET-TAVANI (uygulandı):** Uygulanacak serum-kohort kaydı yok. Fig doğrulanmadan `kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat` doldurulamaz → tavan işletilemedi → TASLAK. Toplam-kalay (NHANES total-Sn) ≠ speciye-TBT; deniz-ürünü/sediment düşüşü insan-serum-trendi sayılmadı; tek-nokta kan/idrar seri sayılmadı (bu kayıtta hükme bağlanmadı, aleyhte-satırda tutuldu).
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıtta serum-TBT + prospektif-kohort + BMI-izlemi birlikte verirse sayılır. Bu taramada aday yok → 0 eklemli; plasenta-kohort ayrı-satırda tutuldu, serum-sütununa taşınmadı.
- **Nedensellik etiketi (K6):** değerlendirilemez — gerekçe: eklemli serum Fig'i yok; başlık/metadata taraması nedensellik taşımaz.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı serum-veri yok (aday kohort yok).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda abstract cümlesi alınmadı. Q-E abstract-metni yalnızca matris-türü teyidi için metadata-düzeyinde görüldü, hüküm üretmedi.)
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) `TITLE_ABS` iç-içe sorgu gevşek eşleşebiliyor; başlık-dışı (özet/MeSH/tam-metin) serum-TBT × BMI birliktelikleri bu sorguda yakalanamaz (tek-görev kuralı gereği ek sorgu açılmadı); (2) Q-C 75 hitin ilk-25'i tarandı, kalan 50 başlık-düzeyinde taranmadı — tam-dışlama için tam-tarama gerekir (bu kaydın kapsamı dışında); (3) web-tamamlayıcı motor-kota-tükenmesiyle sessiz kaldı; (4) Fig/Supplement doğrulaması yok.
- **İstatistik sorunları:** joint-oran 0/taranan; CI/hesap yok; hitCount'lar gün-içi değişebilir (sorgu-anlık iz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + REST URL'leri + hitCount'lar + tarih yukarıda verbatim; aynı URL'ler yeniden çalıştırılabilir. Bağımsız tekrar yok.

## ALEYHTE VERİ (dolu) ⟵ *insan-kolu-boşluk hükmünü dengeleyen kayıtlar; hiçbiri bu kayıtta Fig-doğrulanmadı, tavan D4/E3*
- **A1 — Tinkov vd. 2019 derleme-cümlesi (önceki kayıt `va174-cozum-kohort-tekrar.md` #3):** "no epidemiologic studies have been performed to reveal the association between organotin exposure and obesity" — serum-kol boşluğuyla yön-uyumlu derleme-notu (Fig bu kayıtta açılmadı).
- **A2 — Blumberg/Heindel 2019 derleme-cümlesi (önceki kayıt #4):** "insufficient number of prospective cohort studies … that can be linked with obesity" — prospektif-kol yetersizliği notu (Fig bu kayıtta açılmadı).
- **A3 — Rantakokko 2014 yazar-ihtiyatı (Q-E metadata + önceki kayıt `va174-organotin-kohort-av.md`):** hayvan-deneylerindeki obesojenik dozlar katlarca yüksek + örneklem sınırlı (n=110, 18-ay-sonrası adiposite-rebound takibi yok, yalnız-erkek) — tek-plasenta-sinyalinin ihtiyat çerçevesi; serum-koluna taşınmaz.
- **A4 — NHANES speciye-panel yokluğu (önceki kayıt `va174-tbt-seri-biyomonitoring.md`):** NHANES rutin panelinde speciye organotin (TBT/DBT) yok; ölçülen toplam-kalay (NHANES 2011–2014 N=5.163, total-Sn saptanma %87,05 yetişkin / %91,29 çocuk, medyan 0,42 µg/L yetişkin) tür-ayrımı yapmaz → ulusal-serum-TBT serisi kurulamıyor.
- **A5 — Iowa idrar-çalışması zayıflığı (önceki kayıt, 2019, 50 örnekte DBT yalnızca 2/50; TBT plastik-kapta düşer):** bankalanmış idrarın TBT-biyobelirteci olarak zayıflığı → serum-dışı matrislerin tavanı.
- **A6 — NTP Danimarka-kadın organotin raporu 2016 (Q-C):** üreme-çağı kadınlarda organotin/total-kalay düzeyi raporu — adiposite-sonlanımı YOK → kohort-sütununa taşınmaz.
- **A7 — Mesleki trimetiltin idrar-kan çalışması 2019, PMID 30924213 (Q-C):** geri-dönüşüm işçilerinde idrar-trimetiltin ≈ kan-trimetiltin — mesleki-maruziyet köprüsü, BMI-izlemi YOK → kohort-sütununa taşınmaz.
- **A8 — Q-C insan-hücre/bağlanma kayıtları (Daniel 2026, Ruff 2023, Brown 2018, Lawrence 2018, Zendehcheshm 2026, Milanović 2026, Sun 2012):** in-vitro sitokin/bağlanma sinyalleri adiposite-kohortu DEĞİL → kohort-sütununa taşınmaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; serum-joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk-hükmü bu kayıtta verilmedi, yalnızca "bulunamadı" tarama-sonucu)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** YOK (bu avda serum-kohort adayı çıkmadı; en-yakın-komşu Rantakokko 2014 detayı `va174-organotin-kohort-av.md`'de mevcut, yeniden-okuma yapılmadı)
- **Açtığı veri açığı:** serum-TBT (kan/serum/plazma, speciye) ölçümü + prospektif BMI/yağ-kütlesi izlemi taşıyan insan kohortu + ≥2-noktalı ulusal serum-TBT serisi bu avda BULUNAMADI (Q-A 2 + Q-B 15 + Q-C ilk-25 + Q-E plasenta-komşu; serum-sütunu 0)

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/chunk/INDEX/peer/trap dosyasına dokunulmadı (toplama-only). Omurga (T258) yeniden okunmadı. Yalnızca bu yeni dosya yazıldı. Damga: 2026-11-06.*
