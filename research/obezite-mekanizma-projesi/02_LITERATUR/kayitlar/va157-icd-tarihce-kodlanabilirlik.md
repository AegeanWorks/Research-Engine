# ÇALIŞMA KAYDI — va157-icd-tarihce-kodlanabilirlik (TEK ARAŞTIRMA-DİZESİ GÖREVİ)

> Kapsam: Yalnızca MCAS'ın kodlanabilirlik ve tanı-standartı tarihçesi (VA-157 altotur). Defter/ledger/Z-skor/senteze dokunulmamıştır.
> T241 omurgası yeniden okundu: `01_SORULAR/tur-241-mcas-mast-hucre-histamin-histidin-hipotalamus-obezite.md` §2.1–§2.2 + Z-tablosu.

## KÜNYE
- **Başlık:** MCAS kodlanabilirlik ve tanı-standartı tarihçesi: ICD-10-CM D89.40–49 yürürlük tarihleri, D47.02 ayrımı, ICD-11 durumu, Valent-kriterleri çizelgesi, claims-veritabanı çalışmaları
- **Yazarlar / yıl / dergi:** — (tarihçe-taraması kaydı; birincil iddia kaynağı yok, kod/kılavuz belgeleri VERİ tablosunda)
- **DOI / PMID:** — (atıflanan konsensus/çalışma PMID'leri VERİDEN ÇIKARDIĞIMIZ ve BAĞLANTILAR'da)
- **Tam metne erişildi mi:** kısmen (açık-erişim özetler + kod-kılavuzu sayfaları; consensus-2 tam metni açık PDF özeti üzerinden)
- **Supplement okundu mu:** uygulanmaz
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-157 altotur

## SINIFLANDIRMA
- **D kodu:** yok (yöntem/tarihçe kaydı; ölçülü insan verisi içermez) · **E kodu:** yok
- **İlgili katman(lar):** L9 (sınıflandırma/kodlama altyapısı)
- **İlgili hipotez kartı/kartları:** H37 (histaminerjik modül; MCAS kolu — içerik bu turda yeniden okunmadı, ana oturum eşleştirir)
- **Rakip model bağlantısı:** yok (eleme kaydı)

## TASARIM (tarihçe-tarama protokolü)
- **Model sistemi:** Web (kod-kılavuzu birincil kaynakları: icd10data.com kod-tarihçesi, AAPC Codify tabular notları, SEER hematopoietik veri tabanı, AHA Coding Clinic 2021-Q4, ICD-11 MMS v2026-01 blok listesi) + Europe PMC dolgusu T241 omurgasından devralındı (2026-10-30 sorguları A1/A2); bu turda yeni Europe PMC REST sorgusu çalıştırılmadı
- **n:** 6 kod (D89.40–44, D89.49) + 1 ayrım kodu (D47.02) + ICD-11 2A21 bloğu + 9 konsensus/kılavuz belgesi + 1 claims-çalışması (MarketScan) + 2 prospektif doğrulama çalışması
- **Süre:** tek-günlük kesit (2026-11-04)
- **Maruziyet / müdahale:** sorgu dizeleri (aynen): `ICD-10-CM D89.40 mast cell activation unspecified effective date`; `Valent mast cell activation syndrome criteria 2012 consensus-2 2020 JACI`; `ICD-11 mast cell activation syndrome code EB40 systemic mastocytosis`; `"mast cell activation syndrome" TriNetX OR MarketScan OR Optum claims prevalence cohort D89.4`; `ICD-10-CM D47.02 systemic mastocytosis indolent versus D89.4 MCAS excludes1`; `D89.44 hereditary alpha tryptasemia ICD-10-CM new code effective date FY2023`
- **Kontrol grubu:** T241 §2.1 Europe PMC sorguları (A1: 10 sonuç, A2: 182 sonuç — doğrudan MCAS-obezite kohortu yok, popülasyon serisi yok)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** Z1-kapısı sorusuna evet/hayır: kırılma-öncesi (pre-1980) standart MCAS serisi kurulabilir mi?
- **Ölçüm yöntemi:** kod-numarası + yürürlük-tarihi sayı olarak kaydedildi (belge-cümlesi veri sayılmadı); erişilemeyen belge TASLAK işaretlendi
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### Kod-tablo (kod | kapsam | yürürlük | kaynak)

| Kod | Kapsam | Yürürlük | Kaynak |
|---|---|---|---|
| D89.40 | Mast cell activation, unspecified (MCAS NOS; mast cell activation disorder, unspecified) — faturalandırılabilir | 2016-10-01 (FY2017 yeni kod) | icd10data.com kod-tarihçesi ("2017 - New Code", eff. 10/1/2016); Bedrock Billing "Effective From: 10/01/2016"; AAAAI ICD-10 listesi 03/2017 (279.8 crosswalk) |
| D89.41 | Monoclonal MCAS | 2016-10-01 (FY2017 yeni kod) | AAAAI ICD-10 listesi 03/2017; icd10data.com hiyerarşisi (D89.4 altı) |
| D89.42 | Idiopathic MCAS | 2016-10-01 (FY2017 yeni kod) | AAAAI ICD-10 listesi 03/2017; icd10data.com hiyerarşisi |
| D89.43 | Secondary MCAS (+ code also: altta yatan etiyoloji) | 2016-10-01 (FY2017 yeni kod) | AAAAI ICD-10 listesi 03/2017; icd10data.com hiyerarşisi |
| D89.49 | Other mast cell activation disorder | 2016-10-01 (FY2017 yeni kod) | AAAAI ICD-10 listesi 03/2017; icd10data.com hiyerarşisi |
| D89.44 | Hereditary alpha tryptasemia (HαT; genetik özellik, mast-hücre bozukluğu değil) | 2021-10-01 (FY2022 yeni kod) | icd10data.com kod-tarihçesi ("2022 - New Code", eff. 10/1/2021); AHA Coding Clinic 2021-Q4 |
| D89.4 (üst başlık) | Mast cell activation syndrome and related disorders — faturalandırılamaz, alt kod gerekir | — | AAPC Codify tabular; Codigo hiyerarşisi |
| D89.4 Excludes1 | C96.21 (agresif sistemik mastositoz), D47.01 (kutanöz mastositoz), D47.02 (indolent sistemik mastositoz + SM-AHNMD), C96.2- (malign), C94.3- (mast-hücre lösemisi), C96.22 (sarkom), D47.09 — D89.4x ile AYNI anda kodlanamaz | yürürlükteki tabular not (FY2026–2027) | AAPC Codify D89.40/D89.44; Codigo D89.4; icd10data.com D47.02 geri-referansları |
| D47.02 | Systemic mastocytosis (indolent + smoldering + izole kemik-iliği + SM-AHNMD) — Bölüm 2 neoplazm, belirsiz-davranışlı | 2017-10-01 (FY2018 yeni kod; icd10data "2018 - New Code") | icd10data.com D47.02 ("2018 - New Code"); AAPC Codify D47.02; BioPortal ICD10CM D47.02 |
| ICD-9 dönemi | MCAS için ayrı kod YOK — 279.8'e crosswalk (AAAI 03/2017 listesi) | 2015-10-01 öncesi dönem | AAAAI ICD-10/ICD-9 listesi 03/2017 (D89.40–43 → 279.8) |
| ICD-11 MMS | 2A21 Mastocytosis bloğu SADECE neoplastik formları içerir (2A21.0 sistemik, 2A21.1 kutanöz, 2A21.2 sarkom, 2A21.3 ekstrakutanöz); blok tanımı: "mastositoz, morfolojik/moleküler anomalisi olmayan mast-hücre hiperplazisi veya aktivasyon durumlarından kesinlikle ayrılmalıdır" — MCAS için ayrı kök kod YOK (2A21 blok listesi okundu) | MMS v2026-01 | findacode ICD-11 MMS aynası (blok + kod listesi); resmi WHO tarayıcısında tam-foundation araması yapılmadı (bkz. ZAYIFLIKLAR) |

### Valent-kriterleri çizelgesi (yıl | belge | kaynak)

| Yıl | Belge | Kaynak |
|---|---|---|
| 1988 | Roberts ve ark. — sistemik mast-hücre aktivasyonu kavram kökü | consensus-2 özeti (Afrin 2020) §1 |
| 2007 | Akin ve ark. Blood 110:2331-3 — "idiyopatik" anafilakside klonal mast-hücre alt-popülasyonu | Valent 2012 ref; JACI In Practice 2020 ref |
| 2010 | Akin/Valent/Metcalfe JACI 126:1099-1104 — ilk MCAS tanı-kriteri önerisi | JACI In Practice 2020 ref; JACI 2024 derleme Tablo I |
| 2011 | Molderings ve ark. J Hematol Oncol 4:10 + Afrin klinik serileri — alternatif öneri (consensus-2 soyu) | consensus-2 tam-metin özeti (Molderings 2011 atfı) |
| 2012 | Valent ve ark. Int Arch Allergy Immunol 157:215-225 — consensus-1 (3 kriter) | birincil atıf; Weiler 2019 ref-1 |
| 2019 (ilkbahar-güz) | Valent ve ark. JAIP 7:1125 — tanı algoritması + 20%+2 triptaz formülü (Int Arch 180:44-51); Weiler ve ark. AAAAI Work Group Report JACI 144:883-896 (kılavuz benimsemesi) | JAIP 2020 derleme ref; Merck Manual ref-1/3 |
| 2020 | Afrin ve ark. Diagnosis (Berl) 8(2):137-152, PMID 32324159 — "global consensus-2" | PubMed 32324159 (bu turda doğrulandı) |
| 2021 | Valent ve ark. Hemasphere 5(11):e646 — güncellenmiş tanı/sınıflama; Gülen ve ark. JAIP 9:3918-28 — kritik derleme | Aleman 2025 ref-1/2; Merck Manual ref-1 |
| 2022 | ECNM-AIM ICD-10-CM-uyarlı global sınıflama JAIP 10:1941-50, PMID 35623575 (D89.40-49 eşlemesi; D89.40 = tanı-kriteri OLMAYAN "unspecified/MCAD-NOS"); Collegium Internationale Allergologicum güncellemesi Int Arch 183:693-705 | Aleman 2025 ref-1 (PMID 35623575); ASCIA 2025 pozisyon belgesi |
| 2022–2024 (doğrulama) | Buttgereit ve ark. Allergy 2022;77:2794-802, PMID 35364617: şüpheli 100 hastada %2 doğrulama; Zaghmout/Gülen JAIP 2024;12:753-61, PMID 38056692: 703 şüphelide %4,4 idiyopatik MCAS | PubMed 35364617 + 38056692 (bu turda doğrulandı) |

### Claims-veritabanı çalışmaları (çalışma | veri | bulgu-sayısı | kaynak)

| Çalışma | Veri | Bulgu-sayısı | Kaynak |
|---|---|---|---|
| Aleman ve ark. JAIP 2025;13(10):2855-2857, PMID 40532872, PMC12439097 — İLK büyük idari-claims MCAS prevalans çalışması; IBM MarketScan Commercial Claims 2017–2022, >260M yararlanıcı | mast-hücre-bozukluğu kod prevalansı 10,5 → 36,9/100.000 (HAT hariç 35,4); D89.40 2,47 → 18,77/100.000 (8 kat); SM 0,81 → 4,37; CM 0,7 → 5,9 | 2022 standardize D89.40 prevalansı 18,1/100.000 (~49.868 hasta <65 yaş) | PMC12439097 tam metin (bu turda okundu) |
| 2018 yayımlanmamış sigorta analizi, 30M hasta — MCAS 6,2/100.000 | tek-sayı tahmini | 6,2/100.000 | Aleman 2025 içinden (Akin 2024 editoryali üzerinden; birincil belgeye erişilmedi → TASLAK) |
| MCAS-tanımlı popülasyon OBESİTE çalışması (TriNetX/MarketScan/Optum-tipi, MCAS-kodlu kohort + BMI/DXA sonlanımlı) | YOK — T241 A1 sorgusu 10 sonuçta doğrudan kohort yok; Aleman 2025 prevalans çalışmasıdır, obezite sonlanımı yok | 0 | T241 §2.1 A1 (devralındı) + bu tur web araması (negatif sonuç; arama-kapsamlı) |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **ICD-10-CM'de MCAS kodu VAR:** D89.40 (unspecified/NOS) 2016-10-01'den beri faturalandırılabilir; D89.41–43/49 aynı tarihte, D89.44 (HαT) 2021-10-01'de eklendi. Ancak 2022 ECNM-AIM sınıflamasına göre D89.40'ın **özgül, doğrulanmış tanı-kriteri yoktur** (MCAD-NOS / "şüphe" kodu); Aleman 2025 yazarları da D89.40 artışının "uzman-konsensusu dışı kriterlerle uygunsuz kod kullanımı" olabileceğini ve ICD revizyonunda "Concern for mast cell activation" olarak yeniden-sınıflanmasını öneriyor.
- **D47.02 ayrımı kesindir:** D47.02 klonal-neoplastik sistemik mastositozdur (KIT D816V, agregatlar); D89.4 Excludes1 notu iki kodun aynı anda kullanılmasını yasaklar. MCAS ≠ mastositoz; kod-düzeyinde ayrı dünyalar.
- **ICD-11'de MCAS kök kodu YOK:** MMS v2026-01 2A21 bloğu yalnızca neoplastik mastositozu kapsar ve aktivasyon durumlarını açıkça dışlar. (Resmi WHO tarayıcısında foundation-arama yapılmadı; blok-listesi aynadan okundu.)
- **2020-öncesi standart tanı VARDI ama dardı:** 2010 öneri → 2012 consensus-1 → 2019 algoritma/triptaz-formülü → 2020 consensus-2. Yani "2020 öncesi standart yoktu" YANLIŞ; doğrusu: standart vardı ama (a) 2019–2022'de eşik/sınıflama değişti, (b) prospektif doğrulama oranları çok düşük (%2 Buttgereit 2022; %4,4 Zaghmout 2024), (c) tanı akut-event triptaz artışı + bazal ölçüm gerektirir — eski kayıtlarda bu ölçümler yok, retrospektif yeniden-sınıflandırma yapılamaz.
- **MCAS-kodlu popülasyon obezite çalışması YOK:** İlk ve tek büyük claims-çalışması (Aleman 2025, MarketScan) saf prevalans çalışmasıdır; BMI/adipozite sonlanımı içermez. TriNetX/Optum-tipi MCAS-kodlu obezite kohortu bu taramada bulunamadı.
- **Z1-HÜKMÜ: HAYIR — kırılma-öncesi (pre-1980) standart MCAS serisi mümkün DEĞİL.** Gerekçe (3 bağımsız kilit): (1) Kod 2016-10-01'den önce yok (ICD-9'da 279.8'e gömülü); (2) ilk tanı-önerisi 2010, ilk konsensus 2012 — 1980 öncesi standart tanı yok; (3) tanı akut-event triptazı gerektirir, arşiv kayıtlarında bu ölçüm yok; ICD-11'de bile ayrı kod yok. Bu, T241 §2.2'deki "Z1 veri yok" hükmünü kod-tarihçesiyle mühürler: kapı veri-yokluğundan değil, **yapısal imkânsızlıktan** kapalı.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Aleman ve ark. 2025'in iddiası:** Mast-hücre-bozukluğu kodları 2017–2022'de 3 kat arttı; artış D89.40 ("unspecified") kaynaklı ve kadın-ağırlıklı; bu, konsensus-dışı kriterlerle uygunsuz kod kullanımını yansıtıyor olabilir; klinisyenler kodları kesin tanıya saklamalı.
- **Veriyle uyumu:** Uyumlu — D89.40 artışı (2,47 → 18,77/100.000) ve doğrulanmış-iMCAS oranlarının düşüklüğü (%2–%4,4) iddiayı destekler. **Fark:** Yazarlar "kod artışı ≠ hastalık artışı" der; bu kayıt ek olarak "kod 2016'dan eski değil, o yüzden geriye-dönük seri kurulamaz" der (yazarların söylemediği, kod-tarihçesinden çıkan sonuç).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Bu turda yeni Europe PMC REST sorgusu çalıştırılmadı; negatif claims-sonucu T241 A1/A2 (2026-10-30) + bu tur web aramasına dayanır. (2) ICD-11 durumu resmi WHO Tarayıcısı'nda değil, findacode MMS aynasında doğrulandı — foundation/postkoordinasyon araması eksik. (3) D47.02 yürürlük tarihi (2017-10-01) tek-kaynaklı (icd10data "2018 - New Code"); CMS tabular birincil PDF'i açılmadı. (4) 2018 30M-hasta 6,2/100.000 tahmini ikincil-aktarım (TASLAK). (5) consensus-2 (Afrin 2020) tam-metni değil, açık PDF özeti + PubMed kaydı okundu.
- **İstatistik sorunlar:** uygulanmaz (tarihçe kaydı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Aleman 2025: Iweala (Allakos/Blueprint/Novartis danışmanı, Genentech yayını ortak-yazarı) — prevalans sayımlarını geçersiz kılmaz.
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tarih (2026-11-04) + kod-tablo kaynak URL'leri bu kayıtta; tekrarlanabilir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur; öneri: 943'ün "mast-hücresi zorunluluğu çürütüldü" çerçevesi + T241 Z-tablosu Z1 hücresi)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur; NOT: "MCAS 1980 kırılmasıyla tarihlenebilir" tipindeki her iddia bu kayıtla elenir — kod 2016, kriter 2012)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Valent 2022 JAIP (PMID 35623575, D89.40-49 eşleme tablosu); Valent 2021 Hemasphere e646 (güncel sınıflama); Gülen 2021 JAIP (kritik derleme, PMID 34166845); Solomon/Khatri 2024 JACI (LLM-kümeleme: konsensus-dışı kriterlerin düşük özgüllüğü, PMID 39278360)
- **Açtığı veri açığı:** VA-157 açık kalır — MCAS için popülasyon zaman-serisi + DXA/BMI kohortu yok; üstelik D89.40 kodunun validasyonsuz şişmesi, ileride kurulacak her retrospektif serinin ölçüm-geçerliğini baştan sakatlar. Prospektif consensus-2 kayıt-kohortu (HαT D89.44 ayrımıyla) tek çıkış yolu.
