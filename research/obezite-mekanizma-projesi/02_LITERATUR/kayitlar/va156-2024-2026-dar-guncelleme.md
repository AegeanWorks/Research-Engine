# TARAMA KAYDI — VA-156 tanycyte-ALDH1A1 × PNN-sülfasyon 2024–2026 dar-güncelleme

> VA-156 TEK-arama-dizesi dar-güncelleme · T239/T240 sonrası değil 2024–2026 tamamı · L1-gövde (TITLE_ABS) × PUB_YEAR filtresi · Fig-düzeyi aday yoksa sorgu-iz + "bulunamadı" kaydı.

---

## KÜNYE
- **Başlık:** VA-156 tanycyte-ALDH1A1 × PNN-sülfasyon 2024–2026 dar-güncelleme
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-156 güncelleme
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` metadata + başlık/özet düzeyi; Fig/Tab açılmadı (aday yok)
- **Supplement okundu mu:** hayır (dahil edilebilir Fig yok)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama izi; ALDH1A1-indükleyici ↔ AgRP-C4S-reversal Fig eşleşmesi bu kayıtta yok; yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L1/L2 (tanycyte-atRA → arkuat C4S/PNN)
- **İlgili hipotez kartı/kartları:** VA-156 (tanisitik atRA restorasyonunun AgRP C4S skarını in vivo geri çevirmesi; kart sonucu tekrar okunmadı, yalnızca bağ)
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Sorgu dizesi (verbatim, TEK L1-gövde):**
  - `S_VA156-dar: TITLE_ABS:(ALDH1A1 OR RALDH1) AND TITLE_ABS:(tanycyte OR hypothalamus OR "perineuronal net" OR aggrecan OR "chondroitin sulfate") AND PUB_YEAR:[2024 TO 2026]`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(ALDH1A1%20OR%20RALDH1)%20AND%20TITLE_ABS:(tanycyte%20OR%20hypothalamus%20OR%20%22perineuronal%20net%22%20OR%20aggrecan%20OR%20%22chondroitin%20sulfate%22)%20AND%20PUB_YEAR:%5B2024%20TO%202026%5D&format=json&pageSize=10&resultType=lite`
- **Filtreler:** Europe PMC `resultType=lite`; yıl filtresi sorgu-içi `PUB_YEAR:[2024 TO 2026]`; dil filtresi yok; T239/T240 omurga makaleleri yeniden-okuma için listelendi, sayım dışı bırakıldı
- **Dönen / dahil sayıları:**
  - S_VA156-dar (L1-gövde): **dönen hitCount=1** (2026-11-04, `resultType=lite`); tek isabet preprint `PPR1226638`, PMID yok
  - Kontrol-geniş (gövde-dışı, iz): `(ALDH1A1 OR RALDH1) AND (tanycyte OR hypothalamus OR "perineuronal net" OR aggrecan OR "chondroitin sulfate") AND PUB_YEAR:[2024 TO 2026]` → **dönen hitCount=141**, ilk-25 lite taramasında ALDH1A1×tanycyte×PNN-sülfasyon üçlüsünü birlikte ölçen Fig yok (çoğunluk kanser/hypothalamus gürültüsü)
  - Kontrol-ultra-dar (iz): `TITLE_ABS:(ALDH1A1) AND TITLE_ABS:(tanycyte) AND PUB_YEAR:[2024 TO 2026]` → **dönen hitCount=0**
  - S-dogrulama: `EXT_ID:39294371 OR EXT_ID:39112471 OR EXT_ID:38001338` → **3/3 tekil eşleşti**; geri çekme işareti 0
  - **Dahil (Fig/Tab düzeyinde VA-156 doğrudan-sonlanımı): 0 — bulunamadı**

## VERİ ⟵ *yalnızca Fig/Tab/supplement sayıları; abstract sayıları tabloya girmez (K1)*

| Aday | Fig/Tab VA-156-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| PPR1226638 Selles-bioRxiv 2026 (oksitosin-astrosit geri-beslemesi) | **yok — çıkarılamadı** (başlık-düzeyi text-mine isabeti; ALDH1A1×tanycyte×C4S üçlü Fig yok) | — | Europe PMC lite 2026-11-04; PMID yok, inEPMC N | Preprint, Fig açılmadı |
| Geniş-141 ilk-25 (örn. PMID 42549257, 41176453, 38988691, 39299992, 41621070, 41615800) | **yok — üçlü-kombinasyon Fig yok** (tanycyte derlemesi / hipofiz-RALDH / kuş-tanycyte-transkriptomik / intraventriküler-retinoid-protokolü; AgRP-C4S-reversal ölçümü içermez) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi, Fig çıkarılmadı |
| T239/T240 omurga 2024'lüler (PMID 39294371, 39112471, 38001338) | **bu kayda yeni sayı taşınmadı** (omurga kaydı; VA-156 üçlüsünü test etmez) | — | Europe PMC lite 2026-11-04 doğrulandı | Yeniden-okuma notu aşağıda |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** yok (aday Fig yok; abstract sayıları tabloya girmez)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2024–2026 penceresinde L1-gövde dar kesişiminde **VA-156 doğrudan-sonlanımını (ALDH1A1-indükleyici → tanycytic atRA restorasyonu → AgRP-C4S/C6S düşüşü → set-point) Fig-düzeyinde ölçen YENİ çalışma bulunamadı**. Ultra-dar 0 isabet; dar-tek-isabet preprint Fig-dışı; geniş-141 ilk-25'i üçlüyü kurmuyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) hitCount=141 "ALDH1A1-PNN ilişkisi var" demek DEĞİLDİR (çoğunluk kanser/hipotalamus gürültüsü + RALDH-hipofiz + tanycyte-derleme); (ii) intraventriküler-retinoid-protokolü (PMID 41621070) yöntem-kaydıdır, ALDH1A1-indüksiyon × C4S-reversal verisi değildir; (iii) insan VMH/arkuat tek-hücre atlası (PMID 41615800) zemin-veridir, müdahale-reversal değildir.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde maruziyet-sonuç eşleşmesi yok; K1 karşılanamadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri yok
- **İnsana çeviri mesafesi:** kurulamaz — veri yok
- **Flannery-benzeri yıkım notu (reversal-sütununa GİRMEZ):** Alonge 2020 ChABC-hipotalamik-mikroenjeksiyon (PMID 32895577) matriks-YIKIM çalışmasıdır; VA-156 seçici-restorasyon/reversal sorusuna doğrudan-kanıt değildir — K5 aleyhte/sınır bağlamında kalır, bu kaydın VERİ tablosuna alınmadı.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Selles-bioRxiv 2026 (PPR1226638): astrosit-aracılı oksitosin pozitif-geri-besleme döngüsü (preprint iddiası; ALDH1A1-tanycyte-PNN iddiası yok).
- T239/T240 omurga yazar-cümleleri (yeniden-okuma, yeni sayı yok): Pearson/Fawcett sülfasyon-kodu; Yoo/Bhattacharyya ARSB-seçiciliği; Beddows/Kuczynski-Noyau AgRP-agrekan-bariyeri; Sun mikrogliya-budaması; Stoney/Wagner tanisitik-retinoid-freni — VA-156 üçlü-müdahalesini test etmezler.
- 2024+ "yeni" sanılanlar zaten omurgada: Beddows 2024 (39294371, T239 §3.3/T240 §3.3), Kuczynski-Noyau 2024 (39112471, T240 §3.1), Sun 2024 (38001338, T240 §3.2) — bu taramada YENİ okuma yapılmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** geniş-sorgu `hypothalamus` terimi 141 isabeti şişirir (kanser-ALDH1A1 + hipotalamus gürültüsü); dar-sorgu tek-preprint text-mine isabeti verir (başlık/özet ALDH1A1×tanycyte×PNN üçlüsünü taşımaz); lite-kayıt Fig-içeriği göstermez.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + URL yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 39294371 ✓ / 39112471 ✓ / 38001338 ✓ (Europe PMC EXT_ID lite, `pubType=research-article`, geri çekme/retraction işareti yok).

## BAĞLANTILAR
- **T239/T240 omurgası (yeniden listelendi, yeniden-okuma Fig-taşınmadı):** T239 §3.1 PMID 29762123, 35712345 · §3.2 PMID 23520469, 25943740 · §3.3 PMID 39294371, 37366315 · §3.4 PMID 42076135, 42543397, 28462595 · §3.5 PMID 32895577, 35568740 · T240 §3.1 PMID 39112471, 31245789 · §3.2 PMID 38001338 · §3.3 PMID 39294371, 15064421 · §3.4 PMID 26527258, 16836633, 25511584 · §3.5 PMID 39112471, 32895577 — 2024+ yenilik bu listeye eklenmedi (2024'lüler zaten omurgada).
- **VA-156'ya bağ:** yeni Fig gelmediğinden VA-156 AÇIK kalır (T240 analizindeki aday-tasarım borcu sürer); H31/H36 üç-katman kilidine yeni kaldıraç eklenmedi.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (Fig-düzeyi aday yok); Selles-preprinti VA-156 adayı değildir.
- **Açtığı veri açığı:** DIO-farede tanycyte-özgü ALDH1A1-indüksiyon/gen-transferi × arkuat-C4S-kütle/İHK × AgRP-PNN-WFA × set-point-rebound eşzamanlı-ölçümü hâlâ literatürde gösterilmedi.

---
- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2024–2026 L1-gövde · **Dönüm:** yeni VA-156 Fig yok (S-dar 1 / ultra-dar 0 / Fig-düzeyi dahil 0)
- **Arama damgası:** S_VA156-dar + 2 iz-sorgu + EXT_ID-doğrulama yukarıda verbatim, 2026-11-04
