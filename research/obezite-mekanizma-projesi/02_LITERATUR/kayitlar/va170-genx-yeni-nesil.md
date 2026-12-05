# TARAMA KAYDI — VA-170 yeni-nesil-PFAS insan-adipozite 2024–2026 tek-pencere

> VA-170 TEK-arama-dizesi yeni-nesil-pencere · T254 omurgası sonrası 2024–2026 · L1-gövde (TITLE_ABS) × PUB_YEAR filtresi · Fig-düzeyi adaylar + sorgu-iz + "bulunamadı" kaydı (GenX-kolu için).

---

## KÜNYE
- **Başlık:** VA-170 yeni-nesil-PFAS insan-adipozite 2024–2026 tek-pencere (GenX / HFPO-DA / short-chain / PFBS / PFHxS / PFNA)
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-170 yeninesil
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` + `resultType=core` metadata + başlık/özet düzeyi; Fig/Tab açılmadı (aday Fig'ler çıkarılmadı)
- **Supplement okundu mu:** hayır (dahil edilebilir Fig yok; bu kayıt Fig taşımaz)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama izi; yeni-nesil-PFAS × adipozite Fig eşleşmesi bu kayıtta sayıya dökülmedi (K1/K8 karşılanamadı); yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L1 (insan kohort/adipozite-avı) / L4 (zaman serisi bağlamı)
- **İlgili hipotez kartı/kartları:** VA-170 (PFAS serum trendi + yeni-nesil ikameler + H12 atfedilebilir risk); T254 omurgası yeniden okundu, yalnızca bağ (Fig-taşınmadı)
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Sorgu dizesi (verbatim, TEK görev-dizesi):**
  - `S_VA170-yeninesil: (GenX OR "HFPO-DA" OR "short-chain PFAS" OR PFBS OR PFHxS OR PFNA) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(GenX%20OR%20%22HFPO-DA%22%20OR%20%22short-chain%20PFAS%22%20OR%20PFBS%20OR%20PFHxS%20OR%20PFNA)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)%20AND%20PUB_YEAR:[2024%20TO%202026]&format=json&pageSize=25&resultType=lite`
- **İz-sorgular (gürültü-ayıklama, sorgu-iz):**
  - `S-dar: TITLE_ABS:(GenX OR "HFPO-DA" OR "short-chain PFAS" OR PFBS OR PFHxS OR PFNA) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]` → **dönen hitCount=263** (2026-11-04, `resultType=lite`)
  - `S-genx: TITLE_ABS:(GenX OR "HFPO-DA") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity OR growth) AND PUB_YEAR:[2024 TO 2026]` → **dönen hitCount=68** (2026-11-04, `resultType=lite`)
- **Filtreler:** Europe PMC `resultType=lite` (tarama) + `resultType=core` (4 aday + 12 omurga özet-doğrulama); yıl filtresi sorgu-içi `PUB_YEAR:[2024 TO 2026]`; dil filtresi yok; T254 omurga PMID'leri sayım-dışı doğrulama listesinde
- **Dönen / dahil sayıları:**
  - S_VA170-yeninesil (görev-dizesi): **dönen hitCount=441** (2026-11-04, `resultType=lite`); ilk-25 lite tarandı (ilk gövde-dışı terim full-text madenciliğini şişirir: balık/toprak/bitki/çevresel + PFNA-ortopedi çarpışması)
  - S-dar (TITLE_ABS-kısıtlı iz): **dönen hitCount=263**; ilk-25 lite tarandı
  - S-genx (GenX/HFPO-DA iz): **dönen hitCount=68**; ilk-10 lite tarandı (tamamı hayvan/bitki/hücre + plasenta-transkriptomik; insan-BMI kohortu yok)
  - S-dogrulama (T254 omurga): `EXT_ID:30241417 OR 34766696 OR 37580798 OR 37907715 OR 38787093 OR 39848516 OR 39155039 OR 41927053 OR 41580181 OR 42202891 OR 42645757 OR 39716022` → **12/12 tekil eşleşti**; `pubType` içinde retraction/geri-çekme işareti 0
  - S-çekirdek (aday özet-doğrulama): `EXT_ID:42431848 OR 41406766 OR 40086573 OR 41421189` → **4/4 tekil eşleşti**; geri-çekme işareti 0
  - **Dahil (Fig/Tab düzeyinde yeni-nesil-PFAS × insan-adipozite): GenX/HFPO-DA-kolu 0 — bulunamadı; kısa-zincir-vekil-kolu (PFHxS/PFNA) Fig-düzeyi aday-iz 3 + derleme-iz 1 (sayı çıkarılmadı)**

## VERİ ⟵ *yalnızca Fig/Tab/supplement sayıları; abstract sayıları tabloya girmez (K1)*

| Aday | Fig/Tab VA-170-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Sun 2026 PMID 42431848 (NHANES 2003-2018, n=8692, konjener-spesifik obezite-metabolik fenotip) | **yok — çıkarılamadı** (özet-düzeyi karışım-inversiyon izi; NHANES legacy paneli; konjener-Fig açılmadı) | — | Europe PMC core 2026-11-04 | Başlık/özet düzeyi, Fig açılmadı |
| Kaplan 2026 PMID 41421189 (Healthy Start, n=539, gebelik PFHxS/PFOS × GWG) | **yok — çıkarılamadı** (özet-düzeyi PFHxS/PFOS-GWG pozitif izi; GWG-Fig açılmadı; obezite-sonlanımı değil) | — | Europe PMC core 2026-11-04 | Başlık/özet düzeyi, Fig açılmadı |
| Beck 2025 PMID 40086573 (Odense, n=881, prenatal PFHxS/PFNA × 7-yaş DXA-yağ) | **yok — çıkarılamadı** (özet-düzeyi kızlarda PFOA/PFNA/PFDA-yağ-pozitif, PFOS-invers izi; PFHxS ölçüldü ama vurgu-dışı; DXA-Fig açılmadı) | — | Europe PMC core 2026-11-04 | Başlık/özet düzeyi, Fig açılmadı |
| Obeegadoo 2026 PMID 41406766 (scoping review, 28 çalışma, PFHxS/PFNA dahil) | **yok — çıkarılamadı** (derleme; yeni birincil Fig yok) | — | Europe PMC core 2026-11-04 | Başlık/özet düzeyi |
| Han 2025 PMID 41224068 (prenatal GenX sıçan × mikrobiyota/metabolik) | **yok — çıkarılamadı** (hayvan; insan-adipozite değil) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Blake 2026 PMID 42483588 / Foley 2026 PMID 42130276 (PFOA/GenX fare-plasenta) | **yok — çıkarılamadı** (hayvan-plasenta transkriptomik/leziyon; BMI-kohortu değil) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Ben-Zoor 2026 PMID 42854683 (PFNA→TFNA ortopedi-kohortu, n=1970) | **yok — çıkarılamadı** (PFNA kısaltma-çarpışması: proksimal-femoral-çivi; PFAS değil) | — | Europe PMC lite 2026-11-04 | Başlık düzeyi, dışlandı |
| T254 omurga 12 PMID (aşağıda) | **bu kayda yeni sayı taşınmadı** (omurga kaydı; yeniden-okuma Fig-taşınmadı) | — | Europe PMC lite/core 2026-11-04 doğrulandı | Yeniden-okuma notu aşağıda |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok (yeni-nesil serum ≥2-nokta insan serisi yok; legacy-düşüş T254 §2.3'te)
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** Sun-karışım inversiyonu (WQS/MHO OR izi), Kaplan-PFHxS/GWG pozitif izi, Beck-kız-DXA pozitif/PFOS-invers izi, Obeegadoo-karışık-yön izi — tamamı özet-düzeyi iz, VERİ tablosuna girmez
- **Kısa-zincir-ikame-takvimi notu (veri değil, bağlam):** ABD EPA PFOA Stewardship (2006–2015) ile 8 büyük üretici PFOA-faz-out; GenX (HFPO-DA) ~2009 sonrası Fayetteville-ikamesi olarak devreye girdi; Botelho 2025 NHANES 1999–Mart 2020 dört legacy-PFAS geometrik-ortalama %16–87 düşüş, Taucare 2024 PFOS/PFOA/PFHxS düşüş + PFNA 2009–10-tepe; GenX/HFPO-DA NHANES rutin-panelde yok/geç-girdi → insan serum-trendi + GenX-BMI kohortu kurulamıyor; VA-170 açığı bu yüzden sürer

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2024–2026 penceresinde görev-dizesi **GenX/HFPO-DA × insan-adipozite Fig-düzeyinde YOK — bulunamadı** (S-genx 68 isabetin ilk-10'u tamamı hayvan/bitki/hücre). Kısa-zincir-vekil-kolu (PFHxS/PFNA) **insan-adipozite Fig-izliyor** ama yön karışık: Odense-DXA'da kız-pozitif/PFOS-invers, Healthy-Start-GWG'de PFHxS/PFOS-pozitif (karışım PFOS-sürümlü), NHANES-fenotipte karışım-invers (MHO/MUO-negatif), derlemede tutarsız/null-ağırlıklı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) hitCount=441/263 "yeni-nesil sinyali var" DEĞİLDİR (çoğunluk full-text PFAS-geçişi + çevresel-matris + PFNA-ortopedi gürültüsü; örn. 42854683 PFAS değil); (ii) PFHxS/PFNA-pozitif GWG/DXA-izleri **GenX-kanıtı değildir** (farklı konjener, farklı yarılanma-ömrü); (iii) hayvan GenX-mikrobiyota/plasenta bulguları (Han/Blake/Foley) insan-BMI kohortu değildir.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde GenX-öncelikli insan eşleşmesi yok; kısa-zincir-vekil izleri K1/K8'i karşılamadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri yok (vekil-kolda ters-nedensellik T254 §2.2'deki gibi açık kalır)
- **İnsana çeviri mesafesi:** kurulamaz — GenX-kolu için yok; vekil-kolda DXA/GWG-köprüsü Fig-açılmadan kurulamaz
- **Kesitsel≠prospektif notu:** Sun 2026 kesitsel-fenotip karışım-inversiyonu kohort-kanıtı sayılmadı; Kaplan/Beck prospektif-izleri Fig-açılmadan kohort-sayımına alınmadı

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Sun 2026: PFAS-karışımı obezite/metabolik-fenotip riskini artırmıyor, konjener-spesifik etkiler var; PPAR-sinyal-köprüsü iddiası (ağ-toksikolojisi + docking; insan-nedensellik iddiası yok).
- Kaplan 2026: PFHxS/PFOS gebelik-serumu daha-fazla GWG ile ilişkili, karışım PFOS-sürümlü; pre-gebelik-BMI'ya göre değişim iddiası (GWG-sonlanımı; obezite-prevalans iddiası yok).
- Beck 2025: prenatal PFOA/PFNA/PFDA kızlarda 7-yaş DXA-yağ-artışı, PFOS-BMI-invers; cinsiyet-spesifik-programlama iddiası (PFHxS-vurgusu yok).
- Obeegadoo 2026: erişkin PFAS-obezite kanıtı tutarsız, PFAS-türü/zamanlama/metrik-bağımlı; daha-fazla-araştırma iddiası.
- Han 2025 / Blake 2026 / Foley 2026: prenatal GenX sıçan-mikrobiyota/metabolik-bozulma ve fare-plasenta-yetersizliği iddiaları (insan-adipozite iddiası yok).
- T254 omurga yazar-cümleleri (yeniden-okuma, yeni sayı yok): Liu erken-PFOA RR-pozitif; Stratakis/Frangione prenatal-null/postnatal-invers; Pan/Botelho/Taucare legacy-düşüş; Zhang obezite-artış; Molonia PFOA-hipertrofi; Lentz yön-karışık; Gaggi lipid-değişimsiz-programlama; Bennett geri-alım-sınırlı — VA-170 yeni-nesil sorusunu test etmezler.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** görev-dizesi ilk-kümesi TITLE_ABS-kısıtsız olduğundan 441 isabeti şişirir (full-text PFAS-geçişi + toprak/balık/bitki + `PFNA`-ortopedi-çarpışması); `GenX` terimi enerji/malzeme-literatürüne de çarpar; lite-kayıt Fig-içeriği göstermez.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir; özet-izleri (WQS-OR/GWG/DXA) K1 gereği tablo-dışıdır.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tekrar-üretim URL yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 30241417 ✓ / 34766696 ✓ / 37580798 ✓ / 37907715 ✓ / 38787093 ✓ / 39848516 ✓ / 39155039 ✓ / 41927053 ✓ / 41580181 ✓ / 42202891 ✓ / 42645757 ✓ / 39716022 ✓ + 42431848 ✓ / 41406766 ✓ / 40086573 ✓ / 41421189 ✓ (Europe PMC EXT_ID lite/core, `pubType` içinde retraction/geri-çekme işareti yok).

## BAĞLANTILAR
- **T254 omurgası (yeniden listelendi, yeniden-okuma Fig-taşınmadı):** §2.2 PMID 30241417, 34766696, 37580798, 37907715 · §2.3 PMID 38787093, 39848516, 39155039, 41927053 · §2.4 PMID 41580181, 42202891, 42645757, 39716022 — 2024+ yenilik bu listeye eklenmedi (Sun/Kaplan/Beck/Obeegadoo omurga-dışı vekil-iz; Han/Blake/Foley hayvan).
- **VA-170'e bağ:** GenX/HFPO-DA insan-adipozite Fig'i gelmediğinden VA-170 AÇIK kalır (kısa-zincir-vekil izleri yön-karışık; atfedilebilir-risk kurulamaz; H12 Z1/Z2 kapısına yeni kaldıraç eklenmedi).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Fig-düzeyi aday yokluğunda tam-metin okuma açılmadı; Fig-açılırsa öncelik: Beck-DXA Tab/Fig + Kaplan-GWG Tab/Fig + Sun-fenotip karışım-Fig (üçü de PFHxS/PFNA-vekil, GenX değil).
- **Açtığı veri açığı:** GenX/HFPO-DA serum-ölçümü + BMI/yağ-kütlesi taşıyan prospektif kohort ile ulusal-biyomonitoring ≥2-nokta yeni-nesil serisi hâlâ literatürde gösterilmedi; PFBS/PFHxS/PFNA-vekil kohortları GenX-ikamesi sayılmaz.

---
- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2024–2026 L1-gövde · **Dönüm:** GenX/HFPO-DA insan-adipozite Fig yok (S-görev 441 / S-dar 263 / S-genx 68 / Fig-düzeyi GenX-dahil 0; vekil-iz 3+1 Fig-açılmadı)
- **Arama damgası:** S_VA170-yeninesil + S-dar + S-genx + EXT_ID-doğrulama (12+4) yukarıda verbatim, 2026-11-04
