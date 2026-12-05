# Tur 555 — Fruktoz → hipotalamik 5-HT / BDNF: doğrudan çalışma yok, kompartman sınırı (İddia 2149–2153)

`#serotonin` `#BDNF` `#enterochromaffin` `#hipokampus` `#bosluk`

**Tarih:** 2026-11-21
**K13 ÖN-KAYIT:** [`scratch/k13-t555.md`](../scratch/k13-t555.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — ledger'da **5-HT 8 kayıt**, BDNF T544'te hipokampal olarak notlu (308); fruktozla hipotalamik kesişim hiç aranmamıştı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2149–2153 (5) | 0 | 0 — **insan köprüsü açık; hipotalamik 5-HT/BDNF test edilmemiş** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Fruktoz hipotalamik 5-HT'yi etkiler | **Doğru (boşluk):** `high fructose + hypothalamus + monoamine/5-HT` → **0 hit**; başlık düzeyinde de doğrudan çalışma yok | ✅ **Tuttu (boşluk)** |
| **Ö2** | Fruktoz hipotalamik BDNF/TrkB'yı etkiler | **Doğru (boşluk/yanlış kompartman):** BDNF kanıtı **hipokampal**, hipotalamus yok; tek hipotalamik kayıt önceki proteomik (36678346, T547) | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan 5-HT/BDNF→iştah kanıtı yok | **Doğru:** insan verisi **periferik** (EC hücreleri) ve fruktoz için **negatif** | ✅ **Tuttu** |

## §2 — Doğrudan hipotalamik kanallar boş

- `TITLE_ABS:"high fructose" AND TITLE_ABS:"hypothalamus" AND TITLE_ABS:(monoamine OR serotonin OR "5-HT")` → **0 hit**.
- `TITLE_ABS:fructose AND TITLE_ABS:(serotonin/5-HT/TPH2/5-HT2C) AND TITLE_ABS:(hypothalamus OR leptin OR appetite OR obesity)` → 13 hit ama **hepsi periferik/striatal/derleme**; hipotalamik 5-HT ölçen birincil çalışma **yok**.
- `TITLE_ABS:fructose AND TITLE_ABS:(BDNF OR TrkB) AND TITLE_ABS:hypothalamus` → hipotalamik sonlanım **yok**; 36678346 (T547) zaten kayıtlı; geri kalanı hipokampal/bilişsel.
- Gövde düzeyi kontrol (`BODY:"hypothalamic serotonin" AND BODY:fructose`, `BODY:"fructose" AND BODY:"hypothalamic BDNF"`) de doğrudan birincil çalışma üretmedi.

⚠ **«Fruktoz hipotalamik 5-HT/BDNF üzerinden iştahı değiştirir» hükmü yazılamaz** — ilgili sonlanım hiç ölçülmemiş (K12f).

## §3 — İnsan periferik serotonin: fruktoz 5-HT salınımı uyarmıyor

**PMID 30678223 (2019):** *«Sugar Responses of Human Enterochromaffin Cells Depend on Gut Region, Sex, and Body Mass.»* İnsan **duodenal ve kolonik enterochromaffin (EC) hücreleri**; glukoz, sukroz, **fruktoz** ve α-metil glukozide (αMG) 5-HT salınımı; BMI ile ilişki.

- EC hücreleri 5-HT'yi yalnızca yüksek **glukoz** (duodenum 100/300 mM; kolon 300 mM) yanıtında salgıladı — ozmolariteden bağımsız.
- Duodenal EC hücreleri **sukroz ve αMG'ye de yanıt verdi, AMA fruktoza yanıt vermedi**.
- 5-HT içeriği aşırı kilolu kadınların duodenal EC hücrelerinde 3-4 kat yüksek; glukoz-uyarılmış salınım duodenumda 3 kat.

⚠ **İnsan, periferik, doğrudan negatif**: fruktoz bağırsak 5-HT salınımını uyarmıyor. ⚠ Bağırsak 5-HT ≠ CNS/hipotalamik 5-HT — aktarım yok (K12e). Bu, T549 endokannabinoid null'uyla aynı desen: mekanizma plausibility var, insan efektör sonlanımı null.

## §4 — Komşu kompartmanlar: serum/striatum ve hipokampus

- **PMID 34121997 (2021):** HFCS-orta yağ diyeti 16 hafta, fare → anksiyete/depresif davranış, **serum serotonini ve triptofan öncüleri ↓**, ventral striatumda GSK3β/ΔFosB/DARPP-32 sinyal değişimleri, mikrobiyom disbiyozu. ⚠ **Serum + striatum**, hipotalamus değil; iştah/kilo sonlanımı değil.
- **PMID 35714129 (2022):** %20 HFCS 40 gün, erkek sıçan — **çocukluk/adölesan dönemde hipokampal Bdnf mRNA ve protein ↓**, **Bdnf promotörü DNA metilasyonu ↑**; diğer yaş gruplarında aynı fenomen yok → gelişimsel pencere. ⚠ **Hipokampus**, T544'teki «BDNF'i yükseltme yollarının hepsi hipokampal» notunu doğruluyor; hipotalamus değil.
- **PMID 42446595 (2026):** anne **izokalorik** glukoz veya fruktoz diyeti → yavrularda dorsal/ventral hipokampal olgunlaşma ve plastisite genleri (Bdnf, Dcx, Gfap, NeuN) yeniden düzenlendi, cinsiyet/bölge-bağımlı. ⚠ **Hipokampus**, izokalorik → kilo sonlanımı yok.
- **PMID 37926812 (2023):** T1R3 (tat reseptörü) western diet ile anksiyeteyi mümkün kılıyor — ⚠ western diet, fruktoz-a özgü değil.

## §5 — Hüküm ve kalibrasyon

- **Hipotalamik 5-HT/BDNF yolu test edilmemiş** (2149): iki ana monoamin/nörotrofin kolu ledger'a eklenemedi, çünkü birincil kayıt yok. Bu bir **boşluk kaydı**, olumsuz sonuç değil (K12f).
- **İnsan efektör null:** fruktoz insan bağırsak EC hücrelerinde 5-HT salınımı uyarmadı (2150) — periferik ama insan ve doğrudan.
- **Kompartman sınırı netleşti:** serum/striatum (2151) ve hipokampus (2152) kanıtları hipotalamusa aktarılmadı (K12e); T544'ün hipokampal BDNF notu pekişti.
- **CNS+leptin+iştah üçlüsü borcu** (2106/2112/2118) değişmedi; H03/Z4 korundu (izokalorik fruktoz kilo yapmadı, 42446595).
- Diğer borçlar değişmedi. §A.4: öneri YOK.

## §6 — Ders

Ön-kayıt doğru çalıştı: Ö1/Ö2 için «var olabilir» tahmini, taramada **doğrudan kayıt yok** olarak karşılandı; bu yüzden mekanizma iddiası üretilmedi, boşluk kaydedildi. «Komşu kompartmanda kanıt var» (hipokampal BDNF, serum 5-HT) ile «ilgili kompartmanda kanıt var» (hipotalamik) birbirinin yerine geçemez — K12e tam bu ayrımı koruyor. İnsan EC hücre sonucu ayrıca gösteriyor ki **fruktoz, glukoz/sukrozun yaptığı 5-HT salınımını yapmıyor**; yani «şeker = serotonin» genellemesi fruktoz için geçerli değil.
