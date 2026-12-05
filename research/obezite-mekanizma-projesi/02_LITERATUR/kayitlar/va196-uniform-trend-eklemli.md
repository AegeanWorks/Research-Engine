# VA-196 UNIFORM TREND EKLEMLİ — TTWP TREND RE-PASS (T359) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga va196-*.md yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI (aynı popülasyonda plato-zamanlaması×trajektori joint figür/tabaka gerekli; ayrı popülasyon / ayrı yayın sayılmaz).

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Tur:** T359 VA-196 TTWP trend uniform re-pass (termination uniform re-pass)
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 (UTC) / literature swarm worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma sayısı yok)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (joint doğrulanmadı)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi
- **İlgili hipotez kartı:** yok (gather-only)
- **Rakip model bağlantısı:** yok

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `TITLE_ABS:(("time to weight plateau" OR TTWP OR "weight plateau") AND TITLE_ABS:(trend OR timing) AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22time%20to%20weight%20plateau%22%20OR%20TTWP%20OR%20%22weight%20plateau%22%29%20AND%20TITLE_ABS%3A%28trend%20OR%20timing%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20BMI%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 4
- **Tarih (UTC):** 2026-11-04
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core · **cursorMark:** `*` (ilk sayfa)

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz — hitCount=4, tüm küme)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|---|
| 1 | MED:40049156 | 2025 | Weight-Loss Plateau during Lifestyle Intervention Predicts Treatment Response in Patients with Metabolic Dysfunction-Associated Steatotic Liver Disease and Obesity. | Obesity facts | 10.1159/000543818 | FİGÜR-KONTROL ADAYI (sayılmadı): yaşam-tarzı kohortunda 6-ay plato-zamanlaması + 12-ay ağırlık-trajektorisi başlık/meta uyumu; aynı-popülasyon plato×trajektori joint figürü/supplementi (hasSuppl=Y) görülmeden sayılmaz |
| 2 | MED:37598667 | 2023 | Bariatric Surgeries, from Weight Loss to Weight Regain: A Retrospective Five-Years Cohort Study. | Obesity facts | 10.1159/000533586 | FİGÜR-KONTROL ADAYI (sayılmadı): 2567 kişilik 5-yıllık weight-loss trend + plato-zaman noktaları başlık/meta uyumu (hasSuppl=N); aynı-popülasyon cerrahi-tip-tabakalı plato×trajektori joint figürü görülmeden sayılmaz |
| 3 | MED:31874421 | 2020 | Dynamic growth metrics for examining prenatal exposure impacts on child growth trajectories: Application to perfluorooctanoic acid (PFOA) and postnatal weight gain. | Environmental research | 10.1016/j.envres.2019.109044 | FİGÜR-KONTROL ADAYI (sayılmadı): çift-lojistik trajektori + infant PGV timing + weight-plateau joint modellemesi başlık/meta uyumu (hasSuppl=Y); aynı-popülasyon (SELMA n=1334) plato×trajektori joint figürü görülmeden sayılmaz; sonlanım infant ağırlığı — Ölçüm-tavanı (BMI/adipozite ayrımı) figürde yapılamadı |
| 4 | MED:30058859 | 2018 | Current concepts in management of weight regain following bariatric surgery. | Expert review of endocrinology & metabolism | 10.1080/17446651.2018.1447922 | ELENDİ: derleme/review; birincil plato×trajektori verisi yok; joint sayılmaz |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı.

---

## VERİ (tek-çalışma sayısı yok — boş)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok (figürden okunmadı; #1–#3 aday zaman-noktaları abstracttan kayda geçirilmedi)
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=4 olan tek-string taramada ilk-25'te (=tüm küme) doğrulanmış joint yok.
- **Ne göstermiyor:** Abstract/title eşleşmesi joint sayılmaz (EKLEMLİ≠AYRI).
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** aynı-popülasyon plato-zamanlaması×trajektori joint figürü görülmedi; ÖLÇÜM-TAVANI uygulanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — figür/supplement kontrolü gerekir.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu kayıt arama-tur kaydı; tek-çalışma metodoloji değerlendirmesi yapılmadı. Europe PMC `TITLE_ABS` alan araması başlık+abstract indeksler; figür içeriğini garanti etmez — derleme false-pozitifi içerir (#4 review) — bu yüzden joint sayımı 0.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## EKLEMLİ-SAYIM (ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI)
- **joint-count (Fig-düzeyinde doğrulanmış):** 0
- **Figür-kontrol adayı (sayılmadı):** 3 (#1 MASLD/obezite yaşam-tarzı plato-trajektori; #2 bariatrik 5-yıl trend+plato; #3 SELMA infant PGV-timing+plato çift-lojistik) — yalnızca başlık/meta uyumu; figür/supplement görülmeden EKLEMLİ sayılmaz.
- **ÖLÇÜM-TAVANI uygulaması:** uygulanamadı (figürde doğrudan plato-zamanlaması + trajektori eğrisinin aynı figür/tabakada ve adipozite ölçümünün — tartı/BMI/DXA ayrımı — doğrulanması yapılamadı; #3'te sonlanım infant ağırlığı, BMI/adipozite değil).
- **EKLEMLİ≠AYRI uygulaması:** ayrı popülasyon / ayrı yayın / ayrı zaman-kesiti joint sayılmaz; aynı popülasyonda plato×trajektori joint tablo/figürü şartı arandı — ilk-25'te (=4) doğrulanmış örnek yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #1, #2, #3 — figür+supplement okuması için aday (bu turda okunmadı; #1 ve #3'te hasSuppl=Y)
- **Açtığı veri açığı:** TTWP / weight-plateau + trend/timing + obesity/BMI üçlüsünün aynı-popülasyon joint figürüyle gösterilmesi açığı sürüyor

## SONRAKİ ADIM (bu turda yapılmadı)
1. #1, #2, #3 için tam-metinsel figür + supplement joint kontrolü.
2. Ek sayfa yok (hitCount=4 ≤ 25); cursorMark taraması gerekmez.
