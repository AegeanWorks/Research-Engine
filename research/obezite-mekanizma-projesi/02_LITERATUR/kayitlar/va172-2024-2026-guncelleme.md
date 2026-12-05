# VA-172 2024–2026 Güncelleme — Tek Pencere Taraması

> VA-172 TEK-arama-dizesi yeni-pencere · T256 omurgası sonrası 2024–2026 · NNS-kilo güncellemesi var mı · Fig-düzeyi adaylar + sorgu-izi.

---

## KÜNYE
- **Başlık:** VA-172 NNS-kilo 2024–2026 yeni-pencere güncellemesi
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-172 güncelleme
- **Kapsam:** YALNIZCA 2024–2026 yeni-pencere taraması. Defter/ledger/Z-skor/sentez işlemi YOK.
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (+ seçili PMID'lerde `core`) başlık/özet düzeyi; Fig/Tab açılmadı
- **Supplement okundu mu:** hayır (Fig-çıkarımı bu kayıtta yapılmadı)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **Tür:** Literatür pencere-taraması kaydı (Fig-düzeyi aday taraması).
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama izi; Fig/Tab düzeyinde kilo-sayı çıkarımı bu kayıtta yok; yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L1 (insan RCT/kohort-avı) / L2 (mekanizma/mikrobiyota) / L9 (kılavuz-yankı)
- **İlgili hipotez kartı:** VA-172 (NNS tüketim zaman serisi + prospektif kilo bağı) · T256 omurgası yeniden okundu, yalnızca bağ
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Ana sorgu (verbatim, TEK arama-dizesi):**
  `(sucralose OR aspartame OR saccharin OR "non-nutritive sweetener") AND TITLE_ABS:(weight OR BMI OR obesity) AND PUB_YEAR:[2024 TO 2026]`
- **Tekrar-üretim URL'si:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(sucralose%20OR%20aspartame%20OR%20saccharin%20OR%20%22non-nutritive%20sweetener%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20PUB_YEAR:%5B2024%20TO%202026%5D&format=json&pageSize=25&resultType=lite`
- **Çalıştırma:** 2026-11-04 · `resultType=lite` · `pageSize=25` · ilk-25 lite tarandı
- **Dönen:** ana sorgu `hitCount=529` (isabet/dönen kontrolü yapıldı)
- **Daraltma iz-sorgusu (aynı gün):** `TITLE_ABS:("non-nutritive sweetener" OR "non-sugar sweetener") AND TITLE_ABS:(weight OR BMI OR obesity) AND PUB_YEAR:[2024 TO 2026]` → `hitCount=14`; ilk-10 lite tarandı (stevia/anlatı-derleme + eritritol/POUNDS-lost + kesitsel-kraving ağırlıklı)
- **PMID doğrulama:** aşağıdaki PMID'ler Europe PMC REST `search` (lite/core) ile tekil döndü; `pubType` içinde `retraction / retracted / withdrawal` YOK. Geri çekilme notu arandı, bulunamadı.
- **Limit:** Başlık/özet düzeyi; tam metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1).

## VERİ ⟵ *yalnızca Fig/Tab sayıları; abstract sayıları tabloya girmez (K1)*
| Aday | Fig/Tab VA-172-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Li D 2026 *J Endocrinol Invest* 49(1):11-24. **PMID 40913681** — 19 RCT meta-analiz (T256 omurga §2.2) | **yok — çıkarılmadı** (omurga kaydı; bu pencerenin yeni Fig'i değil) | — | Europe PMC core 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Romo-Romo A 2025 *Clin Nutr ESPEN* 69:733-744. **PMID 40907790** — 30-gün sukraloz RCT (T256 omurga §2.5) | **yok — çıkarılmadı** (omurga kaydı) | — | Europe PMC core 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Kalin K 2026 *J Endocr Soc* 10(6):bvag096. **PMID 42131794** — 14 fazla-kilolu bireyde 3-ay sakarin pilot (T256 omurga §2.5) | **yok — çıkarılmadı** (omurga kaydı) | — | Europe PMC core 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Wulandari DT 2026 *Int J Mol Sci* 27(18):8377. **PMID 42794802** — 10 RCT sukraloz-mikrobiyota SR+MA (T256 omurga §2.5) | **yok — çıkarılmadı** (omurga kaydı) | — | Europe PMC core 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Ayoub-Charette S 2026 *Appl Physiol Nutr Metab* 51:1-11. **PMID 41990199** — LNCS kanıt/tartışma çözümü (T256 omurga §2.5) | **yok — çıkarılmadı** (omurga kaydı; WHO-2023-yankı taşıyıcısı) | — | Europe PMC core 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Andersen SSH 2026 *Nutrients* 18(17):2863. **PMID 42739035** — SWEET alt-çalışma: tatlandırıcıların akut+uzamış postprandiyal substrat-oksidasyonu/EE/glukoz/insülin RCT'si | **yok — çıkarılmadı** (yeni-pencere Fig-adayı; Fig açılmadı) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi, Fig-aday |
| Pang MD 2026 *Int J Obes* 50:2102-2112. **PMID 42230988** — SWEET alt-çalışma: uzun-dönem tatlandırıcıların adipoz gen-ekspresyonu/adiposit-morfolojisi RCT'si | **yok — çıkarılmadı** (yeni-pencere Fig-adayı; Fig açılmadı) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi, Fig-aday |
| Atary-Sheetryt I 2026 *PLoS One* 21(2):e0341825. **PMID 41739765** — gıda-katkısı maruziyeti + diyet-örüntüsü + fazla-kilo kesitseli | **yok — çıkarılmadı** (kesitsel; prospektif-kilo Fig'i değil; Fig-aday DEĞİL) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| Haroun D 2025 *Prev Med Rep* 56:103166. **PMID 40687058** — BAE kadın-üniversitelilerde NNS-kullanım trendi | **yok — çıkarılmadı** (tek-ülke kesitsel trend; VA-172 zaman-serisi Fig'i değil; bağlam) | — | Europe PMC lite 2026-11-04 | Başlık/özet düzeyi |
| WHO 2023 *Use of non-sugar sweeteners: WHO guideline*. **PMID 37256996** (kitap/kılavuz kaydı) | **yok — çıkarılmadı** (kılavuz ≠ birincil-veri; koşullu öneri) | — | Europe PMC lite 2026-11-04 doğrulandı | Kılavuz-yankı notu |
| Gebremichael B 2025 *Matern Child Nutr* 21(1):e13737. **PMID 39344708** — maternal-LCS SR+MA (T256 omurga §2.4) | **yok — çıkarılmadı** (omurga kaydı) | — | Europe PMC lite 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Suez J 2022 *Cell* 185:3307-3328.e19. **PMID 35987213** — kişiselleştirilmiş NNS-glukoz-tolerans RCT'si (Suez-replikasyon çapası) | **yok — çıkarılmadı** (2022; pencere-dışı çapa) | — | Europe PMC lite 2026-11-04 doğrulandı | Replikasyon-notu çapası |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok (ülke-düzeyi NNS-türü ortak-seri kurulamadı)
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** yok (aday Fig yok; abstract sayıları tabloya girmez)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2024–2026 penceresinde NNS-kilo güncellemesi VAR (boş-değil): en az 2 yeni-pencere insan-RCT Fig-adayı (SWEET: 42739035, 42230988) + 1 kesitsel-bağlam (41739765) + 1 tek-ülke trend-bağlamı (40687058). T256 omurgası (40913681, 40907790, 42131794, 42794802, 41990199) Europe PMC'de 5/5 tekil doğrulandı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) `hitCount=529` "kilo-sinyali" DEĞİLDİR (çoğunluk derleme/hayvan/in-vitro + tatlandırıcı-adı gürültüsü); (ii) kesitsel-bağlam (41739765) prospektif-kilo kanıtı değildir; (iii) Haroun 2025 tek-ülke/kadın-üniversite trendi VA-172 ülke-serisi değildir; (iv) WHO-2023 (37256996) birincil-veri değildir.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde sayı çıkarımı yapılmadı; K1 karşılanmadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri-çıkarımı yok (T256'daki ters-nedensellik çerçevesi korunur)
- **İnsana çeviri mesafesi:** kurulamaz — veri yok
- **Kesitsel≠prospektif notu:** kesitsel-sinyal çıksaydı dahi kohort-kanıtı sayılmayacaktı.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Andersen 2026 (42739035): tatlandırıcı/tatlılık-artırıcıların akut+uzamış postprandiyal substrat-oksidasyonu, enerji-harcaması, glukoz/insülin etkilerini SWEET RCT'sinde test iddiası (yön/büyüklük bu kayıtta çıkarılmadı).
- Pang 2026 (42230988): uzun-dönem tatlandırıcıların adipoz-doku işlev belirteçleri, adiposit-morfolojisi ve metabolik-sağlık etkilerini SWEET RCT'sinde test iddiası (yön/büyüklük çıkarılmadı).
- Ayoub-Charette 2026 (41990199): RCT'ler şeker-ikamesinde yarar gösteriyor; kohort verileri ters-nedensellik taşıyor; mekanistik kanıt major advers-etkiyi desteklemiyor; WHO-2023 koşullu-öneri yankısı (kılavuz ≠ birincil-veri).
- WHO 2023 (37256996): kilo-kontrolü için NNS-kullanımına karşı koşullu öneri (düşük-kesinlik kanıt; birincil-veri değil).
- Suez-sonrası-replikasyon notu: Wulandari 2026 (42794802) 10 RCT havuzunda sukraloz-alfa-diversite etkisiz; Kalin 2026 (42131794) 3-ay sakarinde klemp-insülin-duyarlılığı ve kilo değişmedi — Suez-2022 (35987213) kişiselleştirilmiş-glukoz-bozulma sinyalinin koşulsuz-genellenmesine karşı yönde, heterojenlik-lehine iz.
- T256 omurga yazar-cümleleri (yeniden-okuma, yeni sayı yok): Li 2026 şeker-ikamesinde −0.79 kg; Espinosa kohort +0.05 kg/m² anlamsız + endüstri-fonu-duyarlılığı; Fulgoni LCS-kullanıcı SES/ters-nedensellik; Li-2022-maternal +0.19 BMI-z vs Gebremichael-2025 null — VA-172 prospektif-kilo sorusunu test etmezler.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ana sorgu geniş-gürültülü (529 isabet; derleme/hayvan/in-vitro + stevia/eritritol taşması); lite-kayıt Fig-içeriği göstermez; Fig-adaylık başlık/özet düzeyinde kaldı.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** ana sorgu + iz-sorgu + tekrar-üretim URL yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 40913681 ✓ / 40907790 ✓ / 42131794 ✓ / 42794802 ✓ / 41990199 ✓ / 42739035 ✓ / 42230988 ✓ / 41739765 ✓ / 40687058 ✓ / 37256996 ✓ / 39344708 ✓ / 35987213 ✓ (Europe PMC lite/core, `pubType` içinde retraction/geri-çekme işareti yok).
- **Kapsam sınırı:** T256 yeniden-okundu ama Fig-taşınmadı; ledger/sentez/Z-skor işlem YOK (görev yasağı).

## BAĞLANTILAR
- **T256 omurgası (yeniden listelendi, yeniden-okuma Fig-taşınmadı):** §2.2 PMID 40913681, 36866485, 28394643, 32449201 · §2.3 PMID 36500986 (+36866485) · §2.4 PMID 36501127, 39344708 · §2.5 PMID 40907790, 42131794, 42794802, 41990199 · §2.6 PMID 33254907, 38917625 · kılavuz PMID 37256996 — 2024+ yenilik bu listeye eklenmedi.
- **VA-172'ye bağ:** yeni-pencere Fig-adayları 42739035 / 42230988 (öncelikli); 41739765 / 40687058 arka-plan; Fig-çıkarımı yapacak kişi tam metinden N, bazal BMI/kilo, Δkg/ΔBMI, takip süresi, kontrol kolunu çıkarsın.
- **Europe PMC doğrulama bağlantıları:**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40913681%20OR%20EXT_ID:40907790%20OR%20EXT_ID:42131794%20OR%20EXT_ID:42794802%20OR%20EXT_ID:41990199&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42739035%20OR%20EXT_ID:42230988%20OR%20EXT_ID:41739765%20OR%20EXT_ID:40687058&format=json&resultType=lite`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37256996%20OR%20EXT_ID:39344708%20OR%20EXT_ID:35987213&format=json&resultType=lite`
- **Geri çekilme:** seçili 12 PMID'de `pubType` içinde çekilme yok; Europe PMC kaydında çekilme notu görülmedi.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** 42739035, 42230988 (Fig-aday; tam-metinden çıkarım sonraki iş).
- **Açtığı veri açığı:** ülke-düzeyi NNS-türü tüketim + obezite-prevalans ortak-serisi ve prospektif-kilo atfedilebilir-risk hâlâ kurulamadı; VA-172 AÇIK kalır.

---
- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2024–2026 NNS-kilo · **Dönüm:** güncelleme VAR (ana 529 / daraltma 14 / Fig-adayı 2 + bağlam 2)
- **Arama damgası:** TEK ana-sorgu + 1 iz-sorgu + EXT_ID-doğrulamalar yukarıda verbatim, 2026-11-04
