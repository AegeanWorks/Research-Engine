# ÇALIŞMA KAYDI — VA-157 MCAS × ağırlık registry + konfounder iskeleti (TASLAK)

## KÜNYE (2026-11-04 / VA-157 registry)
- Başlık: MCAS × ağırlık registry taraması (ClinicalTrials.gov) + MCAS-kohort kilo-sinyali baskın-konfounder iskeleti (H1-antihistaminik + kortikosteroid + POTS/EDS + disotonomi-aktivite-kısıtı).
- Yazarlar/yıl/dergi: Yok (birincil çalışma değil; registry + indeks tarama kaydı). Tarama tarihi: 2026-11-04. Kaydeden: VA-157 altoturumu.
- DOI/PMID: Yok (tarama kaydı). Doğrulanan harici ID'ler: NCT06573723, NCT06327685, NCT06748001 (ClinicalTrials.gov API v2, 2026-11-04); PMID 20706200, PMID 40675372 (Europe PMC REST `EXT_ID`, her biri hitCount=1).
- Tam metne erişildi mi: HAYIR — yalnızca registry kayıt alanları + Europe PMC lite/core üstverisi okundu. Bu kayıttaki tüm bulgular TASLAK'tır, iddia üretmez.
- Supplement okundu mu: Hayır (uygulanamaz).
- Kayıt tarihi/kaydeden: 2026-11-04 / VA-157 registry altoturumu.
- K1 uyarısı: Aşağıdaki sayılar registry kaydı / Europe PMC hitCount sayılarıdır; abstract cümlesi veri değildir.

## SINIFLANDIRMA
- D kodu önerisi + gerekçe: D-taslak (registry/literatür varlık taraması + konfounder iskeleti). Gerekçe: Hipotez testi yok; yalnızca kayıt-varlığı + birincil-sonlanım sınıflaması ve konfounder başlık-düzeyi iskelet.
- E kodu önerisi + doz/maruziyet karşılaştırması: E0 — maruziyet karşılaştırması yok. Setirizin/loratadin doz-maruziyet çıkarımı yapılmadı; kortikosteroid doz verisi işlenmedi.
- İlgili katman L1-L10: L-seviye ataması yok (yöntem kaydı); içerik olarak insan klinik katmanına bakıldı, bulgu taşınmadı.
- İlgili hipotez: MCAS × vücut ağırlığı ilişkisi sorgulandı.
- Rakip model: Mastositoz endikasyonlu çalışmaların MCAS-ağırlık verisi taşıdığı varsayımı — reddedildi; klonal≠MCAS kuralı gereği mastositoz kayıtları ayrı sayıldı, MCAS kanıtı sayılmadı (her iki kolda geçerli).

## TASARIM (iki-kol sorgular + tarihler)
- KOL-1 Registry: ClinicalTrials.gov API v2 `query.term` + `countTotal`, 2026-11-04. Verilen dizge `(MCAS OR "mast cell activation syndrome" OR mastocytosis) AND (weight OR BMI OR obesity OR "body weight")` API'de parçalı yaklaşımla koşturuldu (API `query.term` gevşek eşleşme yapar; tam Boole eşdeğeri birebir koşturulmadı):
  1. `query.term=mastocytosis+obesity` → totalCount=1 (NCT06573723).
  2. `query.term=mastocytosis+avapritinib` → totalCount=9 (örnekler: NCT06327685, NCT06748001, NCT07255638).
  3. `query.term=mast cell activation syndrome` → totalCount=102 (geniş/yanlış-pozitif ağırlıklı; dedicated MCAS × ağırlık kaydı ayıklandı — sonuç: 0).
  Her kaydın PRIMARY OUTCOME alanı ağırlık-birincil mi değil mi diye işaretlendi.
- KOL-1 Europe PMC: `TITLE_ABS:("mast cell activation syndrome") AND TITLE_ABS:(weight OR BMI OR obesity)` → hitCount=8 (2026-11-04, `resultType=lite`). Başlık/pubType düzeyinde dedicated MCAS-obezite RCT'si ayıklandı.
- KOL-2 Konfounder: Başlık-düzeyi iskelet; T241–518 yeniden okunmadı, yalnızca bağlandı. Yeni Fig-sayısı taşıyan kaynaklar bu kayda alınmadı (K12f tavanı — çıkarıldı).
- PMID/registry-no doğrulama: Europe PMC REST `search?query=EXT_ID:<pmid>&format=json&resultType=core` (2026-11-04); geri çekme notu için `publicationStatus` / `hasEvaluations` / başlık kontrolü.
- Registry no + K9 protokol uyumu: K9 protokol kaydı bu altoturumda tutulmadı; uyum beyanı yok. Registry-no doğrulaması ClinicalTrials.gov API v2 üzerinden yapıldı.

## VERİ (iki tablo; TASLAK)
K1 gereği bu bölümde etkililik sayısı YOKTUR; yalnızca registry/isabet sayımları + başlık-düzeyi sınıflama vardır.

**Tablo 1 — ClinicalTrials.gov: kayıt-no / birincil sonlanım / durum (TASLAK):**

| Kayıt-no | Başlık (kısa) | Durum | Primary outcome (registry metni) | Ağırlık-birincil mi? | Kaynak |
|---|---|---|---|---|---|
| NCT06573723 | Nadir-hastalık makro-registry'si (mastositoz dahil) | RECRUITING (gözlemsel) | Genel-sağkalım / mortalite / ilk-tedaviye-süre / demografik-epidemiyolojik profil (8 birincil) | HAYIR — ağırlık birincil değil | ClinicalTrials.gov API v2 (2026-11-04) — TASLAK |
| NCT06327685 | Avapritinib + desitabin, SM-AHN Faz 1 | RECRUITING | Önerilen Faz-2 dozu (RP2D, ≤6 ay) | HAYIR — klonal mastositoz çalışması; MCAS kanıtı değil | ClinicalTrials.gov API v2 (2026-11-04) — TASLAK |
| NCT06748001 | Avapritinib rollover (mastositoz) | RECRUITING | SAE/AESI/bırakmaya-yol-açan-AE insidansı (~4 yıl) | HAYIR — güvenlik-birincil; klonal≠MCAS | ClinicalTrials.gov API v2 (2026-11-04) — TASLAK |
| NCT07255638 | Avapritinib ISM gözlemsel (Almanya) | RECRUITING (gözlemsel) | MC-QoL skor-değişimi (6. ay) | HAYIR — QoL-birincil; ağırlık birincil değil | ClinicalTrials.gov API v2 (2026-11-04) — TASLAK |
| (MCAS × weight sorgu havuzu) | `mast cell activation syndrome` totalCount=102 | karışık | — | Dedicated MCAS × ağırlık-birincil RCT kaydı = 0 (gevşek-eşleşme ayıklaması sonrası) | ClinicalTrials.gov API v2 (2026-11-04) — TASLAK |

- Dağılım ölçüsü SD/SEM/IQR: Yok. Baz değer K8: Yok. Doz-yanıt K4: Yok. Zaman seyri: Yok. Dropout/ITT: Yok. Figürden-okunan ek veriler: Yok (K12f tavanı gereği Fig-sayısı alınmadı).

**Tablo 2 — Konfounder iskeleti: baskın-konfounder × kilo-sinyali yönü (TASLAK, başlık-düzeyi):**

| Konfounder | MCAS-kohortundaki mekanizma (iskelet) | Kilo-sinyalini açıklama yönü | Dayanak (doğrulama durumu) |
|---|---|---|---|
| H1-antihistaminik (setirizin/loratadin) kronik kullanımı | Reçeteli H1 kullanımı obezite ile ilişkili (NHANES); MCAS kohortunda yaygın-sürekli maruziyet | Yukarı-yönlü kilo-sinyalini açıklar (ilaç-etkisi, hastalık-etkisi değil) | PMID 20706200 (Ratliff 2010, Obesity; EXT_ID hitCount=1 doğrulandı; `publicationStatus: ppublish`, geri çekme notu yok — 2026-11-04; tam metin okunmadı — TASLAK) |
| Kortikosteroid eş-maruziyet | MCAS alevlenmelerinde sistemik steroid; bilinen kilo-artışı + iştah etkisi; doz-süre kaydı kohortlarda eksik | Yukarı-yönlü sinyali açıklar; doz-ayarlı analiz yoksa yanlılık | Başlık-düzeyi iskelet; bu kayda PMID/Fig alınmadı — TASLAK (T241–518'e bağ, yeniden okuma yok) |
| POTS/EDS tanı-karışması | MCAS-POTS-EDS üçlü birlikteliği; EDS/POTS kohortları MCAS kohortuna karışır; tanı eşiği merkezden-merkeze değişir | Karışma-yanlılığı: kilo-farkı tanı-kompozisyonundan gelir | Başlık-düzeyi iskelet — TASLAK (T241–518'e bağ, yeniden okuma yok) |
| Disotonomi-aktivite-kısıtı | POTS/disotonomi → ortostatik intolerans → adım/aktivite kısıtı → enerji-tüketimi düşüşü | Kilo-sinyalini hastalık-dışı yoldan açıklar (aktivite aracılığı) | Başlık-düzeyi iskelet — TASLAK (T241–518'e bağ, yeniden okuma yok) |

- Europe PMC notu: TITLE_ABS MCAS × ağırlık sorgusunda hitCount=8; başlık düzeyinde hiçbiri dedicated MCAS-obezite RCT'si değil. Tek içeriksel isabet: PMID 40675372 (Afrin 2025, Am J Med Sci — MCAS'ta GLP-1RA olgu serisi, n=47; EXT_ID hitCount=1 doğrulandı, geri çekme notu yok — ancak olgu serisi nedensellik kurmaz; bu kayda sayı alınmadı — TASLAK).
- Geri çekme notu: 20706200 ve 40675372 core kayıtlarında retraction bayrağı görülmedi (2026-11-04; tam metin/retraction veritabanı taranmadı — TASLAK).

## VERİDEN ÇIKARDIĞIMIZ (Ne gösteriyor; Ne göstermiyor; K6 + K7; İnsana çeviri mesafesi)
- Ne gösteriyor (TASLAK): 2026-11-04 itibarıyla verilen dizgeyle ClinicalTrials.gov'da ağırlık-birincil dedicated MCAS çalışması kaydı yoktur (mastositoz kayıtları klonal endikasyonlu ve ağırlık-birincil değil). MCAS kohortlarındaki kilo-sinyali için dört başlıklı baskın-konfounder iskeleti kuruldu (H1 + steroid + POTS/EDS + aktivite-kısıtı).
- Ne göstermiyor / aşırı-okuma uyarısı: Bu "yokluk", MCAS-ağırlık ilişkisinin olmadığını GÖSTERMEZ; yalnızca bu veri tabanında bu sorguyla erişilebilen kayıt düzeyinde varlık taramasıdır. Abstract cümlesinden etkililik sonucu çıkarılmadı (K1). K8 karşılanmadı (mutlak + baz yok) — sayı-yorumu yapılamaz.
- K6 nedensellik etiketi + gerekçe: K6-uygulanamaz (maruziyet-sonuç çifti yok; konfounder iskeleti nedensellik kurmaz, yalnızca alternatif-açıklama listeler).
- K7 ters-nedensellik: Değerlendirilemedi (etkililik verisi yok; kohort-tasarımı bu kayıtta yok).
- İnsana çeviri mesafesi: Çok uzak — insan MCAS-ağırlık RCT kanıtı kayıt düzeyinde görünmüyor; çeviri için önce dedicated kayıt/RCT gerekir.

## YAZAR İDDİASI (ayrı bölüm; veriyle uyumu)
- Bu kayıt bir tarama kaydıdır; yazar iddiası yok.
- Harici yazar iddiaları (NCT sponsor özetleri, Ratliff/Afrin özetleri) veri olarak alınmadı; uyum değerlendirmesi yapılmadı (K1 — abstract cümlesi veri değildir).

## ZAYIFLIKLAR
- Metodolojik: (1) ClinicalTrials.gov API `query.term` gevşek eşleşme yapar; verilen Boole dizgesinin tam eşdeğeri birebir koşturulmadı, parçalı geçişlerle yaklaşıldı. (2) Sadece ClinicalTrials.gov bakıldı; ICTRP/EU-CTIS/EudraCT taranmadı. (3) Europe PMC sorgusu TITLE_ABS ile sınırlı; MeSH/tam-metin isabetleri kaçabilir. (4) Makale tam metinleri okunmadı — tüm sınıflamalar başlık/pubType/registry metnine dayanır (TASLAK). (5) KOL-2 iskeleti başlık-düzeyidir; doz-süre ve tanı-kriteri detayı çıkarılmadı.
- İstatistik: Güç/örneklem hesabı yok (varlık taraması). hitCount/totalCount küçük sayılardır; duyarlılık testi yapılmadı.
- K11 finansman: Sponsor bilgisi çıkarılmadı; finansman değerlendirmesi yok (geçersiz kılmaz).
- K10 tekrarlanabilirlik: Sorgu dizgeleri + erişim tarihi (2026-11-04) yukarıda verildi; aynı REST/API çağrılarıyla tekrarlanabilir. API indekslemesi zamanla değişir; totalCount'lar anlıktır.

## BAĞLANTILAR (942-943 + 518'e bağ + veri açığı)
- Desteklediği/zayıflattığı iddia-no: Yeni iddia üretilmedi (TASLAK kuralı). Zincir T241–518'e varırsa iddia-no 518'e bağlanır; MCAS-ağırlık hattı iddia-no 942-943'e bağlanır — yeniden okuma ve yeniden çıkarım yazılmadı.
- Madencilikten çıkan okunacaklar: Yok (görev tek arama ile sınırlı; yeni Fig-sayısı taşıyan kaynaklar K12f tavanı gereği çıkarıldı).
- Açtığı veri açığı: (1) ICTRP/EU-CTR'de MCAS × ağırlık-birincil kayıt var mı? (2) MCAS kohortlarında H1/steroid doz-süre ayarlı kilo-analizi mevcut mu? (3) POTS/EDS kompozisyonu raporlanan MCAS-ağırlık kohortu var mı?
