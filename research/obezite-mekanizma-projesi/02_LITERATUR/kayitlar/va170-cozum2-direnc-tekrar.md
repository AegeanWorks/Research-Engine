# VA-170 ÇÖZÜM-2 — DİRENÇLİ-TEKRAR-AVI (T376 L2) — TASLAK

> **Durum: TASLAK** — tam metin Fig/Supplement doğrulanmadı; yalnızca Europe PMC REST + abstract tarandı. Fig-seviyesi bağımsız tekrar iddiası üretmez.
> **Arama-dizisi (tek string):** `(Cardenas AND TITLE_ABS:(adiposity OR obesity)) OR TITLE_ABS:(PFAS AND placental AND prospective)`
> **Kural:** figürler + supplementler yalnızca. Abstract cümleleri VERİ değildir.
> **PLASEBO-TAVANI:** Plasebo-kolu-etkileşiminin (Cardenas-paterni) nedensel-kanıt-olarak taşınamazlığı; etkileşim-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.
> **Omurga yeniden okunmadı. Ledger/Z/sentez/iddia/INDEX'e dokunulmadı.**
> **Kayıt tarihi / kaydeden:** 2026-11-05 / T376 swarm worker (VA-170 AJAR-resolution-2, L2 dirençli-tekrar)

---

## ARAMA ÖZETİ
- Kaynak: Europe PMC REST `search?query=` (resultType=core, pageSize=25, ilk-25 dilimlendi).
- REST URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(Cardenas%20AND%20TITLE_ABS:(adiposity%20OR%20obesity))%20OR%20TITLE_ABS:(PFAS%20AND%20placental%20AND%20prospective)&format=json&pageSize=25&resultType=core`
- Hit: 469 (2026-11-05).
- Neden gürültülü: `Cardenas` yazar-soyadı eşleşmesi baskın (Cárdenas-Mazón, Cárdenas L, Cardenas-Duran, Saucedo-Cardenas, Cárdenas-Oyarzo vb. + alakasız obezite başlıkları). İkinci kol `TITLE_ABS:(PFAS AND placental AND prospective)` daraltmıyor; ilk-25'te plasental-transfer + nörogelişim + derleme kayıtları var.
- İndeks çalışma (kıyas, yeniden okunmadı — T369 bağlamından taşınan özet): Cardenas ve ark. 2018, DPP/DPPOS izlem kohortu, n=957; plasebo kolunda 2 kat toplam-PFAS ≈ +1.80 kg (9. yıl) iddiası; yaşam-tarzı kolunda etki-yok paterni. Bu patern PLASEBO-TAVANI'na tabidir.

## SONUÇ: repeat-found? HAYIR (Fig-seviyesinde) → TASLAK

---

## KÜNYE (Aday-1 — elenen / bağımsız-değil)
- **Başlık:** Joint Associations of Prenatal Per- and Polyfluoroalkyl Substances and Metal Mixtures with Adiposity in Childhood and Adolescence
- **Yazarlar / yıl / dergi:** Hernandez-Castro I. ve ark. (son yazar Cardenas A.) / 2026 / Environ Sci Technol (DOI 10.1021/acs.est.6c01336)
- **DOI / PMID:** 10.1021/acs.est.6c01336 / PMID 42333904 / PMCID PMC13348671
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır
- **Kohort:** Project Viva, n=845, prenatal (ilk-trimester plazma 6 PFAS + eritrosit 5 esansiyel + 6 esansiyel-olmayan metal) → çocukluk/ergen BMI-z + DXA yağ-kitle indeksleri
- **PLASEBO-TAVANI kararı:** TAŞINAMAZ. (a) Cardenas-ortak-yazarlı (bağımsız laboratuvar değil); (b) pencere/sonlanım farklı (prenatal-maruziyet → çocuk adipozitesi; erişkin plasebo-kilo-alımı değil); (c) PFAS-metal karışımı (BKMR) — tekil-PFAS Cardenas-etkisiyle birebir eşleşmiyor. Etkileşim/karışım katsayısı nedensel-kanıt sayılmadı.
- **TEKRAR kararı:** BAĞIMSIZ-TEKRAR DEĞİL (aynı Project-Viva ailesi + aynı yazar ağı).

## SINIFLANDIRMA (Aday-1)
- **D kodu:** D0 (insan prospektif kohort; D1–D9 hayvan/hücre dışı)
- **E kodu:** E-kapsam dışı (insan gözlensel) · **Gerekçe:** doz ___ ; insanda ölçülen aralık ___ ; oran ___ kat
- **İlgili katman(lar):** yazılmadı (senteze dokunulmaz)
- **İlgili hipotez kartı(kartları):** yazılmadı
- **Rakip model bağlantısı:** yazılmadı

## TASARIM (Aday-1)
- **Model sistemi:** insan; Project Viva anne-çocuk kohortu (n=845)
- **n:** toplam 845 ; grup karşılaştırması BKMR persentil-kontrastı (75. vs 50., 25. vs 50.) ; **biyolojik replikat** yok (gözlensel) / teknik replikat yok
- **Süre:** prenatal → orta-çocukluk / erken-ergen / geç-ergen izlemi (yıl detayı Fig olmadan doğrulanmadı)
- **Maruziyet / müdahale:** ilk-trimester plazma 6 PFAS + eritrosit metalleri (karışım)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** BKMR medyan-referans (50. persentil)
- **Randomizasyon:** yok (gözlensel) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** doğrulanmadı (protokol okunmadı) — BMI-z, DXA toplam/trunkal yağ-kitle indeksi
- **Ölçüm yöntemi:** tartı/boy (BMI-z) + DXA (detay Fig/Method görülmedi)
- **Kayıt (registry) no ve protokol uyumu:** (K9) — bakılmadı → TASLAK

## VERİ ⟵ *sayılar buraya; yorum yok* (Aday-1 — özetten, Fig görülmedi)

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI-z orta-çocukluk (yüksek PFAS+non-esansiyel metal karışımı, 75. vs 50.) | 50. persentil referans | — | +0.17 | — | %95 CrI 0.06–0.28 | Abstract iddiası — Fig/Tab görülmedi |
| BMI-z erken-ergen (75. vs 50.) | 50. persentil referans | — | +0.14 | — | %95 CrI 0.02–0.25 | Abstract iddiası — Fig/Tab görülmedi |
| DXA toplam yağ-kitle indeksi (75. vs 50.) | 50. persentil referans | — | +0.17 kg/m² / +0.20 kg/m² (iki zaman-noktası) | — | %95 CrI 0.05–0.30 / 0.07–0.32 | Abstract iddiası — Fig/Tab görülmedi |
| Geç-ergen adipozite | — | — | ilişkisiz iddiası | — | NS | Abstract iddiası — Fig görülmedi |
| Düşük esansiyel-metal karışımı → erken/geç-ergen DXA yağ (25. vs 50.) | 50. persentil referans | — | +0.13 / +0.08 kg/m² | — | %95 CrI 0.04–0.22 / 0.01–0.16 | Abstract iddiası — Fig görülmedi |

- **Dağılım ölçüsü:** %95 CrI (BKMR posterioru); SD/SEM ayrımı Fig olmadan doğrulanamaz
- **Baz değer (baseline) ve mutlak ölçek:** (K8) — baz BMI-z/DXA mutlakları özetten alınmadı; Tab1 görülmedi
- **Doz–yanıt (K4):** BKMR persentil-kontrastı (3 nokta); eğri şekli/monotonluk Fig olmadan değerlendirilemez
- **Zaman seyri:** orta-çocukluk + erken-ergen pozitif iddiası, geç-ergen sönme iddiası; trajectory Fig'i görülmedi
- **Etki büyüklüğü (standardize):** hesaplanmadı (ham veri yok)
- **Dropout / kayıp veri:** bakılmadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** tüm Fig'ler + Tab'lar + Supplement kapalı → TASLAK

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz) (Aday-1)
- **Ne gösteriyor (aday-seviyede):** Abstract düzeyinde prenatal PFAS+metal karışımı ile orta-çocukluk/erken-ergen adipozite arasında pozitif BKMR-kontrast iddiası; geç-ergende sönme iddiası.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Cardenas-2018 erişkin-plasebo paterninin tekrarı DEĞİL (farklı pencere/kohort/karışım/yazar-ağı); doz-yanıt eğrisi, cinsiyet-katmanı, metal-karıştırma ayrıştırması Fig olmadan iddia edilemez.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlensel prenatal kohort; maruziyet randomize değil; karışım + rezidüel karıştırma dışlanamaz; PLASEBO-TAVANI + yazar-bağımlılığı nedeniyle nedensel dile taşınamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri YOK (maternal-fetal farmakokinetik / negatif-kontrol / çapraz-gecikmeli analiz Fig+supplementte aranmadı).
- **İnsana çeviri mesafesi:** insan-içinde; ancak tek-trimester maruziyet + 10+ yıl izlem + metal-karışımı mesafesi.

## YAZAR İDDİASI (Aday-1) ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Higher prenatal PFAS and nonessential metal mixture levels were significantly associated with higher mid-childhood and early adolescent BMI z-scores and DXA total fat mass [...] underscore the importance of considering concurrent prenatal exposures."
- **Veriyle uyumlu mu:** değerlendirilemez (Fig görülmedi) → TASLAK

## ZAYIFLIKLAR VE UYARILAR (Aday-1)
- **Metodolojik sorunlar:** tek-trimester maruziyet; karışım (PFAS-etkisi metallerden ayrışmıyor — özette); Project-Viva seçim/attrisyon katsayıları görülmedi.
- **İstatistik sorunlar:** BKMR hiperparametre/duyarlılık + çoklu zaman-noktası; düzeltme durumu Method görülmeden bilinmiyor.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar değil; kendisi tekrar sayılmaz.

---

## KÜNYE (Aday-2 — elenen / bağımsız-değil + sonuç-ters)
- **Başlık:** Associations of Metal Mixtures During Early Pregnancy With Midlife Obesity and Body Composition: A Prospective Study
- **Yazarlar / yıl / dergi:** Zhang M., Aris IM., Cardenas A. ve ark. / 2025 / (dergi Tab/Fig olmadan yazılmadı)
- **DOI / PMID:** PMID 40859323 (DOI Fig olmadan yazılmadı)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**
- **Supplement okundu mu:** hayır
- **Kohort:** Project Viva, n=500, erken-gebelik eritrosit metalleri + plazma folat → ~51 yaş maternal DXA/BMI
- **PLASEBO-TAVANI kararı:** TAŞINAMAZ + KONU-DIŞI (PFAS-maruziyeti yok — metal karışımı; sonuç yönü ters: yüksek arsenik/sezyum/cıva → DAHA-DÜŞÜK yağ iddiası).
- **TEKRAR kararı:** BAĞIMSIZ-TEKRAR DEĞİL (aynı kohort ailesi + Cardenas-ortak-yazarlı).

## SINIFLANDIRMA (Aday-2)
- **D kodu:** D0 (insan prospektif)
- **E kodu:** E-kapsam dışı · **Gerekçe:** doz ___ ; aralık ___ ; oran ___ kat

## TASARIM (Aday-2)
- **Model sistemi:** insan; gebe kadınlar (erken-gebelik ort. 10.0 hf, yaş 32.9) → orta-yaş (51.2 y) maternal adipozite
- **n:** toplam 500 ; bireysel + BKMR karışım ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** ~20 yıl (gebelik → orta-yaş)
- **Maruziyet:** 6 non-esansiyel + 5 esansiyel metal (eritrosit) + plazma folat; PFAS YOK
- **Kontrol grubu:** referans-karışım / düşük-maruziyet (detay görülmedi)
- **Randomizasyon:** yok · **Körleme:** uygulanamaz
- **Birincil sonlanım:** BMI + DXA %yağ/toplam/trunkal yağ (önceden-belirlenmişlik doğrulanmadı)
- **Ölçüm yöntemi:** tartı + DXA iddiası (Fig/Method görülmedi)
- **Kayıt no ve protokol uyumu (K9):** bakılmadı → TASLAK

## VERİ (Aday-2 — özetten, Fig görülmedi)

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| DXA %yağ/toplam/trunkal (yüksek As/Cs/Hg) | referans | — | daha-düşük iddiası (yön ters) | — | ayarlı model iddiası | Abstract — Fig görülmedi |
| Folat×arsenik etkileşimi | yüksek folat | düşük folat | yön-değişimi iddiası (düşük-folatta obezite-riski-yüksek, yüksek-folatta düşük) | — | etkileşim iddiası | Abstract — Fig görülmedi |
| Esansiyel-metal karışımı → BMI/obezite | — | — | daha-düşük eğilimi iddiası | — | eğilim | Abstract — Fig görülmedi |

- **Dağılım ölçüsü:** doğrulanmadı (Fig/Tab kapalı)
- **Baz değer (K8):** baz BMI/DXA Tab1 görülmedi
- **Doz–yanıt (K4):** değerlendirilemez (Fig yok)
- **Zaman seyri:** tek-izlem (orta-yaş); trajectory yok
- **Etki büyüklüğü (standardize):** hesaplanmadı
- **Dropout / kayıp veri:** 500 analize-giren; kayıp-ele-alış doğrulanmadı
- **Yalnızca figürden okunabilenler:** tüm Fig/Tab/Supplement kapalı → TASLAK

## VERİDEN ÇIKARDIĞIMIZ (Aday-2)
- **Ne gösteriyor (aday-seviyede):** Metal-karışımı ile orta-yaş maternal adipozite arasında ters-yönlü ilişki iddiası; PFAS-sinyali YOK.
- **Ne göstermiyor:** PFAS-Cardenas tekrarı DEĞİL (maruziyet farklı, yön ters, yazar-ağı aynı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlensel; folat-etkileşimi post-hoc ayrıştırmasız nedenselleştirilemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri YOK.
- **İnsana çeviri mesafesi:** insan-içinde; ancak gebelik-metali → 20-yıl-sonra maternal yağ mesafesi + diyet/SES kalıntısı.

## YAZAR İDDİASI (Aday-2)
- **Abstract/Discussion'da ne iddia ediliyor:** "Higher pregnancy levels of arsenic, cesium, mercury, and the mixture of essential metals were associated with lower midlife adiposity."
- **Veriyle uyumlu mu:** değerlendirilemez (Fig görülmedi) → TASLAK

## ZAYIFLIKLAR VE UYARILAR (Aday-2)
- **Metodolojik sorunlar:** PFAS yok (konu-dışı-maruziyet); tek-gebelik metal ölçümü; n=500 alt-örneklem seçim kriteri görülmedi.
- **İstatistik sorunlar:** 11 metal × çoklu DXA-sonlanım + folat-etkileşimi; çoklu-karşılaştırma durumu bilinmiyor.
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar değil.

---

## DİĞER İLK-25 ELEME NOTU (Fig açılmadı — hepsi TASLAK-seviyede elendi)
- Plasental-prospektif kolu: PPR1225092 (Campbell — trimester-spesifik maternal serum → fetoplasental ünite transfer; sonlanım transfer, adipozite YOK); 42600486 (prospektif ikiz-kohort, 300-ksenobiyotik plasental-transfer → fetal-büyüme; PFAS-özgül adipozite Fig'i yok); 40989880 (Sehgal — plasental PFAS → 12/24-ay nörogelişim; sonlanım adipozite DEĞİL).
- Cardenas-soyadı gürültüsü: 42942978, 42912411, 42755054, 42931582, 42894040, 41562284, 42205787, 41330569, 41725044, 41738735, 41898832, 41345311, 42796969, 42129189 ve PPR-önbaskılar — başlık/özet düzeyinde PFAS-prospektif-adipozite üçlüsünü taşımıyor; Fig bakılmadı.
- Derleme: 42058792 (EDC-obezite derlemesi; birincil Fig üretemez — tekrar sayılmaz).
- PLASEBO-TAVANI tümüne uygulandı: hiçbir soyadı-eşleşmesi veya plasental-transfer kaydı Cardenas-plasebo-etkileşiminin nedensel taşınması olarak sayılmadı.

## PLASEBO-TAVANI UYGULAMA KAYDI
- Taranan 25/469: bağımsız-Fig-tekrara yükselen 0.
- Elenen (bağımsız sayılmayan): Cardenas-ortak-yazarlı Project-Viva kayıtları (42333904, 40859323); plasental-transfer/nörogelişim kayıtları (sonlanım-uymazlığı); soyadı-gürültüsü (maruziyet-uymazlığı); derleme/önbaskı (Fig-üretmez).
- Geçen: YOK (Fig-seviyesinde repeat-YOK).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yazılmadı (iddia-defterine dokunulmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yazılmadı
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** 42333904 tam-metin Fig (BKMR yüzeyleri) + Tab S + Supplement (metal-PFAS ayrıştırması); 40859323 tam-metin Fig + folat-etkileşim Fig'i (Fig-seviyesi doğrulama için)
- **Açtığı veri açığı:** Fig+supplement kapalı; K9 (registry/sonlanım kayması), K4 (doz-yanıt eğrisi), K8 (mutlak ölçek) doğrulanamadı
