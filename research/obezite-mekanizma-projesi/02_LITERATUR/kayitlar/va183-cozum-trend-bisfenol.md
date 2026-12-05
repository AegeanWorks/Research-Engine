# VA-183 ÇÖZÜM — Bisfenol Trend Güncelleme (T367 AJAR)

> T367 swarm işçisi — tek sorgu kaydı. Figür+supplement only; abstract asla kullanılmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Durum: **TASLAK** (tam metin/figür doğrulanmadı → iddia üretmez).

---

## KÜNYE
- **Başlık:** VA-183 bisfenol trend update — joint (trend ∩ obesity/BMI) taraması
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (aşağıda 25 PMID listesi)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (yalnızca REST `hasSuppl` bayrağı tarandı; içerik açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T367-literatür-swarm (VA-183)
- **Arama dizesi (verbatim, tek sorgu):** `TITLE_ABS:(bisphenol AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(bisphenol%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25&resultType=core`
- **hitCount:** 37
- **REST tarihi:** 2026-11-04 (Europe PMC v6.9)
- **Not:** Europe PMC `TITLE_ABS` iç-içe yazım gevşek parse ediliyor; dönen başlıkların çoğu üç bloğu birden başlıkta taşımıyor → ham hitCount şişik; joint hükmü yalnızca başlık-strict + fig/supplement gerektirir (aşağıda).

## SINIFLANDIRMA
- **D kodu:** D0 — arama kaydı (tek çalışma sınıflaması yok; TASLAK)
- **E kodu:** — · **Gerekçe:** doz yok; oran hesaplanmadı
- **İlgili katman(lar):** L-taraması (VA-183 bisfenol ekseni, trend kolu)
- **İlgili hipotez kartı/kartları:** — (joint yok → kart bağlanmadı)
- **Rakip model bağlantısı:** —

## TASARIM
- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `resultType=core`
- **n:** toplam 37 ; taranan 25 ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı)
- **Maruziyet / müdahale:** — (bisfenol; ikame dahil başlıkta görüldü)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** joint-count = başlıkta üç bloğu birden taşıyan + figür/supplementte trend ∩ obesity/BMI'yi EKLEMLİ veren kayıt sayısı
- **Ölçüm yöntemi:** başlık + REST metadata (`hasSuppl`, `hasPDF`, `inPMC`) — abstract okunmadı
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı).
- Kural: **figür+supplement only; abstract asla veri değildir** → aşağıda abstracttan gelen hiçbir cümle veri sayılmadı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | PMID | Yıl | Başlık (kısaltılmış) | hasSuppl | Trend? (başlık) | Obesity/BMI? (başlık) | EKLEMLİ? |
|---|---|---|---|---|---|---|---|
| 1 | 41232288 | 2025 | BPA/BPF/BPS metabolic burden temporal 2000–2024 | N | VAR (temporal) | yok (metabolic ≠ obesity/BMI) | HAYIR (ayrı: trend-kolu, İKAME ilgili) |
| 2 | 40246489 | 2025 | EDC adipose tissue + obesity | N | yok | VAR | HAYIR (ayrı: bag-kolu) |
| 3 | 42361671 | 2026 | urinary BPA + overactive bladder NHANES 03–16 | N | yok (aralık ≠ trend) | yok | HAYIR |
| 4 | 39440682 | 2025 | nonpersistent EDC + metabolic health females | N | yok | yok | HAYIR |
| 5 | 39823870 | 2025 | repeated BPA analogues + sperm DNA | N | yok (repeated ≠ trend) | yok | HAYIR |
| 6 | 42103002 | 2026 | prenatal BPA + postnatal growth trajectories | N | yok | yok (growth ≠ obesity/BMI) | HAYIR (ayrı: prospektif bag) |
| 7 | 41544356 | 2026 | EDC + metabolic diseases observational+GWAS | N | yok | yok | HAYIR |
| 8 | 40393323 | 2025 | perinatal BPS-ip + adipogenesis mice | N | yok | yok | HAYIR (ayrı: mekanistik) |
| 9 | 38024651 | 2023 | EDC + metabolic syndrome MEC women | N | yok | yok (syndrome ≠ obesity/BMI) | HAYIR |
| 10 | 38392631 | 2024 | sperm parameters 21st century / obesity review | N | kısmi (21st century) | VAR | HAYIR (ayrı, derleme; bisfenol yok) |
| 11 | 35940031 | 2022 | BPA analogues + serum hormones men | N | yok | yok | HAYIR |
| 12 | 30203985 | 2019 | BPA + obesity children/adolescents | N | yok | VAR | HAYIR (ayrı: bag-kolu) |
| 13 | 34013527 | 2021 | BPA + breast cancer MEC | Y | yok | yok | HAYIR |
| 14 | 32867766 | 2020 | 9 compounds + obesity NHANES 05–10 | Y | yok | VAR | HAYIR (ayrı: bag-kolu) |
| 15 | PPR187275 | 2020 | preprint Wu 2020 (aynı çalışma) | N | yok | VAR | HAYIR (dedupe) |
| 16 | 29236378 | 2017 | urinary BPA + obesity adults CHMS | N | yok | VAR | HAYIR (ayrı) |
| 17 | 30557812 | 2019 | phenols/pesticides/phthalates + obesity | N | yok | VAR | HAYIR (ayrı) |
| 18 | 32135373 | 2020 | urinary BPA + adiposity age 7 prospective | N | yok | kısmi (adiposity ≠ obesity/BMI strict) | HAYIR (ayrı: prospektif) |
| 19 | 22852093 | 2012 | urinary BPA + obesity NHANES 03–08 | N | yok (aralık ≠ trend) | VAR | HAYIR (ayrı) |
| 20 | 26191991 | 2015 | urinary BPA + monochloro-derivative + obesity | N | yok | VAR | HAYIR (ayrı) |
| 21 | 33712018 | 2021 | prenatal BPA + autistic/ADHD Odense | Y | yok | yok | HAYIR |
| 22 | 32330362 | 2021 | lifestyle + male fertility | N | yok | yok | HAYIR (ilgisiz) |
| 23 | 30535565 | 2018 | baby bottles residual/migrated BPA | N | yok | yok | HAYIR (ilgisiz) |
| 24 | 28942470 | 2017 | BPA + cardiometabolic risks Lebanese | N | yok | yok | HAYIR |
| 25 | 25460659 | 2015 | urinary BPA + menarche NHANES 03–10 | N | yok (aralık ≠ trend) | yok | HAYIR |

- **Dağılım ölçüsü:** uygulanamaz (arama kaydı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** — (figür açılmadı)
- **Doz–yanıt (K4):** — · monotonik — · şekil —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** — (37 hitin 25'i tarandı; kalan 12 cursor'da, çekilmedi — tek-sorgu/ilk-25 kuralı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (figür açılmadı — kural gereği boş bırakıldı)
- **Supplement bayrağı özeti:** 25 kaydın 3'ünde `hasSuppl=Y` (PMID 34013527, 32867766, 33712018); içerik doğrulanmadığı için joint sayımına eklenmedi.
- **joint-count (EKLEMLİ):** **0 / 25** (başlık-strict; figür/supplement doğrulaması yok)
- **AYRI sayımı (bilgi amaçlı, kanıt sayılmaz):** trend-kolu 1 (PMID 41232288) · bag/obesity-kolu ≥9 · prospektif-ayrı 2 (42103002, 32135373) · ilgisiz 4+ · preprint duplikat 1

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Verilen tek sorgu Europe PMC'de 37 hit döndürüyor; ilk-25 başlık taramasında üç bloğu (bisphenol + trend/"time series" + obesity/BMI) birden başlıkta taşıyan **sıfır** kayıt var. En yakın temporal aday (PMID 41232288, 2000–2024 BPA/BPF/BPS temporal) başlıkta obesity/BMI taşımıyor → EKLEMLİ değil, AYRI trend-koludur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Ayrı trend + ayrı obesity-bağlantısını toplayıp "trend ∩ obezite eklemli" saymaz; hitCount=37 tek başına kanıt değildir (parse gevşekliği + abstract şişkinliği).
- **İKAME-TAVANI (uygulandı):** PMID 41232288 başlığı BPA/BPF/BPS üçlüsünü birlikte taşıyor. BPA düşüş trendi ikamesiz okunursa tavana çarpar: düşüş, bisfenol yükünün bittiği anlamına gelmez; BPS/BPF maruziyeti hesaba katılmadan trend–obezite eklemi kurulamaz. Bu kayıtta ikame figürü açılmadığı için tavan aşılmadı → TASLAK.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde trend + obesity/BMI'yi birlikte verirse sayılır. Bu taramada 0 eklemli; 1 temporal-ayrı + ~9–11 bağ-ayrı toplamı joint sayılmaz.
- **Nedensellik etiketi (K6):** değerlendirilemez / en fazla KORELE adayı — gerekçe: eklemli figür yok; başlık taraması nedensellik taşımaz.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Europe PMC `TITLE_ABS` iç-içe sorgu gevşek eşleşiyor → hitCount tek başına anlamlı değil; (2) ilk-25 ötesi 12 hit cursor'da bırakıldı (tek-sorgu kuralı); (3) başlık-strict tarama duyarlı ama özgüllüğü figür gerektirir — yapılmadı.
- **İstatistik sorunları:** joint-oran 0/25; CI/hesap yok; preprint duplikat (PPR187275 = Wu 2020 türevi) ham sayımdan düşülmelidir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 41232288 (2025 temporal BPA/BPF/BPS + İKAME figürü için öncelikli); PMID 32867766 (bag-kolu, AYRI — joint adayı değil, bağlam için).
- **Açtığı veri açığı:** bisfenol trend ∩ obesity/BMI eklemli figür/supplement yok (bu sorguda 0/25); ikame-dahil (BPS/BPF) trend figürü açılmadan tavan aşılamaz.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va183 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
