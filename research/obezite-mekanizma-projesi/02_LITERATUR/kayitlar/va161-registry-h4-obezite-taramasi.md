# ÇALIŞMA KAYDI — VA-161: H4-ligandı × obezite/ağırlık randomize çalışma registry + Europe PMC taraması (TASLAK)

## KÜNYE (Başlık; Yazarlar/yıl/dergi; DOI/PMID; Tam metne erişildi mi evet/hayır; Supplement okundu mu; Kayıt tarihi/kaydeden: 2026-11-04 / VA-161 registry altoturumu)
- Başlık: VA-161 — H4-ligandı (toreforant / histamine H4 / H4 antagonist) × obezite/ağırlık randomize çalışma varlığı taraması: ClinicalTrials.gov + Europe PMC [TASLAK — registry taraması, tam metin yok]
- Yazarlar/yıl/dergi: Yok (birincil makale değil; registry + indeks taraması). Kaynaklar: ClinicalTrials.gov API v2 (2026-11-04 sorgusu), Europe PMC REST (2026-11-04 sorgusu), program durumu için Synapse/Ozmosi/AdisInsight kayıt özetleri.
- DOI/PMID: Yok (tarama kaydı). Doğrulanan örnekler: NCT02295865 (ClinicalTrials.gov API), NCT01862224 (ClinicalTrials.gov API), PMID 30543876 (Europe PMC EXT_ID sorgusu, hitCount 1, DOI 10.1016/j.mce.2018.12.006).
- Tam metne erişildi mi: HAYIR (yalnızca registry kayıt alanları + Europe PMC lite/core üstverisi + program özet sayfaları okundu).
- Supplement okundu mu: HAYIR (uygulanamaz).
- Kayıt tarihi/kaydeden: 2026-11-04 / VA-161 registry altoturumu.
- T244 omurga makaleleri (Zhao 2019 adipoz-browning; Rossbach/Cowden H4R-KO; Frankel/Schirmer klinik; Strakhova santral) YENİDEN OKUNMADI — görev yasağı gereği yeniden çıkarım yazılmadı.

## SINIFLANDIRMA (D kodu önerisi + gerekçe; E kodu + doz/maruziyet karşılaştırması; İlgili katman L1-L10; İlgili hipotez H37; Rakip model)
- D kodu önerisi [TASLAK]: D0 — dedicated H4-ligandı × obezite/ağırlık birincil sonlanımlı randomize çalışma bulunamadı; o nedenle obezite endikasyonlu çalışma kodu üretilemez.
  - Gerekçe: Aşağıdaki VERİ tablosundaki registry hitCount'ları (K1: sayı = kayıt/hitCount, abstract cümlesi veri değildir).
- E kodu önerisi + doz/maruziyet karşılaştırması [TASLAK]: E-yok — maruziyet karşılaştırması yapılamaz; toreforant psoriasis kolunda 3/30/60 mg QD × 12 hf ve RA kolunda 30 mg QD kayıtlıdır ancak bunlar obezite maruziyeti değildir, doz karşılaştırması kurulamaz.
- İlgili katman: L-kayıt (registry/literatür-varlık taraması; L1-L10 biyoloji katmanına bulgu taşımaz) [TASLAK].
- İlgili hipotez: H37 (H4-işareti × ağırlık) — bu tarama H37'yi test etmez, yalnızca insan RCT varlığını yoklar [TASLAK].
- Rakip model: Dermatit/artrit/astım endikasyonlu H4 çalışmaları obezite çalışması sayılamaz (görev kuralı); ağırlık yalnızca advers-olay/yan değişken olabilir, birincil-kanıt sayılmaz [TASLAK].

## TASARIM (Model sistemi; n; Süre; Maruziyet/müdahale; Kontrol; Randomizasyon; Körleme; Birincil sonlanım; Ölçüm yöntemi; Registry no + K9 protokol uyumu)
- Model sistemi: İn-saniye registry/literatür varlık taraması (deney değil). T244 makaleleri yeniden okunmadı.
- n: ClinicalTrials.gov sorgu toplamları + Europe PMC hitCount (aşağıda). Tekil hasta n'si yok.
- Süre: Sorgu tarihi 2026-11-04; kayıtların primaryCompletion tarihleri VERİ'de.
- Maruziyet/müdahale: Yok (tarama). Kayıtlı müdahaleler yalnızca örnek teşkil eder (toreforant/JNJ-38518168).
- Kontrol: Yok.
- Randomizasyon: Yok (tarama düzeyinde uygulanamaz). Kayıtlı çalışmaların kendi randomizasyonu VERİ'de not edildi.
- Körleme: Yok (tarama).
- Birincil sonlanım (bu taramanın): Dedicated H4-ligandı × obezite/ağırlık birincil sonlanımlı randomize çalışma var mı? (evet/hayır) — sonuç: HAYIR [TASLAK].
- Ölçüm yöntemi (K1 uyumu):
  - ClinicalTrials.gov API v2 `query.term` + `countTotal` + `totalCount`; her kaydın `primaryOutcomes.measure` alanı ağırlık-birincil mi değil mi diye işaretlendi.
  - Europe PMC REST `search?query=TITLE_ABS:...&format=json`, `hitCount` + `resultList.result[].title/pmid` listelendi; abstract cümlesi sayıya katılmadı.
  - PMID/registry-no doğrulama: Europe PMC `search?query=EXT_ID:<pmid>&format=json`; geri çekilme notu için `publicationStatus`/`hasEvaluations` ve başlık kontrolü.
- Registry no + K9 protokol uyumu: NCT02295865 ve NCT01862224 ClinicalTrials.gov API'den doğrulandı (aşağıda). K9: protokol-sorgu eşleşmesi birebir kaydedildi; API `query.term` gevşek eşleşme verdiği için yanlış-pozitif (psoriasis) ayrıca not edildi. Bu kayıt K9-dışı çıkarım üretmez [TASLAK].

## VERİ (tablo: Sonlanım | Kontrol | Müdahale | Mutlak fark | % fark | CI/p | Kaynak Fig/Tab; + Dağılım ölçüsü SD/SEM/IQR; Baz değer K8; Doz-yanıt K4; Zaman seyri; Dropout/ITT; Figürden-okunan ek veriler)
K1 uyarısı: Sayılar yalnızca registry-kaydı / Europe PMC hitCount'udur; abstract cümlesi veri değildir. Tam metne erişilemediği için tüm satırlar TASLAK etiketlidir, iddia üretmez.

| Sonlanım (tarama sorusu) | Kontrol | Müdahale / Sorgu | Mutlak fark / Sayı | % fark | CI/p | Kaynak Fig/Tab |
|---|---|---|---|---|---|---|
| Dedicated H4 × obezite RCT var mı? (ClinicalTrials.gov: toreforant OR "histamine H4" AND obesity/overweight/body weight/weight loss) | — | Sorgu: `(toreforant OR histamine H4) AND (obesity OR overweight OR body weight OR weight loss)` | totalCount = 1, ancak dönen tek kayıt NCT02295865 psoriasis (yanlış-pozitif/gevşek eşleşme); dedicated obezite kaydı = 0 [TASLAK] | — | — | ClinicalTrials.gov API v2 JSON `totalCount`, 2026-11-04 |
| Dedicated JNJ-38518168 × obesity RCT var mı? | — | Sorgu: `query.term=JNJ-38518168+obesity` | totalCount = 0 [TASLAK] | — | — | ClinicalTrials.gov API v2 JSON `totalCount:0`, 2026-11-04 |
| Toreforant program havuzu büyüklüğü | — | Sorgu: `query.term=JNJ-38518168` | totalCount = 10 [TASLAK] | — | — | ClinicalTrials.gov API v2 JSON `totalCount:10`, 2026-11-04 |
| NCT02295865 birincil sonlanımı ağırlık-birincil mi? | Plasebo (n=~62 toplam, 4 kol) | Toreforant 3/30/60 mg QD × 12 hf, psoriasis | Ağırlık-birincil: HAYIR. Birincil: "PASI 75 yanıtı % katılımcı, 12. hf" [TASLAK] | — | — | NCT02295865 `outcomesModule.primaryOutcomes[0].measure`; `overallStatus: COMPLETED`; `primaryCompletion: 2016-03-11` |
| NCT01862224 birincil sonlanımı ağırlık-birincil mi? | Plasebo→JNJ-38518168 (RA, MTX üstüne) | JNJ-38518168 30 mg QD × 52 hf | Ağırlık-birincil: HAYIR. Birincil: "RA biyobelirteç değerlendirmesi (sinovyal biyopsi/kan), 52. hf'ye kadar" [TASLAK] | — | — | NCT01862224 `outcomesModule.primaryOutcomes[0]`; `overallStatus: TERMINATED` (gerekçe: NCT01679951'de etkinlik yokluğu) |
| Toreforant astım kaydı (harici indeks) ağırlık-birincil mi? | Plasebo | JNJ-38518168, persistan astım | Ağırlık-birincil: HAYIR (endikasyon astım) [TASLAK] | — | — | NCT01823016 (GtoPdb/ClinicalTrials.gov başlığı); detay API'den çekilmedi, tam metin yok |
| Europe PMC TITLE_ABS taraması isabet sayısı | — | Sorgu: `TITLE_ABS:("H4 receptor" OR "histamine H4") AND TITLE_ABS:(obesity OR "body weight" OR adipose OR lipolysis OR browning) AND TITLE_ABS:(randomized OR trial OR humans OR patients)` | hitCount = 6 [TASLAK] | — | — | Europe PMC REST JSON `hitCount:6`, `resultType:lite`, 2026-11-04 |
| Europe PMC 6 isabetin H4-ligandı obezite RCT'si olma durumu | — | 6 başlık: (1) PMID 30543876 safra-asidi/adiposit; (2) PMID 33361348 RIPK3/NAFLD; (3) PMID 31132314 MLKL/NAFLD; (4) PMID 19367438 RIP140/morbid obezite; (5) PMID 8335808 TAMI-8 tromboliz; (6) PMID 8510708 heparin/egzersiz-astımı | H4-ligandı × obezite randomize çalışma = 0/6 [TASLAK] | — | — | Europe PMC `resultList.result[].title/pmid` (lite), 2026-11-04 |
| Toreforant program durumu (durduruldu/devam) | — | Synapse 2026-04-03: "Drug Highest Phase Discontinued Phase 2"; Ozmosi: "Inactive"; AdisInsight: "No development reported" (psoriasis/pruritus) | Durum: DURDURULDU / inaktif (Faz 2'de terk) [TASLAK — program özet sayfası, tam metin değil] | — | — | Synapse/Ozmosi/AdisInsight özetleri, erişim 2026-11-04 |
| PMID doğrulama + geri çekilme taraması (örnek) | — | `EXT_ID:30543876` sorgusu | hitCount = 1, DOI 10.1016/j.mce.2018.12.006, `publicationStatus: ppublish`, `hasEvaluations: N`; geri çekilme notu görülmedi [TASLAK] | — | — | Europe PMC REST `EXT_ID:30543876&resultType=core`, 2026-11-04 |

- Dağılım ölçüsü SD/SEM/IQR: Yok (tarama; hasta-düzeyi veri yok) [TASLAK].
- Baz değer K8: Yok (ağırlık baz değeri kayıtlı çalışmalarda birincil değil; dedicated çalışma yok) [TASLAK].
- Doz-yanıt K4: Kurulamaz (obezite maruziyeti yok; psoriasis 3/30/60 mg ve RA 30 mg obezite-doz eğrisi değildir) [TASLAK].
- Zaman seyri: Yok (dedicated çalışma yok) [TASLAK].
- Dropout/ITT: Yok (tarama) [TASLAK].
- Figürden-okunan ek veriler: Yok (figür okunmadı) [TASLAK].
- Dermatit/artrit/astım kayıtları dedicated obezite çalışması DEĞİLDİR (görev kuralı gereği ayrı sayıldı; yukarıda ağırlık-birincil HAYIR olarak işaretlendi) [TASLAK].

## VERİDEN ÇIKARDIĞIMIZ (Ne gösteriyor; Ne göstermiyor/aşırı-okuma uyarısı; K6 nedensellik etiketi + gerekçe; K7 ters-nedensellik; İnsana çeviri mesafesi)
- Ne gösteriyor [TASLAK]: Kayıt-sayımı düzeyinde, 2026-11-04 itibarıyla ClinicalTrials.gov'da dedicated H4-ligandı × obezite/ağırlık birincil sonlanımlı randomize çalışma kaydı yoktur (JNJ-38518168+obesity totalCount 0; geniş sorguda dönen tek kayıt psoriasis yanlış-pozitifidir). Europe PMC başlık/özet indeks sorgusunda 6 isabet vardır ancak başlık düzeyinde hiçbiri H4-ligandı obezite RCT'si değildir. Toreforant programı Faz 2'de durdurulmuş/inaktif görünmektedir.
- Ne göstermiyor / aşırı-okuma uyarısı [TASLAK]: Bu YOKLUK, H4 mekanizmasının etkisiz olduğunu GÖSTERMEZ; yalnızca insan RCT kaydının bulunamadığını gösterir. Ağırlık advers-olay olarak geçmiş olabilir ama birincil-kanıt sayılmaz. Abstract cümlelerinden etkinlik çıkarılamaz (K1). Program durum özetleri (Synapse/Ozmosi) tam metin değildir.
- K6 nedensellik etiketi + gerekçe [TASLAK]: K6-uygulanamaz (maruziyet-sonuç çifti yok; nedensellik kurulamaz).
- K7 ters-nedensellik [TASLAK]: Değerlendirilemez (dedicated çalışma yok).
- İnsana çeviri mesafesi [TASLAK]: Çok uzak — insan H4 × ağırlık RCT kanıtı kayıt düzeyinde sıfırdır; T244 omurga zinciri yeniden okunmadığı için çeviri kurulmadı.

## YAZAR İDDİASI (ayrı bölüm; veriyle uyumu)
- Bu kayıt birincil yazar iddiası içermez (registry taramasıdır) [TASLAK].
- Harici program özetlerinin iddiası (Synapse/Ozmosi/AdisInsight): Toreforant Faz 2'de durduruldu/inaktif; psoriasis'te 30/60 mg plasebodan büyük ancak önceden tanımlanmış başarı eşiğini karşılamadı, astımda eozinofilik popülasyonda yarar göstermedi (NCATS/Wikipedia özetleri). Uyum: Registry durumlarıyla (COMPLETED psoriasis, TERMINATED RA) yön olarak tutarlıdır ancak tam metin okunmadığı için doğrulanmış iddia sayılmaz [TASLAK].
- Veriyle uyumu: Uyum değerlendirmesi yapılamaz (tam metin yok) [TASLAK].

## ZAYIFLIKLAR (Metodolojik; İstatistik; K11 finansman — geçersiz kılar; K10 tekrarlanabilirlik)
- Metodolojik [TASLAK]: (1) ClinicalTrials.gov API `query.term` gevşek eşleşme yapar (obezite sorgusunda psoriasis kaydı döndü); JNJ kodu + obesity sıfır sonucu ile çapraz doğrulama yapıldı ancak tam bağımsız çift-tarama yapılmadı. (2) Europe PMC TITLE_ABS sorgusu H4 kısaltması nedeniyle yanlış-pozitif üretir (RIPK3/RIP140/TAMI-8 gibi); başlık taramasıyla elendi, tam metin taraması yapılmadı. (3) Dermatit/artrit/astım kayıtlarının ikincil ağırlık verisi (advers-olay) taranmadı — görev dışı bırakıldı. (4) T244 omurga makaleleri bilerek okunmadı; zincir bağı kurulmadı.
- İstatistik [TASLAK]: Sayılar hitCount/totalCount'tur; CI/p/güç hesabı uygulanamaz. Sıfır bulgu, yokluğun kanıtı değildir.
- K11 finansman [TASLAK]: Geçersiz kılma değerlendirmesi yapılamaz (sponsor alanı yalnızca Janssen olarak görüldü; tam metin ve fon beyanı okunmadı).
- K10 tekrarlanabilirlik [TASLAK]: Sorgu dizeleri ve tarih bu kayıtta birebir verildi; aynı API/REST ile tekrarlanabilir. Ancak API indekslemesi zamanla değişir; totalCount'lar 2026-11-04 anlıktır.

## BAĞLANTILAR (Desteklediği/zayıflattığı iddia-no; madencilikten çıkan okunacaklar; açtığı veri açığı)
- Desteklediği/zayıflattığı iddia-no: Yok (yeni iddia üretilmedi; tüm bulgular TASLAK). Zincir T244 omurgasına (Zhao 2019; Rossbach/Cowden H4R-KO; Frankel/Schirmer; Strakhova) varırsa mevcut iddia-no'lara (957-960) bağlanmalıdır; bu kayıtta yeniden çıkarım yazılmadı.
- Madencilikten çıkan okunacaklar: Yok (görev tek arama ile sınırlı; yeni okuma önerilmedi) [TASLAK].
- Açtığı veri açığı [TASLAK]: (1) İnsan H4-ligandı × ağırlık birincil sonlanımlı RCT kaydı yoktur — H37 insan kanıt açığı sürmektedir. (2) Mevcut toreforant RA/astım/psoriasis kayıtlarında ağırlık/advers-olay verisi ikincil olarak mevcut olabilir ancak bu taramanın kapsamı dışındadır.
