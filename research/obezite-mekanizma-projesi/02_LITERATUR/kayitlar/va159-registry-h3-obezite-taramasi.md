# ÇALIŞMA KAYDI — VA-159 H3-ligandı × obezite/ağırlık randomize çalışma registry + Europe PMC taraması (TASLAK)

## KÜNYE (Başlık; Yazarlar/yıl/dergi; DOI/PMID; Tam metne erişildi mi evet/hayır; Supplement okundu mu; Kayıt tarihi/kaydeden: 2026-11-04 / VA-159 registry altoturumu)
- Başlık: H3-ligandı (pitolisant / H3 antagonist / H3 inverse agonist / NNC 38-1049) × obezite/ağırlık randomize çalışma varlığı taraması — ClinicalTrials.gov + Europe PMC.
- Yazarlar/yıl/dergi: Yok (birincil çalışma değil; registry/literatür tarama kaydı). Tarama tarihi: 2026-11-04. Kaydeden: VA-159 registry altoturumu.
- DOI/PMID: Yok (tarama kaydı). Doğrulanan harici ID'ler: NCT06366464, NCT02611687 (örnek narkolepsi kontrolü), NCT01375270 (ilgisiz isabet), NCT05536011, PMID 42797407 / 41140453 / 31978866 (Europe PMC EXT_ID ile doğrulandı, her biri hitCount=1).
- Tam metne erişildi mi: Kısmi — ClinicalTrials.gov registry kayıtlarına web üzerinden erişildi (evet); Europe PMC özet/REST kayıtlarına erişildi (evet); makale tam metinlerine erişilmedi (hayır). Bu nedenle bu kayıttaki tüm bulgular TASLAK etiketlidir, iddia üretmez.
- Supplement okundu mu: Hayır (registry taramasında supplement yok).
- Kayıt tarihi/kaydeden: 2026-11-04 / VA-159 registry altoturumu.
- K1 uyarısı: Aşağıdaki sayılar registry kaydı / Europe PMC hitCount sayılarıdır; abstract cümlesi veri değildir.

## SINIFLANDIRMA (D kodu önerisi + gerekçesi; E kodu önerisi + doz/maruziyet karşılaştırması; İlgili katman L1-L10; İlgili hipotez H37; Rakip model)
- D kodu önerisi + gerekçe: D-taslak (registry/literatür varlık taraması). Gerekçe: Hipotez testi yok; yalnızca kayıt/isabet varlığı + primary outcome sınıflaması (ağırlık-birincil mi değil mi) not edildi.
- E kodu önerisi + doz/maruziyet karşılaştırması: E0 — maruziyet karşılaştırması yok. Pitolisant/NNC 38-1049 doz-maruziyet çıkarımı yapılmadı; registry primary outcome metni dışında doz verisi işlenmedi.
- İlgili katman L1-L10: L-seviye ataması yok (yöntem kaydı); içerik olarak insan randomize kanıt katmanına (L-klinik) bakıldı, bulgu yok.
- İlgili hipotez H37: H3-ligandı × vücut ağırlığı ilişkisi sorgulandı.
- Rakip model: Narkolepsi/EDS endikasyonlu çalışmaların ağırlık verisi de taşıdığı varsayımı — reddedildi (aşağıda ayrı sayıldı; dedicated obezite çalışması değiller).
- T242 omurga notu: Takahashi 2002, Malmlöf 2005, Yoshimoto 2006, Chiba 2009, Clapp 2012, Kotańska 2018, Dauvilliers 2019, Plazzi 2025, Tokita 2006, Díaz 2019, Zhao 2026 Cell Rep YENİDEN OKUNMADI; zincir onlara varırsa iddia-no'ya bağlanır, yeniden çıkarım yazılmadı.

## TASARIM (Model sistemi; n; Süre; Maruziyet/müdahale; Kontrol; Randomizasyon; Körleme; Birincil sonlanım; Ölçüm yöntemi; Registry no + K9 protokol uyumu)
- Model sistemi: ClinicalTrials.gov API v2 + Europe PMC REST taraması (insan çalışması varlık taraması; hayvan çalışması taranmadı).
- ClinicalTrials.gov sorgu mantığı (verilen dizge): (pitolisant OR "H3 receptor antagonist" OR "H3 inverse agonist" OR "NNC 38-1049") AND (obesity OR overweight OR "body weight" OR "weight loss") — recruiting/completed/terminated kapsamı; her kaydın PRIMARY OUTCOME'u not edildi (ağırlık-birincil mi değil mi).
- Uygulanan geçişler (2026-11-04):
  1. `query.term=pitolisant obesity` → dönen: NCT06366464 (PWS). Tam liste sayımı bu geçişte istenmedi.
  2. `query.term=pitolisant` (countTotal=true) → totalCount=39 (kontrol: pitolisant evreni narkolepsi ağırlıklı).
  3. `query.term=H3 receptor antagonist obesity` → dönen örnek: NCT01375270 (glukolipotoksisite/T2D; H3 ilacı yok — ilgisiz isabet).
  4. `query.term=pitolisant weight` → örneklenen ilk kayıtlar: NCT05536011 (gebelik registry'si, gözlemsel), NCT07903220 RETRACE (NT1 gözlemsel) — ikisi de dedicated obezite RCT değil.
  5. `query.term=NNC 38-1049` (countTotal=true) → totalCount=0.
- Europe PMC sorgu dizgesi (verilen): TITLE_ABS:("H3 receptor antagonist" OR "H3 inverse agonist" OR pitolisant) AND TITLE_ABS:(obesity OR "body weight" OR "weight loss") AND TITLE_ABS:(randomized OR randomised OR trial OR placebo).
  - Geçiş A (filtresiz): hitCount=3.
  - Geçiş B (PUB_YEAR:[2020 TO 2026] filtreli): hitCount=3 (aynı 3 kayıt).
- Europe PMC ID doğrulama (REST `EXT_ID:<pmid>`): 42797407 → hitCount=1 doğrulandı; 41140453 → hitCount=1 doğrulandı; 31978866 → hitCount=1 doğrulandı. Geri çekme notu araması: Europe PMC kayıtlarında retraction/geri çekme bayrağı görülmedi (2026-11-04; tam metin okunmadığı için TASLAK).
- n / Süre / Randomizasyon / Körleme: Tarama kaydı olduğu için yok (her birincil çalışmanın kendi n/süre/randomizasyonu bu kayda veri olarak alınmadı).
- Birincil sonlanım (bu kaydın): "Dedicated H3 × obezite randomize çalışma var mı; varsa primary outcome ağırlık-birincil mi?" — Ölçüm yöntemi: registry primary outcome metni + Europe PMC hitCount/başlık/pubType.
- Registry no + K9 protokol uyumu: K9 protokol kaydı bu altoturumda tutulmadı; uyum beyanı yok. Registry-no doğrulaması ClinicalTrials.gov API v2 üzerinden yapıldı (NCT numaraları yukarıda).

## VERİ (tablo: Sonlanım | Kontrol | Müdahale | Mutlak fark | % fark | CI/p | Kaynak Fig/Tab; + Dağılım ölçüsü SD/SEM/IQR; Baz değer K8; Doz-yanıt K4; Zaman seyri; Dropout/ITT; Figürden-okunan ek veriler)
- K1 gereği bu bölümde etkililik sayısı YOKTUR; yalnızca registry/isabet sayımları vardır. Tam metne erişilemeyen her satır TASLAK'tır.

**ClinicalTrials.gov — kayıt-no / birincil sonlanım / durum (TASLAK):**

| Kayıt-no | Başlık (kısa) | Durum | Primary outcome (registry metni) | Ağırlık-birincil mi? | Kaynak |
|---|---|---|---|---|---|
| NCT06366464 | Pitolisant Prader-Willi Sendromu Faz 3 | RECRUITING | PROMIS-SRI T-skoru ile EDS şiddeti değişimi (Baseline–77. gün) | HAYIR — uyku-birincil; hiperfaji HQ-CT + FSZQ yalnızca sekonder | ClinicalTrials.gov API v2 kaydı (2026-11-04 erişim) — TASLAK |
| NCT02611687 (örnek narkolepsi kontrolü) | Pediatrik narkolepsi pitolisant vs plasebo | COMPLETED (sonuçlu) | Ullanlinna Narkolepsi Skalası (UNS) değişimi, 8 hafta | HAYIR — uyku-birincil | ClinicalTrials.gov API v2 kaydı — TASLAK |
| NCT01375270 (H3+obezite sorgusunda ilgisiz isabet) | Glukolipotoksisite ve Tip 2 Diyabet | COMPLETED | İnsülin sekresyonu (24 saat) | HAYIR — H3 ilacı yok, dedicated obezite-H3 çalışması değil | ClinicalTrials.gov API v2 kaydı — TASLAK |
| NCT05536011 (pitolisant weight sorgu örneği) | WAKIX gebelik registry'si | RECRUITING (gözlemsel) | Majör konjenital malformasyon | HAYIR — gözlemsel, dedicated obezite RCT değil | ClinicalTrials.gov API v2 kaydı — TASLAK |
| NNC 38-1049 sorgusu | — | totalCount=0 | — | Dedicated kayıt YOK | ClinicalTrials.gov API v2 `countTotal` — TASLAK |

- Dağılım ölçüsü SD/SEM/IQR: Yok (etkililik verisi alınmadı).
- Baz değer K8: Yok.
- Doz-yanıt K4: Yok (registry doz metni çıkarılmadı).
- Zaman seyri: Yok.
- Dropout/ITT: Yok (NCT02611687 sonuç bölümünde akış mevcut ancak bu taramaya sayı alınmadı — K1).
- Figürden-okunan ek veriler: Yok.

**Europe PMC — isabet sayımı (TASLAK):**

| Geçiş | Sorgu | Dönen/isabet | Kaynak |
|---|---|---|---|
| A filtresiz | TITLE_ABS H3 × ağırlık × randomized/trial/placebo | hitCount=3 | Europe PMC REST `format=json&pageSize=100` — TASLAK |
| B 2020–2026 filtreli (`PUB_YEAR:[2020 TO 2026]`) | Aynı + yıl filtresi | hitCount=3 (aynı 3 kayıt) | Europe PMC REST — TASLAK |

**Europe PMC — 3 isabetin dökümü (başlık düzeyinde; tam metin okunmadı — TASLAK):**

| PMID (doğrulama) | Yazar/yıl/dergi | Başlık | Tür | Dedicated H3 × obezite RCT mi? |
|---|---|---|---|---|
| 42797407 (EXT_ID hitCount=1 doğrulandı) | Oh / 2026 / Pharmaceuticals | Precision Pharmacotherapy for Obstructive Sleep Apnea… | review | HAYIR (derleme) — TASLAK |
| 41140453 (EXT_ID hitCount=1 doğrulandı) | Figard / 2025 / eClinicalMedicine | Effect of sleep apnoea interventions… umbrella review of meta-analyses of RCTs | umbrella review | HAYIR (H3 denemesi değil) — TASLAK |
| 31978866 (EXT_ID hitCount=1 doğrulandı) | Lecendreux / 2020 / Sleep Med | Pharmacokinetics of pitolisant in children and adolescents with narcolepsy | clinical trial (PK) | HAYIR — narkolepsi PK çalışması, dedicated obezite çalışması değil — TASLAK |

- Geri çekme notu: 3 kaydın Europe PMC pubType/flag alanında retraction işareti görülmedi (2026-11-04; TASLAK — tam metin/retraction veritabanı taranmadı).
- Narkolepsi/uyku endikasyonlu çalışmalar: Yukarıdaki NCT02611687, NCT05536011, PMID 31978866 ve PWS çalışması (NCT06366464) dedicated obezite çalışması olarak SAYILMADI (görev kuralı gereği ayrı sayıldı).

## VERİDEN ÇIKARDIĞIMIZ (Ne gösteriyor; Ne göstermiyor/aşırı-okuma uyarısı; K6 nedensellik etiketi + gerekçe; K7 ters-nedensellik; İnsana çeviri mesafesi)
- Ne gösteriyor (TASLAK): Verilen dizgelerle 2026-11-04'te dedicated H3-ligandı × obezite/ağırlık randomize çalışma kaydı/isabeti bulunamadı (ClinicalTrials.gov'da ağırlık-birincil H3 kaydı 0; Europe PMC RCT-filtreli başlık sorgusunda 3 isabetin hiçbiri dedicated H3-obezite RCT değil).
- Ne göstermiyor / aşırı-okuma uyarısı: Bu "yokluk" bulgusu H3 mekanizmasının etkisiz olduğunu GÖSTERMEZ; yalnızca bu iki veri tabanında bu iki dizgeyle erişilebilen kayıt düzeyinde varlık taramasıdır. Abstract cümlesinden etkililik sonucu çıkarılmadı (K1). Sorgu dışı kaynaklar (ICTRP, EU-CTR, şirket boru hattı, preklinik) taranmadı.
- K6 nedensellik etiketi + gerekçe: K6 yok (nedensellik testi yapılmadı; varlık taraması).
- K7 ters-nedensellik: Değerlendirilemedi (etkililik verisi yok).
- İnsana çeviri mesafesi: Çok uzak — insan obezitesinde H3 randomize kanıtı bu taramada kayıt düzeyinde görünmüyor; çeviri için önce dedicated kayıt/RCT gerekir (TASLAK).

## YAZAR İDDİASI (ayrı bölüm; veriyle uyumu)
- Bu kayıt bir tarama kaydıdır; yazar iddiası yok.
- Harici yazar iddiaları (NCT kayıt sponsor özetleri, derleme özetleri) veri olarak alınmadı; uyum değerlendirmesi yapılmadı (K1 — abstract cümlesi veri değildir).

## ZAYIFLIKLAR (Metodolojik; İstatistik; K11 finansman — geçersiz kılmaz; K10 tekrarlanabilirlik)
- Metodolojik: (1) ClinicalTrials.gov API `query.term` serbest-metindir; verilen Boole dizgesinin tam eşdeğeri API'de birebir koşturulmadı, parçalı geçişlerle yaklaşıldı. (2) Sadece ClinicalTrials.gov bakıldı; ICTRP/EU-CTIS/EudraCT taranmadı. (3) Europe PMC sorgusu TITLE_ABS ile sınırlı; MeSH/tam-metin isabetleri kaçabilir. (4) Makale tam metinleri okunmadı — tüm sınıflamalar başlık/pubType/registry metnine dayanır (TASLAK).
- İstatistik: Güç/örneklem hesabı yok (varlık taraması). hitCount=3 küçük sayıdır; filtre duyarlılığı test edilmedi.
- K11 finansman: Sponsor bilgisi çıkarılmadı; finansman değerlendirmesi yok (geçersiz kılmaz).
- K10 tekrarlanabilirlik: Sorgu dizgeleri + URL'ler + erişim tarihi (2026-11-04) yukarıda verildi; aynı REST/API çağrılarıyla tekrarlanabilir. Tam tekrar için ICTRP eklenmesi veri açığıdır.

## BAĞLANTILAR (Desteklediği/zayıflattığı iddia-no; madencilikten çıkan okunacaklar; açtığı veri açığı)
- Desteklediği/zayıflattığı iddia-no: Yeni iddia üretilmedi (TASLAK kuralı). Varsa H37 altındaki mevcut iddia-nolara zincirleme bu kaydın dizininden yapılır; T242 omurga makalelerine yeniden çıkarım yazılmadı.
- Madencilikten çıkan okunacaklar: Yok (tam metin okunmadı). Aday olarak yalnızca registry-no/PMID listesi bırakıldı: NCT06366464, NCT02611687, PMID 42797407, PMID 41140453, PMID 31978866.
- Açtığı veri açığı: (1) ICTRP/EU-CTR'de H3 × obezite kaydı var mı? (2) NCT06366464 PWS çalışmasının hiperfaji sekonder sonucu (HQ-CT) yayımlandığında ağırlık-birincil olmayan ama ağırlıkla ilgili insan verisi doğar mı? (3) NNC 38-1049'un klinik kaydı gerçekten yok mu (şirket arşivi/Novo boru hattı)?
