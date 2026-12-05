# VA-192 — Uniform maternal üçgen taraması (sezaryen / emzirme / maternal-obezite / GWG + offspring-adiposite + prospektif/kohort/sibling)

> **DURUM: TASLAK** — tek arama dizesi ile tarandı (REST hitCount alındı, ilk 100 başlık/özet triyajı); tam metin / Figür / supplement açılmadı; iddia üretmez.
> **Kural:** figures+supplements only → abstract/metinden sayı alınmadı; VERİ'ye yalnızca Fig/Tab/supplement sayısı girer. Bu geçişte Fig açılmadığı için VERİ = prospective-YOK.
> **ÜÇGEN-TAVANI:** sibling-siz pozitif ≠ nedensel. Aşağıdaki her aday-satırda ayrı ayrı işletildi.
> **Omurga:** 12 mevcut va192-*.md bağlam-çıpa; yeniden okunmadı, aynı Fig'e yeni sayı yazılmadı.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-04). Bu dosya TEK arama-dizesi taramasıdır.

---

## TAM SORGU (tek dize, aynen — T355 L2)

```
TITLE_ABS:((cesarean OR breastfeeding OR "maternal obesity" OR "gestational weight gain") AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity OR adiposity OR BMI) AND TITLE_ABS:(prospective OR cohort OR sibling))
```

## ÇAĞRI

- **Veritabanı:** Europe PMC REST (`resultType=core`)
- **Endpoint (tek dize, literal-nested):** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28cesarean%20OR%20breastfeeding%20OR%20%22maternal%20obesity%22%20OR%20%22gestational%20weight%20gain%22%29%20AND%20TITLE_ABS%3A%28offspring%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20adiposity%20OR%20BMI%29%20AND%20TITLE_ABS%3A%28prospective%20OR%20cohort%20OR%20sibling%29%29&format=json&pageSize=100&resultType=core`
- **Tarih damgası:** 2026-11-04
- **hitCount:** **589** (pageSize=1 çekiş + pageSize=100 ilk-dilim aynı sorgu; `nextCursorMark` zinciri mevcut, bu turda 1. dilim + başlık-triyajı kullanıldı)
- **Kayıt:** `02_LITERATUR/kayitlar/va192-uniform-maternal-ucgen.md`
- **Not:** Bu dosyada YALNIZCA yukarıdaki tek dize çalıştırıldı. K5/K5b/L1/L3 bu dosyada ÇALIŞTIRILMADI. Bu tarama iddia-defterine iddia YAZMAZ. Ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE

- **Başlık:** VA-192 uniform maternal-üçgen taraması — sezaryen / emzirme / maternal-obezite / GWG → offspring-obezite/adiposite/BMI (prospektif/kohort/sibling)
- **Yazarlar / yıl / dergi:** yok (tarama kaydı; özgün veri yok)
- **DOI / PMID:** yok (aday PMID'ler §ADAYLAR'da listeli, Fig-borcu)
- **Tam metne erişildi mi:** hayır (yalnızca REST özeti + başlık/özet triyajı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature swarm worker, round T355 VA-192

## SINIFLANDIRMA

- **D kodu:** D0 (uniform tarama; özgün veri yok — öneri, ana oturum hükmeder)
- **E kodu:** uygulanamaz · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** L-işaretlenmedi (Fig-verisi yok; hedef L1-fenotip + L9-gelişimsel-pencere adayı)
- **İlgili hipotez kartı/kartları:** yok (ana oturum atar)
- **Rakip model bağlantısı:** M-OBS adayı (gözlemsel üçgen; sibling-şartı sağlanmadan nedensel okunamaz)

## TASARIM

- **Model sistemi:** insan popülasyonu hedeflendi (anne-maruziyeti + offspring ≥2y-adiposite izlemi; prospektif-erken-yaşam tanımı §0-T355)
- **n:** toplam — (hitCount 589 tarama-havuzu; Fig-düzeyinde n çıkarılmadı) ; grup başına — ; **biyolojik replikat** — / teknik replikat —
- **Süre:** hedef ≥2y izlem (prospektif); bu turda Fig ile doğrulanmadı
- **Maruziyet / müdahale:** üçgen-kollar: (a) sezaryen, (b) emzirme (ever/süre/eksklüzivite), (c) maternal-obezite / pre-pregnancy-BMI, (d) gestasyonel-kilo-alımı (GWG)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** — (Fig açılmadı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** offspring-obezite / adiposite / BMI (hedeflenen: doğrudan yağ-kütlesi / %yağ / skinfold / DXA / BIA dahil; BMI-z vekili tavanlı)
- **Ölçüm yöntemi:** hedef Fig/Supplement ölçümü bu turda açılmadı
- **Kayıt (registry) no ve protokol uyumu:** (K9) değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3): uygulanamaz (insan-üçgen hedefi; Fig yok)
Hücre çalışması ise (§3.4): uygulanamaz

---

## ADAYLAR (sorgu-dili 589; ilk-100 başlık/özet triyajı; Fig açılmadı — sayı VERİ sayılmaz)

> Triyaj-notu (ilk-100, başlık+özet anahtar-kelime): `gestational weight`=55, `maternal obesity`=47, `maternal BMI`=31, `breastfeeding`=11, `cesarean`=6, `sibling`=4. Başlığında cesarean/breastfeeding geçen 7 kayıt aşağıda; maternal/GWG kolu ilk-dilimde baskın. Hiçbirinde Fig/Tab açılmadı → hepsi Fig-borcu.

### R1. Yun vd. 2026 — maternal-obezite/GWG ↔ metabolit ↔ çocukluk-obezitesi (prospektif doğum-kohortu; Fig-borcu)
- **Başlık:** Metabolites co-correlating with maternal obesity and gestational weight gain and offspring childhood obesity: a prospective birth cohort study.
- **PMID:** 42462817 · **PMCID:** PMC-aynalı (`inPMC Y`, `hasSuppl Y`) · **Yıl:** 2026
- **ARAMA-KAPSAMI:** sorgu-hiti (ilk-dilim). Tam-metin: HAYIR (bu turda açılmadı). Fig kontrolü: YAPILAMADI (borç). Sayılar VERİ değil.
- **ÜÇGEN-TAVANI (bu satır):** prospektif-pozitif gelse bile sibling-siz nedensel okunamaz; metabolit-aracılığı mekanizma-kanıtı DEĞİL (ölçüm-yokluğunda).

### R2. Huang vd. 2026 — pre-pregnancy-BMI → erken-çocukluk adiposite-trajektorisi (Taiwan doğum-kohortu, longitudinal; Fig-borcu)
- **Başlık:** Maternal pre-pregnancy BMI and early childhood adiposity trajectories: longitudinal evidence from the Taiwan birth cohort study.
- **PMID:** 41832455 · **PMCID:** aynalı (`inPMC Y`, `hasSuppl Y`) · **Yıl:** 2026
- **ARAMA-KAPSAMI:** sorgu-hiti. Tam-metin: HAYIR. Fig-borcu.
- **ÜÇGEN-TAVANI (bu satır):** trajektori-pozitifi sibling-siz programlama-kanıtı DEĞİL; paylaşılan-genetik/çevre tavanı aşılamaz.

### R3. Escudero-Marin vd. 2026 — maternal-overweight/obezite + PUFA → 8.5y-çocuk vücut-kompozisyonu (PREOBE; Fig-borcu)
- **Başlık:** Maternal Overweight/Obesity and Polyunsaturated Fatty Acid Status During Pregnancy Are Associated with Offspring Body Composition at 8.5 Years: Findings from the PREOBE Study.
- **PMID:** 42943024 · (`inPMC Y`, `hasSuppl Y`)
- **ARAMA-KAPSAMI:** sorgu-hiti. Tam-metin: HAYIR. Fig-borcu.
- **ÜÇGEN-TAVANI (bu satır):** 8.5y-kompozisyon-pozitifi sibling-siz nedensel DEĞİL; PUFA-karışması + postnatal-diyet tavanı duruyor.

### R4. 2024 — emzirme, maternal pre-pregnancy-durum ↔ 30y-offspring-kompozisyon moderasyonu (Fig-borcu)
- **Başlık:** Breastfeeding moderates the association of maternal pre-pregnancy nutritional status with offspring body composition at 30 years.
- **PMID:** 38487898
- **ARAMA-KAPSAMI:** sorgu-hiti (breastfeeding-kolu). Tam-metin: HAYIR. Fig-borcu.
- **ÜÇGEN-TAVANI (bu satır):** moderasyon-pozitifi sibling-siz emzirme-koruması-kanıtı DEĞİL; SES-seçilim tavanı (Colen-benzeri çöküş olasılığı) açık.

### R5. 2025 — insan-anne-sütü miRNA: emzirilen-çocuk + maternal-obezite ↔ offspring-obezite (Fig-borcu)
- **Başlık:** Human Breast Milk miRNAs: Investigation of Association Between Breastfeeding Children and Maternal Obesity in Obesity Development in Offspring.
- **PMID:** 41300824
- **ARAMA-KAPSAMI:** sorgu-hiti (emzirme+maternal-kesişimi). Tam-metin: HAYIR. Fig-borcu.
- **ÜÇGEN-TAVANI (bu satır):** miRNA-ilişkisi sibling-siz mekanizma-kanıtı DEĞİL; süt-kompozisyonu maruziyet-vekilidir, nedensellik taşımaz.

### R6. Interpregnancy-kilo-değişimi → 2y-offspring-kilo/obezite (within-mother-bitişik, sibling-tasarım ADayı; Fig-borcu)
- **Başlık:** Interpregnancy maternal weight change is not associated with offspring weight and obesity at age 2 years.
- **PMID:** 38872055 (başlık/özette `sibling` geçen 4 kayıttan biri değil; within-mother tasarımıyla sibling-mantığına en-yakın triyaj-işareti)
- **ARAMA-KAPSAMI:** sorgu-hiti. Tam-metin: HAYIR. Fig-borcu. Yön-işareti başlıktan null-görünümlü (abstract-sayısı VERİ değil).
- **ÜÇGEN-TAVANI (bu satır):** within-mother-null bile tek-başına kapatıcı DEĞİL (2y-sonlanım + Fig-borcu); sibling-pozitif-gelseydi de tek-kohort nedensellik-şartı tamamlanmaz.

### R7. Bird vd. 2026 — maternal-adiposite → emzirme-başlatma/süre (Southampton; maruziyet-tersi kol; Fig-borcu)
- **Başlık:** The Association Between Maternal Adiposity and Breastfeeding Initiation and Duration: Evidence from the Southampton Women's Survey.
- **PMID:** 41511628
- **ARAMA-KAPSAMI:** sorgu-hiti. Tam-metin: HAYIR. Fig-borcu. Sonlanım emzirme-davranışı (offspring-adiposite YOK) → üçgen-sonlanım-koluna GİRMEZ (elendi, sayı YOK).
- **ÜÇGEN-TAVANI (bu satır):** maruziyet-tersi-ilişki offspring-nedenselliği DEĞİL; ters-yön (adiposite→emzirememe) tavanı örneği.

### Diğer sorgu-hitleri (tek-tek açılmadı, sayı YAZILMADI)
- İlk-100 dışı 489 kayıt + ilk-100'deki kalan ~93 kayıt (GWG-ağırlıklı 2026 kohortları, kardiyovasküler/mortalite/epilepsi/bipolar/uyku-apnesi offspring-sonlanımlı kayıtlar dahil) Fig-kontrolü yapılmadan VERİ'ye alınmadı. Sibling-kelimesi geçen diğer 3 kayıt (kardiyovasküler/mortalite odaklı) adiposite-sonlanımlı DEĞİL (bu üçgenin dışında).
- Kural gereği abstract-only / konu-dışı / Fig-açılmamış kayıtlara Fig-sayısı YAZILMADI.

---

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| prospektif-üçgen Fig-sayısı (sezaryen / emzirme / maternal-obezite / GWG → offspring-obezite/adiposite/BMI, sibling-etiketli) | — | — | — | — | — | prospective-YOK |

- **Dağılım ölçüsü:** belirtilmemiş (Fig açılmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) yok (Fig-borcu)
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü — (hedef ≥2y; Fig-doğrulamasız)
- **Etki büyüklüğü (standardize):** hesaplanamadı
- **Dropout / kayıp veri:** — % ; nasıl ele alınmış —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (Fig açılmadı)
- **Prospektif-hüküm:** **prospective-YOK (Fig-düzeyinde)** — bu uniform geçişte Fig/Supplement ile doğrulanmış prospektif-üçgen sayısı yoktur. Başlık/özet-triajındaki prospektif/kohort-işaretleri (ilk-100'de ~99 kayıtta `prospective`/`cohort` sözcüğü) VERİ sayılmaz.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Tek-dize taraması 589 hit döndürüyor; ilk-100 triyajı üçgenin dört kolunu da başlık/özet-düzeyinde kapsıyor (GWG-baskın, sibling-sinyali zayıf: 4/100). Fig-düzeyinde doğrulanmış prospektif-üçgen sayısı bu dosyada SIFIRDIR.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** 589 hit "literatürde bu kadar kanıt var" DEMEK DEĞİLDİR (yüksek-geri-dönüşlü TITLE_ABS OR-genişlemesi; çoğu maternal/GWG-ağırlıklı 2026 kohortu, bir kısmı adiposite-dışı sonlanımlı). Sibling-siz kohort-pozitifi (R1–R5 tipi) programlama/emzirme-koruması/sezaryen-etkisi kanıtı DEĞİLDİR.
- **ÜÇGEN-TAVANI (genel):** sezaryen / emzirme / maternal-tek-kol pozitifliği sibling-sabit-etki (veya eşdeğer within-family / Mendelian-triangülasyon) olmadan nedensel okunamaz. Bu tavan R1–R7'nin HER satırına işletildi (yukarıda satır-başında).
- **Nedensellik etiketi (K6):** KORELE bile değil — veri yok (TASLAK) · **Gerekçe:** Fig/Supplement sayısı yok; sibling-ayrıştırması Fig-düzeyinde doğrulanmadı; tek-arama-triyajı nedensellik kuramaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (Fig-verisi yok) ; ayrıştırıcı veri var mı hayır (Fig-borcu; R7 ters-yön-uyarısı yalnızca tasarım-notudur, sayı DEĞİL).
- **İnsana çeviri mesafesi:** değerlendirilemedi (Fig-verisi yok).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** yok (bu turda tam-metin açılmadı; aday R1–R6 yazar-iddiaları VERİ sayılmaz, buraya alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** TASLAK — tam metin/Figür/supplement okunmadı; tek-arama-dizesi kısıtı (TITLE_ABS OR-genişlemesi düşük-özgüllük); ilk-100-dışı 489 kayıt triyajlanmadı; omurga-12 yeniden okunmadı (bilerek).
- **İstatistik sorunları:** yok (sayı yok; hitCount güç-kanıtı DEĞİL).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bilinmiyor (Fig-borcu).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı — ; etki büyüklüğü tekrarda — (Fig-borcu; sibling-tekrarı Stage-3'e borç).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez — ana oturum doldurur; iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** R1 (PMID 42462817, hasSuppl Y) + R2 (PMID 41832455, hasSuppl Y) + R3 (PMID 42943024, hasSuppl Y) Fig/Supplement-doğrulaması için tam-metin sırasına önerilir (bu turun kapsamı dışı); R6 (PMID 38872055) within-mother/sibling-mantığı Fig-kontrolüne önerilir
- **Açtığı veri açığı:** sibling-sabit-etkili + doğrudan-adiposite-ölçümlü (DXA/BIA/skinfold) prospektif-üçgen Fig/Supplement boşluğu — bu uniform geçişte doldurulamadı
- **Fig-borcu:** R1–R6 tam-metin + Fig/Tab + supplement (hasSuppl Y olanlar öncelikli); R7 üçgen-dışı (borç DEĞİL, elendi)

(End of file — T355-VA192-L2, 2026-11-04, hitCount=589, TASLAK, prospective-YOK)
