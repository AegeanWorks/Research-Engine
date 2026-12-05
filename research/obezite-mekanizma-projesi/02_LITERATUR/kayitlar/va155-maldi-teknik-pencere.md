# TARAMA KAYDI — VA-155 spatial-sülfasyon teknik-penceresi (2024–2026)

> VA-155 TEK-arama-dizesi teknik-pencere · Spatial-sülfasyonun hipotalamik-C4S'e ulaşıp ulaşmadığı · L1-gövde (TITLE_ABS) × PUB_YEAR filtresi · Fig/Tab düzeyinde hipotalamik-C4S/S4S-disakkarit adayı yoksa sorgu-iz + "bulunamadı" kaydı.

---

## KÜNYE
- **Başlık:** VA-155 spatial-sülfasyon teknik-penceresi (MALDI / imaging-MS / spatial lipidomik-glikomik → hipotalamik-C4S)
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-155 teknik
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=core` metadata + başlık/özet düzeyi; Fig/Tab açılmadı (dahil edilebilir hipotalamik-C4S Fig yok)
- **Supplement okundu mu:** hayır (dahil edilebilir Fig yok)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/teknik-pencere kaydı; birincil veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama izi; spatial-teknik ↔ hipotalamik-C4S/S4S-disakkarit Fig eşleşmesi bu kayıtta yok; yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L1/L2 (spatial-sülfasyon → arkuat C4S/PNN)
- **İlgili hipotez kartı/kartları:** VA-155 (AgRP-çevresi C4S-skarının hücre-tipine-özgü spatial haritalanması; kart sonucu tekrar okunmadı, yalnızca bağ)
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Sorgu dizesi (verbatim, TEK L1-gövde):**
  - `S_VA155-teknik: TITLE_ABS:("imaging mass spectrometry" OR MALDI OR "spatial lipidomics" OR "spatial glycomics") AND TITLE_ABS:(brain OR hypothalamus) AND TITLE_ABS:(sulfation OR "chondroitin" OR "glycosaminoglycan") AND PUB_YEAR:[2024 TO 2026]`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%22imaging%20mass%20spectrometry%22%20OR%20MALDI%20OR%20%22spatial%20lipidomics%22%20OR%20%22spatial%20glycomics%22%29%20AND%20TITLE_ABS%3A%28brain%20OR%20hypothalamus%29%20AND%20TITLE_ABS%3A%28sulfation%20OR%20%22chondroitin%22%20OR%20%22glycosaminoglycan%22%29%20AND%20PUB_YEAR%3A%5B2024%20TO%202026%5D&format=json&pageSize=100&resultType=core`
- **Filtreler:** Europe PMC `resultType=core`; yıl filtresi sorgu-içi `PUB_YEAR:[2024 TO 2026]`; dil filtresi yok; T239/T240 omurga PMID'leri yeniden-okuma için listelendi, sayım dışı bırakıldı
- **Dönen / dahil sayıları:**
  - S_VA155-teknik (L1-gövde): **dönen hitCount=2** (2026-11-04, `resultType=core`); PMID 41760936 + PMID 41751780
  - **Dahil (Fig/Tab düzeyinde hipotalamik-C4S/S4S-disakkarit ölçen): 0 — bulunamadı**
  - S-doğrulama T239-omurga: `EXT_ID:29762123 OR EXT_ID:35712345 OR EXT_ID:23520469 OR EXT_ID:25943740` → **4/4 tekil eşleşti**; geri çekme/retraction işareti 0
  - S-doğrulama T240-omurga: `EXT_ID:39294371 OR EXT_ID:39112471 OR EXT_ID:38001338 OR EXT_ID:31245789` → **4/4 tekil eşleşti**; geri çekme/retraction işareti 0

## VERİ ⟵ *yalnızca Fig/Tab/supplement sayıları; abstract sayıları tabloya girmez (K1)*

| Aday | Fig/Tab VA-155-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Nigro JT et al. 2026 Anal Bioanal Chem 418:2193-2210 (PMID 41760936, DOI 10.1007/s00216-026-06385-6) | **yok — çıkarılamadı** (on-slide-dijesyon + LC-DIA-MS/MS entegre glikom/proteom platformu; fare whole-brain + insan prefrontal-korteks AD-LBD; hipotalamik-C4S/S4S-disakkarit Fig yok) | — | Europe PMC core 2026-11-04; `pubType=Journal Article`, inEPMC N | Özet düzeyi, Fig çıkarılmadı — **elenme-nedeni: korteks-odaklı, hipotalamus yok** |
| Hirose I et al. 2026 Int J Mol Sci 27:1643 (PMID 41751780, PMCID PMC12941149) | **yok — çıkarılamadı** (Slc35a3-KO fare-beyni MALDI-TOF-MS N-/O-glikan + anyon-değişim HPLC GAG-disakkarit; total-GAG korunmuş; beyin-homojenatı, bölge-ayrımı yok) | — | Europe PMC core 2026-11-04; `pubType=research-article/Journal Article`, OA | Özet düzeyi, Fig çıkarılmadı — **elenme-nedeni: whole-brain homojenat, spatial değil + hipotalamik-ayrım yok** |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** Nigro-özetinde "CS-disakkarit sülfasyonunda yaşla ince-kayma; insan AD-LBD brainstem'de unsülfatlanmış + 4-O-sülfatlanmış + total-CS düşüşü" cümlesi vardır — abstract-cümlesidir, Fig-sayısı değildir, tabloya girmez. Hirose-özetinde "total-GAG çıktısı korunmuş" cümlesi vardır — aynı gerekçeyle tablo-dışıdır.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2024–2026 L1-gövde dar-kesişiminde **hipotalamik-C4S/S4S-disakkariti spatial-konumla ölçen YENİ çalışma bulunamadı**. 2 isabetten biri korteks/Lewy-cisimciği platformu (Nigro), diğeri whole-brain KO-glikan taramasıdır (Hirose); ikisi de VA-155 sorusunu (AgRP-vs-komşu-çekirdek C4S-zenginleşmesi) kurmuyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) hitCount=2 "teknik hipotalamusa ulaştı" demek DEĞİLDİR (isabet = başlık/özet text-mine eşleşmesi, Fig-kanıtı değil); (ii) Nigro'daki "on-slide spatial-glikomik platform" prefrontal-korteks/brainstem-LBD zeminidir, arkuat-C4S haritası değildir; (iii) Hirose'daki MALDI-TOF-MS N-glikan dallanma-bulgusu (kompleks-tip azalma / high-mannose artış) GAG-sülfasyon haritası değildir ve total-GAG korunmuşluğu C4S/C6S-oranını göstermez.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde maruziyet-sonuç eşleşmesi yok; K1 karşılanamadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri yok
- **İnsana çeviri mesafesi:** kurulamaz — veri yok
- **WFA-tavanı notu (tur-334 §0):** WFA-artışı C4S-kanıtı değildir; bu pencerede C4S-antikoru veya disakkarit-MS ile AgRP-spesifik zenginleşme gösteren Fig yoktur.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Nigro et al. 2026: on-slide-dijesyon + DIA kütüphanesiz-aramanın düşük-bolluklu/region-spesifik protein-glikoprotein-ECM kapsamasını 2–3 kat artırdığı; yaşlı-farede sinaptik-yeniden-modelleme + CS-disakkarit sülfasyonunda ince-kayma; insan AD-LBD brainstem'de unsülfatlanmış/4-O-sülfatlanmış/total-CS azalması (özet-idddiası; hipotalamus-idddiası yok).
- Hirose et al. 2026: Slc35a3-KO'da kompleks-tip N-glikan kaybı + high-mannose artışı + tri/tetra-antennary dallanma-kaybı; core-2 O-glikan azalması; total-GAG korunmuşluğu → "SLC35A3, MGAT4-bağımlı dallanmada lokal-etkili UDP-GlcNAc tedarikçisidir; AMRS yüksek-N-glikan-dallanma bozukluğuna atfedilir" (özet-idddiası; spatial/hipotalamik-idddia yok).
- T239/T240 omurga yazar-cümleleri (yeniden-okuma, yeni sayı yok): Pearson/Fawcett sülfasyon-kodu; Yoo/Bhattacharyya ARSB-seçiciliği; Beddows/Kuczynski-Noyau AgRP-agrekan-bariyeri; Sun mikrogliya-budaması; Stoney/Wagner tanisitik-retinoid-freni — VA-155 spatial-C4S-haritasını test etmezler.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** TITLE_ABS-gövdesi "brain" terimiyle korteks/LBD ve whole-brain KO taramalarını da yakalar (duyarlılık yüksek, özgüllük düşük); `resultType=core` Fig-içeriği göstermez; hipotalamik-alt-bölge (ARC/VMH/DMH/PVN) ve AgRP/POMC-hücre-ayrımı özet-düzeyinde yoktur.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + URL yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 41760936 ✓ / 41751780 ✓ + omurga 8/8 ✓ (Europe PMC EXT_ID lite/core, `pubType=journal-article/research-article`, geri çekme/retraction işareti yok).

## BAĞLANTILAR
- **T239/T240 omurgası (yeniden listelendi, yeniden-okuma Fig-taşınmadı):** T239 §3.1 PMID 29762123, 35712345 · §3.2 PMID 23520469, 25943740 · §3.3 PMID 39294371, 37366315 · §3.4 PMID 42076135, 42543397, 28462595 · §3.5 PMID 32895577, 35568740 · T240 §3.1 PMID 39112471, 31245789 · §3.2 PMID 38001338 · §3.3 PMID 39294371, 15064421 · §3.4 PMID 26527258, 16836633, 25511584 · §3.5 PMID 39112471, 32895577 — 2024+ yenilik bu listeye eklenmedi (2024'lü omurga-üyeler zaten listede; yeni-teknik Fig yok).
- **VA-155'e bağ:** yeni spatial-C4S Fig gelmediğinden VA-155 AÇIK kalır (tur-334 Ö1–Ö2 yönünde: AgRP-spesifik-C4S haritası yok; 2024–26 MALDI-çalışmaları hipotalamik-C4S vermez); en-iyi-coğrafya Beddows-WFA + Alonge-tandem-MS olarak kalır.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (Fig-düzeyi aday yok); Nigro/Hirose VA-155 adayı değildir.
- **Açtığı veri açığı:** DIO-farede arkuat-alt-çekirdek-kontrollü (AgRP+ vs AgRP− / ARC vs VMH/DMH) C4S-antikoru veya disakkarit-MS ile 4S/6S-oran haritası hâlâ literatürde gösterilmedi.

---
- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2024–2026 L1-gövde · **Dönüm:** yeni hipotalamik-C4S Fig yok (S-teknik 2 / Fig-düzeyi dahil 0)
- **Arama damgası:** S_VA155-teknik + 2 EXT_ID-doğrulama yukarıda verbatim, 2026-11-04
