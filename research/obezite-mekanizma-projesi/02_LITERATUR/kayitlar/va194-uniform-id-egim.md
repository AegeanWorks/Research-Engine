# VA-194 UNIFORM ID-EĞİM — TEK-SORGU TARAMA (T357) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilemez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga yeniden okunmadı; yeni dosya (üzerine yazıldı).
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: ID-EĞİM (§0 tur-357) + QUASİ-TAVANI. Her satırda QUASİ-TAVANI uygulandı.

---

## KÜNYE (arama-tür kaydı — tek-çalışma değil)
- **Başlık:** VA-194 — ID-eğim TEK arama-dizesi taraması (internal-disinhibition/Lillis/trait-regain + weight/regain/plateau + prospective/cohort/longitudinal)
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-04
- **DOI / PMID:** yok (tarama kaydı; aday PMID TARAMA'da)
- **Tam metne erişildi mi:** hayır (arama-tür kaydı → **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 (UTC) / T357-VA-194 worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma Fig sayısı bu turda çekilmedi)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (Fig-düzeyinde doğrulanmış prospektif ID-eğim çifti bu turda yok)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi (L-kayıt; L1–L10 biyoloji katmanına bulgu taşınmaz)
- **İlgili hipotez kartı/kartları:** yok (gather-only; H-kartına bulgu taşınmaz)
- **Rakip model bağlantısı:** yok (model ayrımı yapılmadı)
- **Tavan notu (tüm satırlara uygulanır):** **QUASİ-TAVANI** — ID ve kilo aynı vizitte eşzamanlı ölçülüyor (baseline/yıl-1/yıl-3 çakışması; 2. ve 4. yıl ID'si hiç ölçülmedi) + yordayıcı da sonlanım da öz-bildirim (EI anketi + beyan kilo; paylaşılan-yöntem yanlılığı) + trait-anket plato-prodrom state-sinyali DEĞİL + kayıp %51.6 (MAR varsayımı) + ters-yön (kilo→ID) dışlanamaz → quasi-prospektif eğim nedensel-eğim kanıtı DEĞİL; en fazla risk-tarama sinyali tavanı.

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `TITLE_ABS:(("internal disinhibition" OR Lillis OR "trait regain") AND TITLE_ABS:(weight OR regain OR plateau) AND TITLE_ABS:(prospective OR cohort OR longitudinal))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22internal%20disinhibition%22%20OR%20Lillis%20OR%20%22trait%20regain%22%29%20AND%20TITLE_ABS%3A%28weight%20OR%20regain%20OR%20plateau%29%20AND%20TITLE_ABS%3A%28prospective%20OR%20cohort%20OR%20longitudinal%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 1
- **Tarih (UTC):** 2026-11-04 (hitCount anlıktır; indeks değişir)
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core · **cursorMark:** `*` (ilk sayfa)
- **Not:** Tek isabet Lillis 2016'dır; başka aday başlık yok.

---

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). İçsel-disinhibisyon (ID) ölçülmüş + sonlanımı kilo/geri-alım/plato-değişimi olan ileriye-dönük izlem arandı.
- **n:** sorgu-hitCount **1** + 1 dilim başlık+meta düzeyinde listelendi (Fig açılmadı).
- **Süre:** tarama-anlık (2026-11-04).
- **Maruziyet / müdahale:** yok (tarama).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tarama düzeyi).
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış prospektif ID → kilo-eğim sayısı var mı?" → **YOK (prospective-YOK, Fig-düzeyi, bu turda)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList.result[].id/title/journal`) + `hasSuppl/inPMC/inEPMC` üstverisi. Tam-metin/Fig okunmadı.
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok; K5c ayrı dalga).

### Tasarım kontrol listesi
Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür taraması).
> Not: bu kayıt ID-eğim taraması olduğundan §3.3/§3.4 işletilmedi.

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz; her satırda QUASİ-TAVANI)

| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) | QUASİ-TAVANI |
|---|---|---|---|---|---|---|---|
| 1 | MED:27812382 (PMCID PMC5066638) | 2016 | Internal disinhibition predicts 5-year weight regain in the National Weight Control Registry (NWCR). | Obes Sci Pract 2(1):83–87 | 10.1002/osp4.22 | ELENMEDİ-ancak-SAYILMADI (tek aday; Fig/supplement açılmadan prospektif-eğim sayılmaz): başlıkta ID + 5-yıl geri-alım + NWCR prospektif-izlem üçlüsü kuruluyor; ancak Fig-düzeyi doğrulama bu turda YOK → sayım-dışı (aday). Meta: n=5320 (abstract), hasSuppl=N, inPMC=Y, OA=Y, citedBy=8 | uygulanır — quasi-prospektif tavan: eşzamanlı ID+kilo ölçümü + trait-anket + öz-bildirim×öz-bildirim + kayıp-ağır → Fig görülmeden nedensel-eğim kanıtı DEĞİL; tarama-sinyali tavanında tutulur |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı. Tek aday (#1) dahi prospektif-eğim Fig'i taşımadan sayılmadı. Sibling detay-kayıt `2026-s01-06-T302-P1-lillis-2016.md`'deki metin-düzeyi katsayılar (ID-eğim −0.10, p<0.001 vb.) bu kayda Fig-kanıtı olarak TAŞINMAZ (figures+supplements only).

---

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok (Fig-düzeyinde çekilmedi)
- **Doz–yanıt (K4):** yok (ID-skor dozu Fig'de kurulmadı bu turda)
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok (tarama; kohort-kayıp Fig-düzeyinde çekilmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1)
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount=1 geçerlidir, indeks zamanla değişir.
- **Geri çekilme:** tarama düzeyinde çekilmedi (aday Fig yok — bu turda açılmadı).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=1 olan TEK-string taramada Fig-düzeyinde doğrulanmış prospektif ID-eğim **YOK (prospective-YOK, Fig-düzeyi, bu turda)**. Tek aday Lillis 2016 başlık-üçlüyü kuruyor ancak Fig/supplement açılmadan sayı üretilemez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, ID-eğim ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış prospektif-eğimin bu TEK-sorguda bu turda Fig-açılmadan bulunamadığını gösterir. Abstracttaki "ID predicts regain" cümlesinden eğim-büyüklüğü, plato-prodromu veya mekanizma çıkarılamaz (K1). Sibling-kayıttaki metin-katsayılar bu kayda kanıt taşınmaz.
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** Fig-düzeyinde maruziyet-sonuç çifti görülmedi; aynı-popülasyon ID × kilo-eğim joint figürü bu turda çekilmedi; QUASİ-TAVANI uygulanmadan nedensellik kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — Fig-düzeyinde yön-testi yok; ID-önceliği abstract-iddiasından kurulamaz.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK; Fig-düzeyi sıfır).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) TEK-isabetli sorgu Fig-doğrulamasızdır; 1 adayın Fig'i açılmadan prospektif-sayım üretilemez. (2) QUASİ-TAVANI: aday tasarım quasi-prospektiftir (ID+kilo eşzamanlı vizitler; 2./4. yıl ID'si yok; trait-anket state-sinyali değil; öz-bildirim×öz-bildirim). (3) Omurga + mevcut-va194-kayıtları bilerek yeniden okunmadı (görev yasağı); zincir-bağı kurulmadı; sibling-kayıt sayıları kopyalanmadı.
- **İstatistik sorunları:** hitCount anlıktır; abstract-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## PROSPEKTİF-SAYIM (QUASİ-TAVANI + ID-EĞİM)
- **prospective-count (Fig-düzeyinde doğrulanmış):** 0 — **prospective-YOK (Fig-düzeyi, bu turda)**
- **Figür-kontrol adayı (sayılmadı):** 1 (#1 Lillis 2016 — başlık üçlüsü uyuyor; Fig/supplement görülmeden prospektif-eğim sayılmaz; hasSuppl=N üstverisi)
- **QUASİ-TAVANI uygulaması:** tüm satırlarda uygulandı (tablo son sütunu); eşzamanlı-ölçüm + trait + öz-bildirim + kayıp bileşeni Fig görülse dahi tavan-aşımı değil tavan-belirtimidir.
- **ID-EĞİM uygulaması:** ID-skor × zaman-eğimi + kilo-değişimi joint-Fig'i olmadan prospektif-eğim sayılmaz; metin-katsayılar Fig-yerine geçmez.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #1 Lillis 2016 Fig 1 + supplement (hasSuppl=N; Europe PMC `supplementaryFiles` kontrolü) — Fig-düzeyi ID-eğim kontrolü için aday (bu turda okunmadı)
- **Açtığı veri açığı:** ID-skor × zaman-eğim + kilo-değişiminin aynı-popülasyon joint-Fig'iyle gösterilmesi açığı sürüyor; quasi-prospektif-tasarımın state-prodrom ölçüm setine taşınması ayrı tur konusu (bu görev TEK-sorgu ile sınırlı)

## SONRAKİ ADIM (bu turda yapılmadı)
1. #1 için tam-metinsel Fig + supplement ID-eğim kontrolü (QUASİ-TAVANI + K6/K7 ile).
2. Gerekirse cursorMark ile 2–25 taraması (bu sorguda hitCount=1 olduğundan boştur; kapsam-dışı).
