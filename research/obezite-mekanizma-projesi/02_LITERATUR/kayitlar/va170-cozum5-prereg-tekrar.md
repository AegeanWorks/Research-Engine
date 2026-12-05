# ÇALIŞMA KAYDI — VA-170 cozum5 prereg-tekrar (CRD-kayıtlı + R1-çözen-avı, TASLAK)

> T399 VA-170 cozum5 prereg-tekrar avı — tek-görev arama kaydı. Figür+supplement only; abstract asla veri değildir.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Durum: **TASLAK** (tam metin/Fig açılmadı → iddia üretmez).
> Kapsam kilidi: T390 (1533/1534/1535) + T383/T376/T369 kesitleri yeniden okunmadı, yeniden sayılmadı; aynı Fig'e ikinci sayı yazılmadı.
> Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap dosyasına dokunulmadı (toplama-only).

---

## KÜNYE

- **Başlık:** VA-170 preregistered-PFAS-tekrar avı — CRD-kayıtlı (PROSPERO) + R1-çözen-tekrar taraması
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (arama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (Fig/Tab açılmadı; `hasSupp` bayrağı REST-meta iz olarak alındı, içerik açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T399 VA-170-cozum5 prereg-tekrar worker
- **Arama damgası:** Europe PMC v6.9 + web, 2026-11-06 (tüm sorgular `resultType=core`, `pageSize=25`, `synonym=false`)

### Verbatim sorgular + REST URL + hitCount (2026-11-06)

- **Q-A (preregistered-TITLE_ABS, dar):** `TITLE_ABS:(PFAS AND preregistered)`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(PFAS%20AND%20preregistered)&format=json&pageSize=25&resultType=core`
  → **hitCount=0** (2026-11-06, core)
- **Q-B (PFAS + PROSPERO, geniş):** `(PFAS AND PROSPERO)`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(PFAS%20AND%20PROSPERO)&format=json&pageSize=25&resultType=core`
  → **hitCount=142** (2026-11-06, core; ilk-25 başlık/meta tarandı — çoğunluk full-text PROSPERO-geçişi + konu-dışı SRMA gürültüsü)
- **Q-C (PFAS + obesity + PROSPERO, hedef):** `(PFAS AND obesity AND PROSPERO)`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(PFAS%20AND%20obesity%20AND%20PROSPERO)&format=json&pageSize=25&resultType=core`
  → **hitCount=68** (2026-11-06, core; ilk-25 tarandı — ilgili: PPR1045988 + PMID 39716022 + PMID 40842908 + PMID 41261882 + PMID 39183960; kalanı konu-dışı)
- **Q-D (CRD-kayıt izi):** `(PFAS AND CRD420*)`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(PFAS%20AND%20CRD420*)&format=json&pageSize=25&resultType=core`
  → **hitCount=121** (2026-11-06, core; CRD-dizesi full-text PROSPERO-kayıt-geçişlerine çarpar — konu-dışı ağırlıklı)
- **Q-E (başlık-exact, kapsama-denetcisi):** `"Association between per- and polyfluoroalkyl substances exposure and childhood obesity"`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Association%20between%20per-%20and%20polyfluoroalkyl%20substances%20exposure%20and%20childhood%20obesity%22&format=json&pageSize=10&resultType=core`
  → **hitCount=1** (2026-11-06, core) = **PPR1045988** (Research Square preprint, 2025-07-02); hakemli sürüm (DOI 10.1186/s12982-025-00994-9, Discover Public Health 2025-10-06) Europe PMC'de **YOK** (indeks-açığı, 2026-11-06)
- **Q-F (umbrella-kolu):** `(PFAS AND obesity AND umbrella)`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(PFAS%20AND%20obesity%20AND%20umbrella)&format=json&pageSize=25&resultType=core`
  → **hitCount=66** (2026-11-06, core; ilk-25 tarandı — ilgili tek kayıt PPR1045988; kalanı konu-dışı/derleme-gürültüsü)
- **Q-G (Registered-Report-kolu):** `(PFAS AND "Registered Report")`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(PFAS%20AND%20%22Registered%20Report%22)&format=json&pageSize=25&resultType=core`
  → **hitCount=5** (2026-11-06, core): 41493372 (birth-cohort protokolü) + 40239196 (serum-PFAS-düşürme müdahalesi) + 40262139 (itfaiyeci-kohort protokolü) + 41216009 (zoonoz-seroprevalans) + 34662287 (RECOVER-SARS-CoV-2 protokolü) — **PFAS-obezite joint 0**
- **Q-H (tekil-doğrulama):** `EXT_ID:39716022`
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39716022&format=json&resultType=core`
  → **hitCount=1** (2026-11-06, core) = Bennett 2025 Obes Rev (PMCID PMC11964800, açık erişim, `hasSuppl=Y`); PROSPERO kaydı **CRD42022339993** (kayıt-meta izi; içerik açılmadı)
- **Q-I (tekil-doğrulama):** `EXT_ID:34766696 OR EXT_ID:37907715` eşdeğeri bu turda yeniden çekilmedi (T383/T376-kesiti → kesit-ayrımı gereği YENİDEN-SAYILMADI; mevcut CRD kayıtları: CRD42020173299 + CRD42022312862, iddia-defteri 1509/1481 çıpası).
- **Web-izi (2026-11-06):** PROSPERO `CRD42021229964` (Frigerio, prenatal/çocukluk-PFAS → çocukluk-obezitesi; kayıt 2021-02-15) + `CRD42024537809` (Brataatmaja umbrella, 2025; preprint PPR1045988 + hakemli DOI 10.1186/s12982-025-00994-9 ile çift-doğrulandı) + `CRD42022339993` (Bennett Q-H ile doğrulandı) + `CRD42022369711` (PFAS-glisemi/diyabet SRMA, adipozite-dışı → kapsam-dışı). Web-özet sayıları VERİ-dışı izdir (abstract-hüküm YOK).

## SINIFLANDIRMA

- **D kodu:** D0 — arama kaydı (tek çalışma sınıflaması yok; TASLAK)
- **E kodu:** — · **Gerekçe:** doz yok; oran hesaplanmadı (Fig açılmadı)
- **İlgili katman(lar):** L-taraması (VA-170 PFAS ekseni, prereg-kolu)
- **İlgili hipotez kartı/kartları:** — (joint doğrulanmadı → kart bağlanmadı; omurga kilidi)
- **Rakip model bağlantısı:** —
- **K1:** Bu kayıt arama-dizelerinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi; abstract cümlesi VERİ'ye girmedi.

## TASARIM

- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `resultType=core` + web PROSPERO/DOI doğrulaması
- **n:** toplam taranan Q-A..Q-G pencereleri (ilk-25'lik dilimler; cursor yok) ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı, 2026-11-06)
- **Maruziyet / müdahale:** — (PFAS; legacy + yeni-nesil ayrımı Fig-dışı yapılamaz)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** CRD-kayıtlı-PFAS-adipozite tekrarı + R1-çözen-tekrar sayısı (Fig-düzeyi; kayıt-meta + Fig/Supplement ile doğrulanmış)
- **Ölçüm yöntemi:** başlık + REST metadata (`inPMC`, `isOpenAccess`, `hasPDF`, `hasSuppl`, `pubType`) + PROSPERO-CRD kayıt-varlığı — abstract okunmadı, Fig/Tab açılmadı
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz; bu kaydın sonlanımı = kayıt-varlığı sayımıdır)
- **Omurga kilidi:** VA-170 omurgası (T390 + T383/T376/T369 kesitleri) YENİDEN OKUNMADI; kesit-tekrarı çözüm-kanıtı DEĞİL.

### Tasarım kontrol listesi

- Hayvan/hücre listesi uygulanamaz (arama kaydı).
- Kural: **figür+supplement only; abstract asla veri değildir** → abstracttan gelen hiçbir cümle/sayı veri sayılmadı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Q-A dar (preregistered-TITLE_ABS) | **hitCount=0** | Europe PMC REST, 2026-11-06, core |
| Q-B geniş (PFAS+PROSPERO) | **hitCount=142** (ilk-25 tarandı, PFAS-obezite joint Fig 0) | aynı gün, core |
| Q-C hedef (PFAS+obesity+PROSPERO) | **hitCount=68** (ilk-25 tarandı; ilgili 5 kayıt meta-düzeyde, Fig açılmadı) | aynı gün, core |
| Q-D CRD-izi (PFAS+CRD420*) | **hitCount=121** (konu-dışı ağırlıklı, Fig 0) | aynı gün, core |
| Q-E exact-başlık (umbrella) | **hitCount=1** = PPR1045988 preprint; hakemli sürüm Europe PMC'de YOK | aynı gün, core |
| Q-F umbrella-kolu | **hitCount=66** (ilgili 1: PPR1045988; Fig 0) | aynı gün, core |
| Q-G Registered-Report-kolu | **hitCount=5** (PFAS-obezite joint 0) | aynı gün, core |
| Q-H Bennett-tekil (39716022) | **hitCount=1** (CRD42022339993 meta-izi; Fig açılmadı) | aynı gün, core |
| CRD-kayıtlı-PFAS-adipozite tekrarı (Fig-düzeyi) | **0 doğrulanmış (TASLAK aday 2: ikinci-derece)** | bu tur, Fig açılmadı |
| R1-çözen birincil-tekrar (Fig-düzeyi) | **0** | bu tur, Fig açılmadı |
| Registered-Report Stage-1/2 PFAS-obezite joint | **0/5** | Q-G |

### Q-C ilk-25 ekranı (REST başlık/meta; Fig-hükmü YOK, TASLAK)

- Sınıf etiketleri: `CRD-İZ` = PROSPERO-CRD ile eşleşen PFAS-adipozite kaydı (Fig-doğrulamasız); `PROTOKOL` = PFAS-kohort/müdahale protokolü (adipozite-joint Fig YOK); `KONU-DIŞI` = full-text PROSPERO-geçişi / farklı sonlanım
- PPR1045988 (2025, preprint) — umbrella-review, CRD42024537809 → `CRD-İZ` (hakemli-sürüm Europe PMC-dışı; Fig açılmadı → TASLAK)
- PMID 39716022 (2025, OA, hasSuppl=Y) — Bennett kilo-kaybı/glisemi SRMA, CRD42022339993 → `CRD-İZ` (sonlanım kilo-kaybı/regain + glisemi; insidans-obezite DEĞİL → ayrı-satır; Fig açılmadı → TASLAK)
- PMID 40842908 (2025) — Kaplan Healthy Start maternal-PFAS × GWG (birincil kohort, derleme DEĞİL) → `PROTOKOL-dışı` (prereg-kolu değil; Fig açılmadı)
- PMID 41261882 (2026) — ilk-1000-gün obezite-risk derlemesi (PFAS-özgül DEĞİL) → `KONU-DIŞI`
- PMID 39183960 (2024) — umbrella-review (çevresel-maruziyet × insan-sağlığı, PFAS-alt-kümesi) → `KONU-DIŞI` (PFAS-adipozite CRD-izi YOK)
- Kalan ~20 kayıt: tiroid/semen/endometriozis/IBD/MASLD/osteoporoz/aşı/enfeksiyon SRMA'ları → `KONU-DIŞI` (PFAS-adipozite joint YOK)
- Özet: `CRD-İZ`=2/25 (PPR1045988 + 39716022, ikisi de Fig-doğrulamasız TASLAK) + `KONU-DIŞI`=~23/25

### EKLEMLİ-satır (ayrı tutulur) — CRD-kayıtlı + R1-çözen = 0

- CRD-kayıtlı-PFAS-adipozite tekrarı (Fig-düzeyi, T383/T376/T369-dışı): **bu pencerede doğrulanmış 0; TASLAK aday 2 (ikinci-derece)** — (i) Brataatmaja 2025 umbrella CRD42024537809 (5 SRMA/4 meta-analiz sentezi; yeni birincil Fig YOK → ikinci-derece; hakemli-sürüm Europe PMC-dışı + Fig açılmadı); (ii) Bennett 2025 SRMA CRD42022339993 (6 makalelik kilo-kaybı sorusu; sonlanım insidans-obezite DEĞİL → ayrı-satır; Fig açılmadı).
- **R1-ÇÖZEN (uygulandı):** R1 = rezidüel-konfounder-ayar-tavanı (diyet/SES/parite-ayarlı-ama-rezidüel + tek-spot ICC-~-0.22 + enrichment; va170-cozum4-k5a §37 çıpası). R1-çözen-tekrar = R1'i validasyonlu-tasarımda çözen YENİ birincil Fig gerektirir. İki TASLAK aday da ikinci-derece/ayrı-sonlanımlıdır (yeni birincil R1-ayarlı kohort Fig YOK) → **R1-çözen = 0**.
- **İKAME-TAVANI (uygulandı):** Legacy PFAS düşüşü → yeni-nesil güvenli okuması YASAK (va170-genx "bulunamadı" korunur; bu kayıtta Fig açılmadı → tavan kalkmadı).
- **EKLEMLİ≠AYRI (uygulandı):** CRD-kaydı-varlığı Fig-kanıtı DEĞİLDİR; derleme-içi yön-özeti joint sayılmaz.

- **Dağılım ölçüsü:** — (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı → TASLAK tavanı korunur
- **Doz–yanıt (K4):** değerlendirilemedi (Fig okunmadı)
- **Zaman seyri:** değerlendirilemedi (Fig okunmadı)
- **Etki büyüklüğü (standardize):** yok (abstract-özet sayıları VERİ-dışı izdir, tabloya girmez)
- **Dropout / kayıp veri:** uygulanamaz (arama kaydı)
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** Brataatmaja-özet yön-izleri + Bennett-regain-izi + Q-C-kalan SRMA yön-izleri — tamamı özet-düzeyi iz, VERİ tablosuna girmez

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** 2026-11-06 damgalı 7 sorguda CRD-kayıtlı-PFAS-adipozite izi META-düzeyde 2 TASLAK aday verir (CRD42024537809 umbrella + CRD42022339993 kilo-kaybı-SRMA); Fig-düzeyinde doğrulanmış CRD-kayıtlı tekrar **0**, R1-çözen birincil tekrar **0**, Registered-Report joint **0/5**.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** 2 TASLAK aday PFAS-sürücü kanıtı DEĞİLDİR (Fig-dışı); CRD-kaydı-varlığı etki-kanıtı DEĞİLDİR; hitCount'lar (142/68/121/66/5) kanıt-sayısı değildir; preprint-varlığı hakemli-Fig-kanıtı değildir.
- **MARUZİYET/R1-TAVANI (uygulandı):** Uygulanacak Fig kaydı yok. `kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat` doldurulamaz → TASLAK. R1 (diyet/SES/parite-rezidüel + tek-spot + enrichment) bu turda çözülmedi → tavan sürer.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde CRD-kayıt + R1-ayarlı-PFAS-adipozite Fig'i birlikte verirse sayılır. Bu taramada doğrulanmış aday yok → **CRD+R1-joint-count 0 (TASLAK aday 2, ikinci-derece/ayrı-sonlanım)**.
- **Nedensellik etiketi (K6):** değerlendirilemez / `hüküm yok` — gerekçe: eklemli Fig yok; başlık/meta taraması nedensellik taşımaz.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif-ayrıştırıcı Fig açılmadı).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## REVİVAL-KRİTERİ (dolu — T390/1535 çıpası)

- **VA-170 revival-kriteri (operasyonel):** `ön-kayıtlı-PFAS-tekrarı + R1-çözen` — (a) PROSPERO-CRD-kayıtlı YENİ PFAS-adipozite Fig-düzeyi tekrar (T383/T376/T369-kesitleri-dışı) + (b) R1-çözen validasyonlu-tasarım (R1-rezidüel + tek-spot-ICC + enrichment tavanlarını çözen birincil kohort Fig'i). Kaynak-çıpası: T390 §8 falsifikatör + iddia 1535 ("Revival: ön-kayıtlı-PFAS-tekrarı + R1-çözen").
- **Bu turun testi:** (a) CRD-kayıtlı-tekrar = META-düzeyde 2 TASLAK aday VAR ama Fig-düzeyi 0 (Brataatmaja ikinci-derece + Bennett ayrı-sonlanım; ikisi de T383/T376/T369-dışı AMA Fig-açılmadı); (b) R1-çözen = 0 (yeni birincil R1-ayarlı kohort Fig YOK).
- **Hüküm (arama-kaydı düzeyi, iddia DEĞİL):** revival **ATEŞLENMEDİ** — (a)-kısmi + (b)-yok → AJAR-sürer yönünde iz; falsifikatör tetiklenmedi (yeni-null/karışık Fig YOK, yeni-veri Fig-düzeyinde YOK).

## ALEYHTE-VERİ (dolu — sürücü-tezine karşı Fig-kayıt çıpaları)

> Aşağıdaki satırlar bu turda YENİDEN OKUNMADI; mevcut Fig-düzeyi kayıtların yön-çıplarıdır (aynı Fig'e ikinci iddia YOK; abstract-hüküm YOK).

| # | Kayıt (çıpa) | PMID / CRD | Tasarım-özeti | Yön (sürücü-aleyhine) |
|---|---|---|---|---|
| A1 | va170-cozum-k5b-null (Hartman 2017) | PMID 28128969 / — | ALSPAC kız N=359, prenatal-serum → 9-yaş-DXA, 4/4 primer-%BF null | NULL (yeni-nesil-vekil PFHxS/PFNA dahil tüm-null) |
| A2 | Stratakis-meta (T383/1509 çıpası) | PMID 34766696 / CRD42020173299 | Preregistereli prenatal-PFAS × çocukluk-BMI-z meta | NULL/sıkı-sıfır (preregistereli-tavan) |
| A3 | Frangione-meta (T376/1481 çıpası) | PMID 37907715 / CRD42022312862 | Preregistereli PFAS × pediatrik-adipozite meta | TERS (postnatal-invers ağırlıklı) |
| A4 | Wu-2024 mixture (K5b §93 çıpası) | PMID 38402937 / — | N=13921 mixture, OR ~0.63 yön-izi | TERS (kapalı-erişim TASLAK-şerhli) |
| A5 | Nielsen-2026 Faroe (K5b §93 çıpası) | PMID 42002200 / — | Prospektif prenatal+çocukluk → 9-yaş-yağ-dağılımı | TERS (erişim-kısıtlı-şerhli) |
| A6 | Bennett-2025 SRMA (Q-H, TASLAK) | PMID 39716022 / CRD42022339993 | CRD-kayıtlı kilo-kaybı-SRMA (6 makale; Fig açılmadı) | AYRI-SATIR (regain-izi insidans-kanıtı DEĞİL) |
| A7 | Brataatmaja-2025 umbrella (Q-E, TASLAK) | PPR1045988 / CRD42024537809 | CRD-kayıtlı 5-SRMA sentezi (yeni birincil Fig YOK) | KARMA (prenatal-tutarsız + postnatal-invers-ağırlık; Fig-dışı-iz) |

- **ÖLDÜRÜR (bu aleyhte-set doğruysa, grup-düzeyinde):** tek-yönlü-PFAS-sürücüsü (prenatal→çocukluk-adipozite genellemesi A1+A2 ile + yeni-nesil-vekil A1 ile + mixture-tavanı A3/A4 ile sınırlanır).
- **ÖLDÜREMEZ (bu set öldüremez):** R1-tam-temizliği (rezidüel + ICC + enrichment borçları A1–A5'te açık) + GenX-insan-kohortu (va170-genx "bulunamadı" sürer) + bireysel-dağılım heterojenitesi (waterfall/SD borcu açık).
- **Öz-eleştiri:** A4 kapalı-erişim + A5 erişim-kısıtlı + A6/A7 TASLAK (Fig-açılmadı) → aleyhte-setin bu turdaki YENİ katkısı meta-düzeyi-izdir, Fig-hükmü değildir.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** (1) Q-B/Q-D geniş-sorgular full-text PROSPERO-geçişi + konu-dışı SRMA gürültüsü taşır (142/121 hit kanıt-sayısı değildir); (2) Fig/supplement doğrulaması YOK → TASLAK + K12f; (3) hakemli-umbrella Europe PMC-dışı (indeks-açığı 2026-11-06); (4) T383/T376/T369-kesitleri kesit-ayrımı gereği yeniden sayılmadı.
- **İstatistik sorunları:** joint-oran 0 (TASLAK aday 2, ikinci-derece/ayrı-sonlanım); CI/hesap yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih (2026-11-06) + Q-C ilk-25 listesi yukarıda; aynı URL'ler yeniden çalıştırılabilir. Bağımsız Fig-tekrarı yok.
- **Omurga kilidi:** VA-170 omurgası yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler (TASLAK aday, Fig-düzeyi):** Brataatmaja 2025 hakemli-sürüm (DOI 10.1186/s12982-025-00994-9, CRD42024537809; JBI-tablosu + PRISMA-akışı + dahil-5-SRMA listesi Fig/Tab-düzeyinde) + Bennett 2025 PMC11964800 (CRD42022339993; dahil-6-makale tablosu + PFAS-regain Fig/Tab + risk-of-bias sayfası).
- **Açtığı veri açığı:** CRD-kayıtlı + R1-çözen BİRİNCİL PFAS-adipozite kohort Fig'i (tekrarlı-ölçümlü maruziyet + pre-kayıtlı-eşik + R1-tam-ayarı + GenX-vekil-dışı panel) hâlâ literatürde gösterilmedi.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va170 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
