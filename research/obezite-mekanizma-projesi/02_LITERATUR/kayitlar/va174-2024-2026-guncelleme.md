# TARAMA KAYDI — VA-174 organotin-insan kohort/seri 2024–2026 yeni-pencere

> VA-174 TEK-arama-dizesi yeni-pencere · T258 omurgası sonrası 2024–2026 tamamı · L1-gövde (TITLE_ABS) × PUB_YEAR filtresi · Fig-düzeyi kohort/seri adayı yoksa sorgu-iz + "bulunamadı" kaydı.

---

## KÜNYE
- **Başlık:** VA-174 organotin-insan kohort/seri 2024–2026 yeni-pencere
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-174 güncelleme
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` metadata + başlık/özet düzeyi; Fig/Tab açılmadı (aday yok)
- **Supplement okundu mu:** hayır (dahil edilebilir Fig yok)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama izi; organotin-ölçümü × adipozite-sonlanımı Fig eşleşmesi bu kayıtta yok; yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L1 (insan kohort/seri-avı) / L2 (kalıntı/biyomonitoring)
- **İlgili hipotez kartı/kartları:** VA-174 (H13 popülasyon-kolu: kohort/seri-yokluk testi); T258 omurgası yeniden okunmadı, yalnızca bağ
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Sorgu dizesi (verbatim, TEK L1-gövde + 2 iz-sorgu):**
  - `S_VA174-yeni: TITLE_ABS:(organotin OR tributyltin OR TBT OR triphenyltin) AND TITLE_ABS:(obesity OR BMI OR adiposity OR "body weight" OR cohort OR prospective) AND PUB_YEAR:[2024 TO 2026]`
  - `S-kalinti: TITLE_ABS:(organotin OR tributyltin OR TBT) AND TITLE_ABS:(trend OR "time series" OR biomonitoring OR ban OR seafood OR residue) AND PUB_YEAR:[2024 TO 2026]`
  - `S-insan: TITLE_ABS:(organotin OR tributyltin OR triphenyltin OR dibutyltin OR DBT) AND TITLE_ABS:(human OR serum OR urine OR blood OR biomonitoring OR NHANES) AND PUB_YEAR:[2024 TO 2026]`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(organotin%20OR%20tributyltin%20OR%20TBT%20OR%20triphenyltin)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20adiposity%20OR%20%22body%20weight%22%20OR%20cohort%20OR%20prospective)%20AND%20PUB_YEAR:[2024%20TO%202026]&format=json&pageSize=25&resultType=lite`
- **Filtreler:** Europe PMC `resultType=lite`; yıl filtresi sorgu-içi `PUB_YEAR:[2024 TO 2026]`; dil filtresi yok; T258 omurga PMID'leri sayım-dışı doğrulama listesinde
- **Dönen / dahil sayıları:**
  - S_VA174-yeni (L1-gövde): **dönen hitCount=37** (2026-11-04, `resultType=lite`); ilk-25 lite tarandı (gerisi TBT-kısaltma çarpışması: temperament-based-therapy, tuberculosis, tibial-transport)
  - S-kalinti (yasak-sonrası iz): **dönen hitCount=23**; ilk-25 lite tarandı
  - S-insan (alternatif-kalay dahil iz): **dönen hitCount=204**; ilk-25 lite tarandı (DBT = diyabet/dibenzotiyofen/meme-tomosentez gürültüsü yüksek)
  - S-dogrulama: `EXT_ID:24388195 OR 26398948 OR 27621089 OR 39299340 OR 41666618` → **5/5 tekil eşleşti**; `EXT_ID:30458368 OR 40179257 OR 32835916 OR 42637955 OR 42191116` → **5/5 tekil eşleşti**; geri-çekilme/retraction işareti 0
  - **Dahil (Fig/Tab düzeyinde insan organotin-kohortu veya ≥2-noktalı insan serisi): 0 — bulunamadı**

## VERİ ⟵ *yalnızca Fig/Tab/supplement sayıları; abstract sayıları tabloya girmez (K1)*

| Aday | Fig/Tab VA-174-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Chang 2025 bqaf063 PMID 40179257 (F1-F3 fare transgenerasyonel) | **yok — çıkarılamadı** (fare yağ/insülin; insan kohortu değil) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi, Fig açılmadı |
| Dos Santos 2026 PMID 42191116 (memeli yağ-derlemesi) | **yok — çıkarılamadı** (derleme; yeni insan Fig yok) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Alexandre-Santos 2024 PMID 39147263 (erkek-sıçan viseral-adipozite) | **yok — çıkarılamadı** (hayvan; insan-seri değil) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Chang 2024 bvae187 PMID 39502475 (makrofaj-lipoliz) | **yok — çıkarılamadı** (hücre/fare disfonksiyonu; BMI-kohortu yok) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Pascuali 2024 PMID 38630605 (insan-teka + fare in-vitro TBT) | **yok — çıkarılamadı** (insan-hücresi in-vitro; adipozite-kohortu yok) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Daniel 2026 PMID 42637955 (insan-immün TBT/DBT-TNFα) | **yok — çıkarılamadı** (insan-hücresi in-vitro; DBT/TBT doz-Fig'i VA-174 sonlanımı değil) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Chen 2024 PMID 39299340 (plasenta-TBT vaka-kontrol, NSCL/P) | **yok — çıkarılamadı** (insan-dokusu var ama sonlanım yarık-damak; BMI yok) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Jiang 2026 PMID 41666618 (Hong Kong deniz-ürünü yasak-sonrası) | **yok — çıkarılamadı** (çevresel kalıntı; insan-serum serisi değil) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| T258 omurga 10 PMID (24388195, 26398948, 27621089, 30458368, 32835916, 39299340, 40179257, 41666618, 42191116, 42637955) | **bu kayda yeni sayı taşınmadı** (omurga kaydı; yeniden-okuma Fig-taşınmadı) | — | Europe PMC EXT_ID lite 2026-11-04 doğrulandı | Yeniden-okuma notu aşağıda |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok (insan ≥2-nokta serisi yok)
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** yok (aday Fig yok; abstract sayıları tabloya girmez)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2024–2026 penceresinde L1-gövde kesişiminde **insan organotin-ölçümü + adipozite-sonlanımlı prospektif kohort/vaka-kontrol Fig-düzeyinde YOK — bulunamadı**. Kalıntı-izinde yasak-sonrası deniz-ürünü/sediment/imposex kalıcılığı sürüyor ama **insan-dokusu ≥2-noktalı zaman serisi** kurulmuyor. Alternatif-kalay (TPT/DBT) insan-verisi in-vitro/bağlanma düzeyinde (Daniel 2026, Pascuali 2024, Milanović 2026), BMI-kohortu değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) hitCount=37/204 "kohort-sinyali" DEĞİLDİR (çoğunluk hayvan/hücre + TBT/DBT kısaltma-çarpışması); (ii) plasenta-TBT vaka-kontrolü (Chen 2024) insan-maruziyet kanıtıdır ama **obezite-kohortu değildir** (sonlanım NSCL/P); (iii) Hong Kong %73–95 düşüş (Jiang 2026) **çevresel-gıda kalıntısıdır**, insan-serum trendi değildir; Portekiz/Karayipler kalıcılık sinyaliyle birlikte okunmalı.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde maruziyet-öncelikli insan eşleşmesi yok; K1 karşılanamadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri yok
- **İnsana çeviri mesafesi:** kurulamaz — veri yok
- **Kesitsel≠prospektif notu:** kesitsel-sinyal çıksaydı dahi kohort-kanıtı sayılmayacaktı; bu pencerede kesitsel-BMI Fig'i de yok.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Dos Santos 2026: TBT memeli WAT/BAT obesojen-derlemesi (çevresel-doz vurgusu; yeni insan Fig iddiası yok).
- Chang 2025/2026 (bqaf063, Nat Commun 2662, bioRxiv PPR1113972): prenatal/atasal TBT transgenerasyonel fare-obezite + diyet-şiddetlenmesi + kromatin-temas iddiası (insan-kohort iddiası yok).
- Jiang 2026: yasak-sonrası deniz-ürünü organotin düşüşü + TPT-baskınlık/trofik-magnifikasyon iddiası (insan-serum-trend iddiası yok).
- Galante-Oliveira 2026 / Meza-Morelos 2024: Portekiz kıyısı ve Kolombiya-Karayipleri TBT-kalıcılık/imposex iddiası (vekil-tavanı; insan-köprüsü yok).
- Chen 2024: plasenta-TBT × NSCL/P OR iddiası (obezite iddiası yok).
- T258 omurga yazar-cümleleri (yeniden-okuma, yeni sayı yok): Grün PPARγ/RXR; Llobet insan-kan-aralığında adiposit-farklılaşma; Zhan mikrobiyota-FMT; Tinkov çok-faktörlü-mekanizma — VA-174 kohort-sorusunu test etmezler.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** `TBT`/`DBT` kısaltmaları lite-sorguyu şişirir (terapi/tüberküloz/tomosentez/diyabet); `TITLE_ABS`-dışı geniş-sorgu 204 isabete rağmen insan-BMI Fig'i taşımaz; lite-kayıt Fig-içeriği göstermez.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tekrar-üretim URL yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 24388195 ✓ / 26398948 ✓ / 27621089 ✓ / 30458368 ✓ / 32835916 ✓ / 39299340 ✓ / 40179257 ✓ / 41666618 ✓ / 42191116 ✓ / 42637955 ✓ (Europe PMC EXT_ID lite, `pubType` içinde retraction/geri-çekme işareti yok).

## BAĞLANTILAR
- **T258 omurgası (yeniden listelendi, yeniden-okuma Fig-taşınmadı):** §2.2 PMID 24388195, 42191116, 26398948, 40179257, 32835916 · §2.3 PMID 27621089, 42637955, 39299340, 41666618 · §2.4 PMID 30458368 — 2024+ yenilik bu listeye eklenmedi (Dos Santos/Chang/Jiang/Chen/Daniel zaten omurgada veya omurga-dışı mekanizma/kalıntı).
- **VA-174'e bağ:** yeni kohort/seri Fig'i gelmediğinden VA-174 AÇIK kalır (Ö1–Ö3 yokluk-yönünde; Ö4 aleyhte-avı bu pencerede boş).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (Fig-düzeyi aday yok).
- **Açtığı veri açığı:** insan-kan/idrar/yağ organotin (TBT/TPT/DBT) ölçümü + BMI/yağ-kütlesi taşıyan prospektif kohort ile ulusal-biyomonitoring ≥2-nokta serisi hâlâ literatürde gösterilmedi.

---
- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2024–2026 L1-gövde · **Dönüm:** yeni kohort/seri Fig yok (L1-yeni 37 / kalıntı 23 / insan-iz 204 / Fig-düzeyi dahil 0)
- **Arama damgası:** S_VA174-yeni + S-kalinti + S-insan + EXT_ID-doğrulama yukarıda verbatim, 2026-11-04
