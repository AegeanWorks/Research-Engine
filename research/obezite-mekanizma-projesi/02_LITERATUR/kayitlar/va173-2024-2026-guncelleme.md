# VA-173 2024–2026 Güncelleme — Tek Pencere Taraması

> VA-173 TEK-arama-dizesi yeni-pencere · T257 omurgası sonrası 2024–2026 · POP-adipozite güncellemesi var mı · Fig-düzeyi adaylar + sorgu-izi.

---

## KÜNYE
- **Başlık:** VA-173 POP-adipozite 2024–2026 yeni-pencere güncellemesi
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-173 güncelleme
- **Kapsam:** YALNIZCA 2024–2026 yeni-pencere taraması. Defter/ledger/Z-skor/sentez işlemi YOK.
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (+ seçili PMID'de `core`) başlık/özet düzeyi; Fig/Tab açılmadı
- **Supplement okundu mu:** hayır (Fig-çıkarımı bu kayıtta yapılmadı)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **Tür:** Literatür pencere-taraması kaydı (Fig-düzeyi aday taraması).
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama izi; Fig/Tab düzeyinde kilo-sayısı çıkarımı bu kayıtta yok; yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L1 (insan kohort/RCT-avı) / L2 (serum/biyomonitoring-trend)
- **İlgili hipotez kartı:** VA-173 (POP/pestisit serum trendi + prospektif adipozite; DDT/DDE/HCB + joint-POP serisi + prospektif kohort) · T257 omurgası yeniden okundu, yalnızca bağ
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Ana sorgu (verbatim, TEK arama-dizesi):**
  `(POP OR DDT OR DDE OR HCB OR PBDE OR HBCD) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- **Tekrar-üretim URL'si:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(POP%20OR%20DDT%20OR%20DDE%20OR%20HCB%20OR%20PBDE%20OR%20HBCD)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)%20AND%20PUB_YEAR:%5B2024%20TO%202026%5D&format=json&pageSize=25&resultType=lite`
- **Çalıştırma:** 2026-11-04 · `resultType=lite` · `pageSize=25` · ilk-25 lite tarandı
- **Dönen:** ana sorgu `hitCount=1703` (isabet/dönen kontrolü yapıldı; `POP` kısaltması popülasyon/popular gürültüsü taşır)
- **Yeni-analit iz-sorgusu (aynı gün):** `(PBDE OR HBCD OR polybrominated) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]` → `hitCount=247`; ilk-10 lite tarandı (aşağıda Ren 2026 E3N Fig-adayı; HBCD-başlıklı kayıt ilk-10'da yok)
- **PMID doğrulama:** aşağıdaki PMID'ler Europe PMC REST `search` (lite/core) ile tekil döndü; `pubType` içinde `retraction / retracted / withdrawal` YOK. `EXT_ID:... AND PUB_TYPE:"Retraction"` iz-sorgusu → `hitCount=0`. Geri çekilme notu arandı, bulunamadı.
- **Limit:** Başlık/özet düzeyi; tam metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1).

## VERİ ⟵ *yalnızca Fig/Tab sayıları; abstract sayıları tabloya girmez (K1)*
| Aday | Fig/Tab VA-173-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Gbemavo CMJ 2026 *Environ Res* 301:124420. **PMID 41966243** — MIREC prenatal-POP → çocukluk-adipozite (T257 omurga §2 + iddia-1017 eki) | **yok — çıkarılmadı** (omurga-kayıt; bu pencerenin yeni Fig'i değil) | — | Europe PMC lite 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Ren X 2026 *Int J Obes* 50:1799-1808. **PMID 42230986** — Fransız E3N kohortu diyet-PBDE alımı → obezite/fazla-kilo/kilo-alımı (yeni-analit Fig-adayı) | **yok — çıkarılmadı** (yeni-pencere Fig-adayı; Fig açılmadı) | — | Europe PMC core 2026-11-04 doğrulandı | Başlık/özet düzeyi, Fig-aday |
| Warner M 2025 *Environ Int* 196:109302. **PMID 39893912** — CHAMACOS kalıcı-organoklorin → orta-yaş kardiyometabolik (Latina tarım-kohortu) | **yok — çıkarılmadı** (yeni-pencere Fig-adayı; Fig açılmadı) | — | Europe PMC lite 2026-11-04 doğrulandı | Başlık/özet düzeyi, Fig-aday |
| Díaz-González BV 2024 *Front Endocrinol* 15:1412261. **PMID 39104810** — bariatrik-cerrahi kohortunda kalıcı/kalıcı-olmayan kirletici yükü longitüdinal | **yok — çıkarılmadı** (ters-yön: kilo-kaybı → POP-yükü; VA-173 prospektif-yönü değil; Fig açılmadı) | — | Europe PMC lite 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Terrell ML 2026 *Environ Adv* 25:100742. **PMID 42746240** — kilo-verme yardımcısı RCT'si → POP-vücut-yükü (toplum-katılımlı) | **yok — çıkarılmadı** (ters-yön RCT; maruziyet-öncelikli kohort değil; Fig açılmadı) | — | Europe PMC lite 2026-11-04 doğrulandı | Başlık/özet düzeyi |
| Pan S 2025 *Environ Sci Technol* 59:4364-4375. **PMID 39995310** — adölesan-bariatrik sonrası adipoz-doku lipofilik-POP karışımı → kan-basıncı | **yok — çıkarılmadı** (sonlanım kan-basıncı; adipozite-kohortu değil; Fig açılmadı) | — | Europe PMC lite 2026-11-04 doğrulandı | Başlık/özet düzeyi |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok (ülke-düzeyi POP-türü ortak-seri kurulamadı)
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** Ren 2026 özetinde HR-bildirimleri var (E3N, n≈66 bin kadın, ~20-yıl izlem; özet-düzeyi iddia, Fig-doğrulanmadı) — tabloya girmez; Fig-çıkarımı yapacak kişi tam metin Tab/Fig'den N, bazal BMI, Δkg/ΔBMI, izlem süresi, ayar-kümesini çıkarsın.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2024–2026 penceresinde POP-adipozite güncellemesi VAR (boş-değil): en az 2 yeni-pencere prospektif Fig-adayı (Ren 2026 E3N diyet-PBDE 42230986; Warner 2025 CHAMACOS 39893912) + T257 omurga-eki MIREC 2026 (41966243) Europe PMC'de tekil doğrulandı. Ters-yön 2 kayıt (39104810, 42746240) VA-173 maruziyet-öncelikli sorusunu test etmez ama lipofilik-tavan (yağda-sekestrasyon) bağlamıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) `hitCount=1703` "kilo-sinyali" DEĞİLDİR (çoğunluk `POP`=popülasyon gürültüsü + sediment/ekoloji/hayvan/in-vitro); (ii) bariatrik-sonrası POP-yükselmesi obesojen-kanıtı değildir (ters-yön/seferberlik); (iii) diyet-PBDE E3N özet-HR'ları Fig-doğrulanmadan etki-kanıtı sayılmaz (K1).
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde sayı çıkarımı yapılmadı; K1 karşılanmadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri-çıkarımı yok (T257'deki yaş/kohort + adipoz-depo çerçevesi korunur)
- **İnsana çeviri mesafesi:** kurulamaz — veri yok
- **Kesitsel≠prospektif notu:** kesitsel-sinyal çıksaydı dahi kohort-kanıtı sayılmayacaktı.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Ren 2026 (42230986): Fransız E3N'de daha yüksek diyet-PBDE alımı fazla-kilo/obezite/10-kg-üstü-kilo-alımı riskiyle pozitif ilişkili iddiası (özet-düzeyi; yön/büyüklük bu kayıtta çıkarılmadı).
- Warner 2025 (39893912): Kaliforniya tarım-topluluğunda kalıcı-organoklorinler → orta-yaş kardiyometabolik sonlanımlar iddiası (yön/büyüklük çıkarılmadı).
- Gbemavo 2026 MIREC (41966243): prenatal-POP → çocukluk-adipozite; çoğu sonlanım null, yalnız alt-grup sinyali iddiası (T257/iddia-1017 eki; yeni sayı yok).
- Díaz-González 2024 (39104810): bariatrik-cerrahi sonrası kirletici-vücut-yükü değişimi iddiası (ters-yön; VA-173 yönü değil).
- Terrell 2026 (42746240): kilo-verme yardımcısı RCT'sinde POP-vücut-yükü azalması test iddiası (ters-yön RCT).
- T257 omurga yazar-cümleleri (yeniden-okuma, yeni sayı yok): DDE β ~0.12–0.13 / HCB β ~0.31 çocukluk-BMI-z; maternal o,p'-DDT orta-yaş BMI +0.59; PCB'ler null; POP-serum düşüş × obezite-artış makası (Z1−) — VA-173 prospektif-sorusunu çerçeveler, test etmez.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ana sorgu `POP` kısaltması yüzünden aşırı-gürültülü (1703 isabet; popülasyon/sediment/zooplanton/ekoloji taşması); lite-kayıt Fig-içeriği göstermez; Fig-adaylık başlık/özet düzeyinde kaldı.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılar):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** ana sorgu + PBDE-iz-sorgusu + tekrar-üretim URL yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 41966243 ✓ / 42230986 ✓ (core) / 39893912 ✓ / 39104810 ✓ / 42746240 ✓ / 39995310 ✓ (Europe PMC lite/core, `pubType` içinde retraction/geri-çekme işareti yok; retraction-iz `hitCount=0`).
- **Kapsam sınırı:** T257 yeniden-okundu ama Fig-taşınmadı; ledger/sentez/Z-skor işlem YOK (görev yasağı).

## BAĞLANTILAR
- **T257 omurgası (yeniden listelendi, yeniden-okuma Fig-taşınmadı):** E1-derlemeler (Cano-Sancho 2017, Stratakis 2022, Mohd Efendy Goon 2024); E2-seri (He 2025, Chen 2026); E3-kohort (La Merrill 2020, MIREC 2026, CHAMACOS 2025) + iddia-1017–1021 — 2024+ yenilik bu listeye eklenmedi.
- **VA-173'e bağ:** yeni-pencere Fig-adayları 42230986 (öncelikli, bromlu-yeni-analit) / 39893912 (öncelikli, OK-pestisit prospektif); 39104810 / 42746240 ters-yön bağlam; Fig-çıkarımı yapacak kişi tam metinden N, bazal BMI/kilo, Δkg/ΔBMI, takip süresi, ayar-kümesini çıkarsın.
- **Yeni-analit (PBDE/HBCD-bromlu) notu:** PBDE-iz `hitCount=247`; ilk-10'da Fig-adayı Ren 2026 E3N (42230986, diyet-PBDE → obezite) + Long 2026 toprak-ikamesi (42950971, ekoloji; Fig-aday DEĞİL) + McGrath 2026 aile-maruziyeti (42336084, maruziyet-değerlendirme; adipozite-kohortu değil); **HBCD-başlıklı Fig-adayı ilk-10'da yok — bulunamadı.**
- **Europe PMC doğrulama bağlantıları:**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41966243%20OR%20EXT_ID:39104810%20OR%20EXT_ID:42746240%20OR%20EXT_ID:39893912%20OR%20EXT_ID:39995310&format=json&resultType=lite`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42230986&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41966243%20OR%20EXT_ID:39104810%20OR%20EXT_ID:42746240%20OR%20EXT_ID:39893912%20OR%20EXT_ID:39995310%20AND%20PUB_TYPE:%22Retraction%22&format=json&resultType=lite`
- **Geri çekilme:** seçili 6 PMID'de `pubType` içinde çekilme yok; retraction-iz `hitCount=0`; Europe PMC kaydında çekilme notu görülmedi.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** 42230986, 39893912 (Fig-aday; tam-metinden çıkarım sonraki iş).
- **Açtığı veri açığı:** ülke-düzeyi DDT/DDE/HCB-türü serum + obezite-prevalans ortak-serisi ve joint-POP prospektif-adipozite modeli hâlâ kurulamadı; VA-173 AÇIK kalır.

---
- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2024–2026 POP-adipozite · **Dönüm:** güncelleme VAR (ana 1703 / PBDE-iz 247 / Fig-adayı 2 + omurga-eki 1 + ters-yön bağlam 2)
- **Arama damgası:** TEK ana-sorgu + 1 PBDE/HBCD-iz-sorgusu + EXT_ID-doğrulamalar yukarıda verbatim, 2026-11-04
