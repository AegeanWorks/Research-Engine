# VA193-ÇÖZÜM4 — SEÇİM-TEKRAR ARAMA (tek dize)

> Görev: T385 VA-193 AJAR-resolution-4 · tam bir arama dizesi (L2)
> Kural: figürler+supplementler yalnızca · SEÇİM-TAVANI her vuruşa uygulandı · ledger/Z/sentez/iddia/INDEX'e dokunulmadı · omurga/T371/T356 yeniden okunmadı
> Durum: **TASLAK** (Europe PMC REST 503; supplement .docx/.zip satır-satır doğrulanmadı; ikinci tarayıcı yok)

## ARAMA
- **Dize:** `(migration AND TITLE_ABS:(selection) AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(migration%20AND%20TITLE_ABS:(selection)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25`
- **hitCount:** 289 (T378 aynı-dize 2026-11-05 snapshot; T385 yeniden-koşum 2026-11-05 REST 503 — `Invoke-WebRequest` + `webfetch` ikisi 503; yeni hitCount alınamadı, sayı taşınmadı-hüküm-üretmez)
- **Tarih:** 2026-11-05
- **Tarama derinliği:** REST-503 nedeniyle web-fallback taraması (strict single-string filtresi: başlık/özette `selection` + `obesity/BMI` + serbest-alan `migration` üçü birden; uymayan Jäger-2022-GSOEP, Eiholzer-2021-İsviçre, Najera-2019-Peru-iç-göç elendi — abstract-yönü hüküm üretmez)
- **Fig+Supp okunan:** 2 kayıt (PMC tam-metin Fig önizlemesi: Miwa-2026 PMC13109058 + Fu-2012 PMC3408845; Zhou-2024 PMC12234219 T378-Fig-önizlemesi bağlam-çıpa, yeniden-hüküm-yok)

## SEÇİM-TAVANI (her vuruşa uygulandı, T356 §0/T371 §8)
- Sağlıklı-göçmen-seçilimi kuşak-gradyanı-nedeni DEĞİL; seçim-duyarlılık-analizli-gradyan tavan-aşımı değil tavan-belirtimidir.
- Seçim-kanıtı maruziyet-kanıtı sayılmaz; maruziyet-kanıtı seçim-kontrolsüz okunmaz.
- Genetik-seçim iddiası tavanı: tek-lokus iHS/EHH tek başına iddia üretmez; CLUES/PS/tiHS üçgenlemesi + bağımsız GWAS taşınabilirliği + n-güç gerekir.
- Doğal-deney seçim-yanlılığı tavanı: rGE (PGI farkı) + PGI-kovaryatlı-etki + GxE birlikte Fig'de görülmeden seçim-dirençli tekrar sayılmaz.
- Başlıkta `selection` geçen klinik/derleme kayıtları (kateter/hücre/implant-migrasyon, zebrafish-model-seçimi, IBD-endoskopik-seçim) Fig-sinyalsiz elendi.

---

# ÇALIŞMA KAYDI ŞABLONU (av kaydı — T385 L2)

## KÜNYE (Aday A — Fig-düzeyinde tavana takılan, göç-dışı genetik-seçim)
- **Başlık:** Polygenic and single-locus selection on BMI during Polynesian expansion
- **Yazarlar / yıl / dergi:** Miwa H ve ark. / 2026 (online 2025-12-15) / J Hum Genet 71(5):293–300
- **DOI / PMID:** 10.1038/s10038-025-01441-y / 41398039 · PMCID: PMC13109058
- **Tam metne erişildi mi:** evet (PMC önizleme 2026-11-05) / supplement .docx satır-satır doğrulanmadı → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (yalnızca Fig 1–3 + Tablo 1 önizlemesi)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / VA193-cozum4-secim-tekrar (literatür işçisi)

## SINIFLANDIRMA (Aday A)
- **D kodu:** D0 (popülasyon-genetiği; obezite mekanizması değil)
- **E kodu:** E-kapsam dışı · **Gerekçe:** n=22 Tonga erkeği; GWAS East-Asian taşınabilirliği
- **İlgili katman(lar):** kapsam-dışı (VA-193 göç-seçim bağlamı için aday)
- **Rakip model bağlantısı:** yok

## TASARIM (Aday A)
- **Model sistemi:** 22 Tonga erkeği, WGS; 1000G ile PCA/ADMIXTURE (K=3)
- **n:** toplam 22 ; biyolojik replikat 22
- **Süre:** ~1000 jenerasyon geriye Relate/CLUES (jenerasyon=28 y)
- **Maruziyet / müdahale:** yok (gözlemsel popülasyon genetiği)
- **Kontrol grubu:** genomik arka-plan (kromozom-içi iHS dağılımı; 10M replikat tiHS)
- **Randomizasyon:** yok · **Körleme:** uygulanamaz
- **Ölçüm yöntemi:** WGS + selscan iHS/EHH + Relate/CLUES + PS (GIANT-East-Asian) + tiHS

## VERİ (Aday A — Fig/Tablo düzeyinden, T378-önizleme aynen)
| Sonlanım | Kontrol | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| CREBRF rs373863828-A EHH/iHS | ancestral G | derived A | iHS=4.40 | — | P=1.1×10⁻⁵ | Fig 2a/2b |
| Alel-frekans yörüngesi (CLUES) | eski frekans | ~100 jenerasyonda dik artış, s=0.013 | — | — | — | Fig 2c |
| PS (BMI) yörüngesi | — | 100→50 jenerasyonda artış, ~50 jenerasyondan bugüne düşüş | — | — | — | Fig 3 |
| tiHS BMI (GIANT) azalan yön | null (10M replikat) | gözlenen ort. tiHS düşük | — | — | P=2.0×10⁻⁷ (adj 2.4×10⁻⁶) | Tablo 1 |
| tiHS BMI (BBJ) azalan yön | null | gözlenen ort. tiHS düşük | — | — | P=1.4×10⁻³ (adj 4.0×10⁻³) | Tablo 1 |

- **Dağılım ölçüsü:** belirtilmemiş (iHS standardize; PS bantları sayısallaştırılmadı)
- **Baz değer (K8):** Tonga BMI baz ortalaması Fig'den alınmadı — eksik
- **Dropout / kayıp veri:** uygulanamaz (akrabalık filtresi uygulandı)

## VERİDEN ÇIKARDIĞIMIZ (Aday A)
- **Ne gösteriyor:** Fig 2 tek-lokus haplotip uzaması + Fig 2c/Fig 3 zaman uyumu + Tablo 1 poligenik azalan-yön sinyali bir arada duruyor.
- **Ne göstermiyor:** Göç-seçim nedenselliği göstermiyor; n=22, GWAS taşınabilirliği doğrulanmamış (PS yalnızca <45y alt-grupta yaş-modelini geçti, Suppl Tablo S2).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** SEÇİM-TAVANI — tek örneklem + taşınabilirlik şerhi varken seçim iddiası tavana takılır.
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** VA-193 göç-yakınsaması için doğrudan çevrilemez (Polinezya kurucu-etki + eski varyant erozyonu).

## YAZAR İDDİASI (Aday A)
- **Abstract/Discussion'da ne iddia ediliyor:** CREBRF thrifty-varyantı deniz-aşırı dispersal sırasında pozitif seçilim gördü; son ~50 jenerasyonda poligenik negatif seçilim BMI'ı düşürür yöne döndü.
- **Veriyle uyumlu mu:** kısmen · **Fark:** zamanlama Fig'lerle uyumlu görünüyor ancak n/GWAS-kaynağı kısıtları yazarlarca da kabul ediliyor; SEÇİM-TAVANI altında tekrar-kanıtı sayılmaz.

## ZAYIFLIKLAR VE UYARILAR (Aday A)
- **Metodolojik:** n=22; yalnızca erkek; Polinezya GWAS yok (1000 SNP GIANT-East-Asian vs 400 BBJ).
- **İstatistik:** çoklu tarama (12 özellik, BH-düzeltmeli); PS validasyonu yaş-alt-grubuna bağımlı.
- **Tekrarlanabilirlik (K10):** Samoan replikasyonu atıf düzeyinde (Minster 2016); Tonga-içi bağımsız tekrar yok.

---

## KÜNYE (Aday B — önceki tur repeat-FOUND, bu pencerede YENİDEN-SAYILMAZ)
- **Başlık:** Disentangling the Effects of Migration, Selection and Acculturation on Weight and Body Fat Distribution: Results from a Natural Experiment involving Vietnamese Americans, Returnees, and Never-leavers
- **Yazarlar / yıl / dergi:** Fu H, VanLandingham MJ / 2012 / J Immigr Minor Health 14(5):786–796
- **DOI / PMID:** 10.1007/s10903-012-9595-5 / 22427069 · PMCID: PMC3408845
- **Tam metne erişildi mi:** evet (PMC açık-erişim, Tablo 1–3 bu turda yeniden-açıldı; Fig-grafik yok, Tablo=Fig-düzeyi)
- **Supplement okundu mu:** yok (makalede ek-supplement yayımlanmamış)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / VA193-cozum4-secim-tekrar (bağlam-çıpa; yeni sayı YOK)

## VERİ (Aday B — Tablo-hücresi özeti, hüküm-üretmez)
| Sonlanım | Kontrol | Müdahale | Mutlak fark | CI / p | Kaynak |
|---|---|---|---|---|---|
| BMI sürekli ayarlı immigrant vs never | ref 0 | β +1.40 (SE 0.35) | +1.40 kg/m² | p<0.001 | Tablo 2 Model 1 |
| BMI sürekli ayarlı immigrant vs returnee | ref 0 | β +1.65 (SE 0.41) | +1.65 kg/m² | p<0.001 | Tablo 2 Model 2 |
| BMI returnee vs never (SEÇİM-ayağı) | ref 0 | β −0.25 (SE 0.32) | −0.25 | ns | Tablo 2 Model 1 |
| Fazla-kilo/obez OR immigrant vs never | ref 1.0 | OR 2.16 | — | %95 CI 1.34–3.47, p<0.001 | Tablo 2 |
| Fazla-kilo/obez OR immigrant vs returnee | ref 1.0 | OR 2.50 | — | %95 CI 1.38–4.54, p<0.001 | Tablo 2 |
| Yüksek-WHR OR immigrant vs never | ref 1.0 | OR 5.09 | — | %95 CI 3.09–8.40, p<0.001 | Tablo 2 |
| Yüksek-WHR OR immigrant vs returnee | ref 1.0 | OR 5.96 | — | %95 CI 3.35–10.59, p<0.001 | Tablo 2 |
| Returnee vs never yüksek-WHR OR (SEÇİM-ayağı) | ref 1.0 | OR 0.86 | — | %95 CI 0.56–1.31, ns | Tablo 2 |

- **Not:** Bu patern T371-cozum2 repeat-FOUND kaydıdır (`va193-cozum2-secim-tekrar.md`); T385 kuralı `aynı Fig'e ikinci sayı yok` + `omurga/T371 yeniden okunmaz` gereği burada YENİ-tekrar sayılmaz, yalnızca tavan-bağlamı olarak anılır. Bu turda Fig-grafiği açılmadı; abstract-yönü hüküm üretmez.

## VERİDEN ÇIKARDIĞIMIZ (Aday B — bağlam)
- **Ne gösteriyor (önceki tur):** returnee≈never-leaver (4/4 null) + immigrant>>her-ikisi paterni seçim-dirençli sinyal olarak kayda geçmişti.
- **Bu turda ne göstermiyor:** T385-L2 penceresinde YENİ joint göç+seçim+obezite Fig-sinyali göstermiyor (REST-503 + web-fallback'ta yeni Fig-yok).
- **Nedensellik etiketi (K6):** KORELE (seçim-dirençli, tavanlı — önceki tur hükmü; bu turda yeniden-işlenmedi).
- **Ters nedensellik kontrolü (K7):** kısmen (önceki tur); bu turda yeniden-değerlendirilmedi.

---

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (kayıt TASLAK; iddia üretmez; atama-yasağı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (tek-dize görevi; yeni tarama açılmadı)
- **Açtığı veri açığı:** göç-bağlamlı seçim-tavanını geçen YENİ Fig-sinyali için veri açığı sürüyor

## HÜKÜM (tek-dize cevabı)
- **repeat-YOK (YENİ):** `(migration AND selection AND obesity/BMI)` dizesinde T385 penceresinde göç-bağlamlı Fig-düzeyinde YENİ seçim-dirençli tekrar sinyali bulunamadı.
- Aday A (Miwa 2026) göç-seçim zamanlaması taşıyor ancak SEÇİM-TAVANI'na takılır (n=22 + GWAS taşınabilirlik şerhi) → tekrar sayılmaz, TASLAK.
- Aday B (Fu 2012) önceki-tur repeat-FOUND'dur; bu turda yeniden sayılmaz (aynı-Fig-ikinci-sayı-yasağı).
- Aday Zhou-2024-DHWFS (T378) göç-bağlamı yok → VA-193 göç-tekrarı sayılmaz (bağlam-çıpa).
- Ortak (joint) göç+seçim+obezite YENİ Fig-sinyali yok.
- **K6:** KORELE (A için; B önceki-tur) · **K7:** A-uygulanamaz/ayrıştırıcı-yok; B-önceki-tur-kısmen (bu turda yeniden-değerlendirilmedi).
