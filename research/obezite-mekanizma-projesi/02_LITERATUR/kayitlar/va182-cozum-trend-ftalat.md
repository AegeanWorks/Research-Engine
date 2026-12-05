# VA-182 ÇÖZÜM — Ftalat Trend Güncelleme (T366 AJAR)

> T366 swarm işçisi — tek sorgu kaydı. Figür+supplement only; abstract asla kullanılmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Durum: **TASLAK** (tam metin/figür doğrulanmadı → iddia üretmez).

---

## KÜNYE
- **Başlık:** VA-182 ftalat trend update — joint (trend ∩ obesity/BMI) taraması
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (aşağıda 25 PMID listesi)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (yalnızca REST `hasSuppl` bayrağı tarandı; içerik açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T366-literatür-swarm (VA-182)
- **Arama dizesi (verbatim, tek sorgu):** `TITLE_ABS:(phthalate AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(phthalate%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25`
- **hitCount:** 30
- **REST tarihi:** 2026-11-04 (Europe PMC v6.9)
- **Not:** Europe PMC `TITLE_ABS` iç-içe yazım gevşek parse ediliyor; dönen başlıkların çoğu üç bloğu birden başlıkta taşımıyor →ham hitCount şişik; joint hükmü yalnızca başlık-strict + fig/supplement gerektirir (aşağıda).

## SINIFLANDIRMA
- **D kodu:** D0 — arama kaydı (tek çalışma sınıflaması yok; TASLAK)
- **E kodu:** — · **Gerekçe:** doz yok; oran hesaplanmadı
- **İlgili katman(lar):** L-taraması (VA-182 ftalat ekseni, trend kolu)
- **İlgili hipotez kartı/kartları:** — (joint yok → kart bağlanmadı)
- **Rakip model bağlantısı:** —

## TASARIM
- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `cursorMark=*`, `synonym=false`
- **n:** toplam 30 ; taranan 25 ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı)
- **Maruziyet / müdahale:** — (ftalat; ikame dahil başlıkta arandı)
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
| 1 | 41942020 | 2026 | salpingitis / fertility treatment | N | yok | yok | HAYIR (ayrı) |
| 2 | 40854516 | 2025 | low muscle mass NHANES 2011–2018 | N | yok (aralık ≠ trend tasarım) | yok | HAYIR |
| 3 | 41740550 | 2026 | fetoplacental ratio NYU CHES | Y | yok | yok | HAYIR |
| 4 | 39760927 | 2025 | gallstones cross-sectional | N | yok | yok | HAYIR |
| 5 | 38219085 | 2024 | ovarian reserve ICSI | N | yok | yok | HAYIR |
| 6 | 39306260 | 2024 | DEHP female infertility | N | yok | yok | HAYIR |
| 7 | 38260134 | 2024 | antral follicle count IVF | Y | yok | yok | HAYIR |
| 8 | 38024651 | 2023 | metabolic syndrome MEC women | N | yok | kısmi (sendrom ≠ BMI/obesity başlığı) | HAYIR |
| 9 | 34628254 | 2022 | childhood phthalates overweight/obesity | N | yok | VAR | HAYIR (ayrı: bag-kolu) |
| 10 | 37097562 | 2023 | DEHP metabolites / neurofilament NHANES 13–14 | N | yok | yok | HAYIR |
| 11 | 38608855 | 2024 | abdominal fat + insulin resistance | N | yok | VAR (fat) | HAYIR (ayrı) |
| 12 | 35988832 | 2022 | sperm epigenetic aging | N | yok | yok | HAYIR |
| 13 | 32867766 | 2020 | 9 compounds + obesity NHANES 05–10 | Y | yok | VAR | HAYIR (ayrı) |
| 14 | 30866962 | 2019 | phthalate biomarkers + weight change (prospective) | Y | yok | VAR (weight change) | HAYIR (ayrı: bag-kolu) |
| 15 | PPR187275 | 2020 | preprint Wu 2020 (aynı çalışma) | N | yok | VAR | HAYIR (dedupe) |
| 16 | 36657282 | 2023 | urinary excretion phthalates + DINCH/DEHTP 2000–2017 — time trend analysis | N | VAR | yok | HAYIR (ayrı: trend-kolu, İKAME ilgili) |
| 17 | 32526583 | 2020 | body fat children + methylation | N | yok | VAR | HAYIR (ayrı) |
| 18 | 28840287 | 2017 | phthalate–obesity Shanghai adults | N | yok | VAR | HAYIR (ayrı) |
| 19 | 30557812 | 2019 | phenols/pesticides/phthalates + obesity | N | yok | VAR | HAYIR (ayrı) |
| 20 | 31481681 | 2020 | PROTECT phthalates/DEHTP/DINCH pregnant | Y | yok | yok | HAYIR |
| 21 | 20113374 | 2010 | endocrine disruptors + obesity perspectives (review) | N | yok | VAR | HAYIR (ayrı, derleme) |
| 22 | 30462244 | 2019 | albuminuria T2D | N | yok | yok | HAYIR |
| 23 | 18522739 | 2008 | NHANES 1999–2002 BMI + waist (cross-sectional) | Y | yok (aralık ≠ trend) | VAR | HAYIR (ayrı) |
| 24 | 24722546 | 2014 | BPA/phthalates + weight change (prospective US women) | Y | yok | VAR | HAYIR (ayrı: bag-kolu) |
| 25 | 27174780 | 2016 | DEHP metabolism NHANES 2001–2012 | Y | aralık var, tasarım yok | yok | HAYIR |

- **Dağılım ölçüsü:** uygulanamaz (arama kaydı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** — (figür açılmadı)
- **Doz–yanıt (K4):** — · monotonik — · şekil —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** — (30 hitin 25'i tarandı; kalan 5 cursor'da, çekilmedi — tek-sorgu/ilk-25 kuralı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (figür açılmadı — kural gereği boş bırakıldı)
- **Supplement bayrağı özeti:** 25 kaydın 8'inde `hasSuppl=Y` (PMID 41740550, 38260134, 32867766, 30866962, 31481681, 18522739, 24722546, 27174780); içerik doğrulanmadığı için joint sayımına eklenmedi.
- **joint-count (EKLEMLİ):** **0 / 25** (başlık-strict; figür/supplement doğrulaması yok)
- **AYRI sayımı (bilgi amaçlı, kanıt sayılmaz):** trend-kolu 1 (PMID 36657282) · bag/obesity-kolu ≥10 · ilgisiz 13 · preprint duplikat 1

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Verilen tek sorgu Europe PMC'de 30 hit döndürüyor; ilk-25 başlık taramasında üç bloğu birden başlıkta taşıyan **sıfır** kayıt var. En yakın trend adayı Vogel 2023 (PMID 36657282, 2000–2017 time trend) başlıkta obesity/BMI taşımıyor → EKLEMLİ değil, AYRI trend-koludur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Ayrı trend + ayrı obesity-bağlantısını toplayıp "trend ∩ obezite eklemli" saymaz; hitCount=30 tek başına kanıt değildir (parse gevşekliği + abstract şişkinliği).
- **İKAME-TAVANI (uygulandı):** Vogel 2023 başlığı klasik ftalat + ikame (DINCH/DEHTP) içeriyor. Klasik ftalat düşüş trendi ikamesiz okunursa tavana çarpar: düşüş, maruziyetin bittiği anlamına gelmez; ikame maruziyeti hesaba katılmadan trend–obezite eklemi kurulamaz. Bu kayıtta ikame figürü açılmadığı için tavan aşılamadı → TASLAK.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde trend + obesity/BMI'yi birlikte verirse sayılır. Bu taramada 0 eklemli; 1 trend-ayrı + ~10 bağ-ayrı toplamı joint sayılmaz.
- **Nedensellik etiketi (K6):** değerlendirilemez / en fazla KORELE adayı — gerekçe: eklemli figür yok; başlık taraması nedensellik taşımaz.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Europe PMC `TITLE_ABS` iç-içe sorgu gevşek eşleşiyor → hitCount tek başına anlamlı değil; (2) ilk-25 ötesi 5 hit cursor'da bırakıldı (tek-sorgu kuralı); (3) başlık-strict tarama duyarlı ama özgüllüğü figür gerektirir — yapılmadı.
- **İstatistik sorunları:** joint-oran 0/25; CI/hesap yok; preprint duplikat (PPR187275 = Wu 2020) ham sayımdan düşülmelidir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 36657282 (Vogel 2023, trend + İKAME figürü için öncelikli); PMID 30866962 / 24722546 (prospektif bag-kolu, AYRI — joint adayı değil, bağlam için).
- **Açtığı veri açığı:** ftalat trend ∩ obesity/BMI eklemli figür/supplement yok (bu sorguda 0/25); ikame-dahil (DINCH/DEHTP) trend figürü açılmadan tavan aşılamaz.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va182 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
