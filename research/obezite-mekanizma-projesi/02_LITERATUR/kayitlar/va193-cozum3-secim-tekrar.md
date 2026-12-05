# VA193-ÇÖZÜM3 — SEÇİM-TEKRAR ARAMA (tek dize)

> Görev: T378 VA-193 AJAR-resolution-3 · tam bir arama dizesi
> Kural: figürler+supplementler yalnızca · SEÇİM-TAVANI her vuruşa uygulandı · ledger/Z/sentez/iddia/INDEX'e dokunulmadı · omurga/T371/T356 yeniden okunmadı
> Durum: **TASLAK** (Fig taraması web-önizleme ile yapıldı; supplement .docx/.zip satır-satır doğrulanmadı; ikinci tarayıcı yok)

## ARAMA
- **Dize:** `(migration AND TITLE_ABS:(selection) AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(migration%20AND%20TITLE_ABS:(selection)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25`
- **hitCount:** 289
- **Tarih:** 2026-11-05
- **Tarama derinliği:** ilk 25 kayıt (pageSize=25); Title_abs dışı gürültü elendi (kateter-migrasyonu, hücre-migrasyonu, implant-migrasyon, derleme-seçim çerçeveleri)
- **Fig+Supp okunan:** 2 kayıt (PMC tam metin Fig önizlemesi)

## SEÇİM-TAVANI (her vuruşa uygulandı)
- Genetik-seçim iddiası tavanı: tek-lokus iHS/EHH tek başına iddia üretmez; CLUES/PS/tiHS üçgenlemesi + bağımsız GWAS taşınabilirliği + n≥anlamlı güç gerekir.
- Doğal-deney seçim-yanlılığı iddiası tavanı: rGE (PGI farkı) + PGI-kovaryatlı famine-etkisi + GxE birlikte Fig'de görülmeden seçim-dirençli tekrar sayılmaz.
- Bu tavan altında başlıkta `selection` geçen klinik/derleme kayıtları (zebrafish-model seçimi, IBD-endoskopik seçim, JCM-füzyon vb.) Fig-sinyalsiz elendi.

---

# ÇALIŞMA KAYDI ŞABLONU (av kaydı — 2 Fig-taranmış aday)

## KÜNYE (Aday A — Fig-düzeyinde seçim-tavanına takılan)
- **Başlık:** Polygenic and single-locus selection on BMI during Polynesian expansion
- **Yazarlar / yıl / dergi:** Miwa H ve ark. / 2026 (online 2025-12-15) / J Hum Genet 71(5):293–300
- **DOI / PMID:** 10.1038/s10038-025-01441-y / 41398039 · PMCID: PMC13109058
- **Tam metne erişildi mi:** evet (PMC önizleme) / supplement .docx indirildi sayılmadı → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (yalnızca Fig 1–3 + Tablo 1 önizlemesi; MOESM1 satır-satır doğrulanmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / VA193-cozum3-secim-tekrar (literatür işçisi)

## SINIFLANDIRMA (Aday A)
- **D kodu:** D0 (genetik-seçim; obezite mekanizması değil, popülasyon tarihi)
- **E kodu:** E-kapsam dışı (doz-yanıt yok) · **Gerekçe:** n=22 Tonga erkeği; GWAS East-Asian portabilitesi
- **İlgili katman(lar):** L-kapsam dışı (VA-193 göç-seçim bağlamı için aday)
- **İlgili hipotez kartı/kartları:** yok
- **Rakip model bağlantısı:** yok

## TASARIM (Aday A)
- **Model sistemi:** 22 Tonga erkeği, WGS; 1000G ile PCA/ADMIXTURE (K=3)
- **n:** toplam 22 ; biyolojik replikat 22 / teknik yok
- **Süre:** ~1000 jenerasyon geriye CLUES/Relate çıkarımı (jenerasyon=28 y)
- **Maruziyet / müdahale:** yok (gözlemsel popülasyon genetiği; Polynesian deniz açılımı ~100–50 jenerasyon önce)
- **Kontrol grubu:** genomik arka-plan (kromozom-içi iHS dağılımı; 10M rastgele tiHS replikatı)
- **Randomizasyon:** yok · **Körleme:** uygulanamaz
- **Birincil sonlanım:** önceden belirlenmiş sayılmaz (iHS/PS/tiHS çoklu tarama)
- **Ölçüm yöntemi:** WGS + selscan iHS/EHH + Relate/CLUES + PS (GIANT-East-Asian) + tiHS
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 uygulanamaz)

### Tasarım kontrol listesi
- Hayvan/hücre değil — uygulanamaz.

## VERİ (Aday A — Fig/Tablo düzeyinden)

| Sonlanım | Kontrol | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| CREBRF rs373863828-A EHH/iHS | ancestral G haplotipi | derived A haplotipi | iHS=4.40 | — | P=1.1×10⁻⁵ | Fig 2a/2b |
| Alel-frekans yörüngesi (CLUES) | eski frekans | ~100 jenerasyonda dik artış, s=0.013 | — | — | — | Fig 2c |
| PS (BMI) yörüngesi | — | 100→50 jenerasyonda artış, ~50 jenerasyondan bugüne düşüş | — | — | — | Fig 3 |
| tiHS BMI (GIANT) azalan yön | null (10M replikat) | gözlenen ort. tiHS düşük | — | — | P=2.0×10⁻⁷ (adj 2.4×10⁻⁶) | Tablo 1 |
| tiHS BMI (BBJ) azalan yön | null | gözlenen ort. tiHS düşük | — | — | P=1.4×10⁻³ (adj 4.0×10⁻³) | Tablo 1 |
| ADRB2/LEPR seçim sinyali | — | yok | — | — | ns | Fig S1/S2 (önizleme) |

- **Dağılım ölçüsü:** belirtilmemiş (iHS standardize; PS bantları Fig'den sayısallaştırılmadı)
- **Baz değer (K8):** Tonga BMI baz ortalaması Fig'den alınmadı — eksik
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** artış ~100 jenerasyon önce; PS zirvesi ~50 jenerasyon önce
- **Etki büyüklüğü (standardize):** s=0.013 (CLUES); tiHS P dışında standardize etki yok
- **Dropout / kayıp veri:** uygulanamaz (n=22; akrabalık filtresi uygulandı)
- **Raporlanan ama tabloda olmayan:** PPARGC1A rs8192678-A örnekte gözlenmedi (analiz dışı)

## VERİDEN ÇIKARDIĞIMIZ (Aday A)
- **Ne gösteriyor:** Fig 2 tek-lokus güçlü haplotip uzaması + Fig 2c/Fig 3 zaman uyumu (deniz açılımı) + Tablo 1 poligenik azalan-yön sinyali bir arada duruyor.
- **Ne göstermiyor:** Göç-seçim nedenselliği göstermiyor; n=22, GWAS taşınabilirliği doğrulanmamış (PS yalnızca <45y alt grupta yaş-modelini geçti, Suppl Tablo S2), modern-çevre uyumsuzluğu yorumu Fig'den taşmaz.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** SEÇİM-TAVANI: tek örneklem + taşınabilirlik şerhi varken seçim iddiası tavana takılır; iddia üretilmedi.
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok (demografi vs. seçim ayrıştırması Fig'de yok).
- **İnsana çeviri mesafesi:** VA-193 göç-yakınsaması için doğrudan çevrilemez (Polinezya kurucu-etki + eski varyant erozyonu yazarlarca not edilmiş).

## YAZAR İDDİASI (Aday A)
- **Abstract/Discussion'da ne iddia ediliyor:** CREBRF thrifty-varyantı deniz-aşırı dispersal sırasında pozitif seçilim gördü; son ~50 jenerasyonda poligenik negatif seçilim BMI'ı düşürür yöne döndü.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** zamanlama Fig'lerle uyumlu görünüyor ancak n/GWAS-kaynağı kısıtları yazarlarca da kabul ediliyor; SEÇİM-TAVANI altında tekrar-kanıtı sayılmaz.

## ZAYIFLIKLAR VE UYARILAR (Aday A)
- **Metodolojik sorunlar:** n=22; yalnızca erkek; PS için Polinezya GWAS yok (1000 SNP GIANT-East-Asian vs 400 BBJ).
- **İstatistik sorunları:** çoklu tarama (12 özellik, BH-düzeltmeli); PS validasyonu yaş-alt-grubuna bağımlı.
- **Finansman / çıkar çatışması (K11):** bildirilmedi (KAKENHI 22H04445).
- **Tekrarlanabilirlik (K10):** Samoan replikasyonu atıf düzeyinde (Minster 2016); Tonga-içi bağımsız tekrar yok.

---

## KÜNYE (Aday B — seçim-dirençli NULL, göç-dışı)
- **Başlık:** Genetic analysis of selection bias in a natural experiment: Investigating in utero famine effects on elevated body mass index in the Dutch Hunger Winter Families Study
- **Yazarlar / yıl / dergi:** Zhou J ve ark. / 2024 (koleksiyon 2025-07) / Am J Epidemiol 194(7):1959–1966
- **DOI / PMID:** 10.1093/aje/kwae376 / 39358993 · PMCID: PMC12234219
- **Tam metne erişildi mi:** evet (PMC önizleme) / supplement .zip satır-satır doğrulanmadı → **TASLAK**
- **Supplement okundu mu:** hayır (yalnızca Fig 1–4 + Tablo 1 önizlemesi; Tablo S1–S17 doğrulanmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / VA193-cozum3-secim-tekrar

## SINIFLANDIRMA (Aday B)
- **D kodu:** D0 (doğal-deney metodolojisi; obezite mekanizması değil)
- **E kodu:** E-kapsam dışı · **Gerekçe:** kıtlık-maruziyeti; doz=900 kcal/gün eşiği
- **İlgili katman(lar):** kapsam dışı
- **Rakip model bağlantısı:** yok

## TASARIM (Aday B)
- **Model sistemi:** insan kohortu; DHWFS n=950 (485 maruz, 161 zaman-kontrolü, 304 kardeş-kontrolü); yaş ~59
- **n:** toplam 950 ; maruz 485 / zaman 161 / kardeş 304
- **Süre:** gestasyonel maruziyet (ort. 17 hf <900 kcal/gün) → ~60 y sonra BMI
- **Maruziyet:** 1944–45 Hollanda kıtlığı (26-Kas-1944–12-May-1945 eşik)
- **Kontrol:** aynı hastane zaman-kontrolleri + aynı-cinsiyet kardeşler
- **Randomizasyon:** yok (doğal deney) · **Körleme:** uygulanamaz
- **Birincil sonlanım:** BMI farkı + BMI-PGI rGE + GxE (üç adımlı plan metinde)
- **Ölçüm yöntemi:** SECA + stadiometre BMI; GSA-array + 1000G imputasyon; LDpred2-auto PGI (GIANT BMI)
- **Kayıt no/protokol:** yok (K9 uygulanamaz)

## VERİ (Aday B — Fig/Tablo düzeyinden)

| Sonlanım | Kontrol | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI (maruz vs tüm kontrol) | — | Beta=0.28 SD | — | — | 95% CI 0.16–0.40, P<.001 | metin+Fig 3A |
| BMI (maruz vs zaman) | — | Beta=0.25 SD | — | — | 95% CI 0.06–0.43, P=.009 | metin+Fig 3A |
| BMI (kardeş-farkı) | — | Beta=0.29 SD | — | — | 95% CI 0.12–0.46, P<.001 | metin+Fig 3A |
| PGI-BMI ilişkisi | — | r≈0.41–0.46 | PGI varyansın ~%17'si | — | P<.001 | metin+Fig 4 |
| rGE (maruz vs tüm) PGI farkı | kontroller | maruz hafif yüksek | d=0.10 SD | — | 95% CI −0.02–0.21, P=.092 | metin+Fig 3C |
| rGE (maruz vs zaman) | — | d=0.04 | — | — | P=.674 | metin |
| rGE (kardeş-farkı) | — | d=0.04 | — | — | P=.601 | metin |
| PGI-kovaryatlı famine-etkisi | — | değişmedi (atenüasyon yok) | — | — | Fig 3A çakışık CI | Fig 3A |
| GxE (PGI×maruziyet) | — | fark sıfırdan farksız | — | — | P>.457 | metin+Fig 4 |

- **Dağılım ölçüsü:** Beta SD biriminde; ham BMI SD ~4.2–4.8 (Tablo 1)
- **Baz değer (K8):** maruz 28.3±4.8; zaman 27.1±4.2; kardeş 27.0±4.2 kg/m²
- **Doz–yanıt (K4):** süre/zamanlama duyarlılıkları supplementte (doğrulanmadı)
- **Zaman seyri:** tek nokta (~59 y)
- **Etki büyüklüğü:** rGE d=0.10 (güç eşiği d>0.18 için %80 güç; famine-etkisini açıklama için gereken d≈1.3'ün çok altında)
- **Dropout:** izlem 2417→950 genetik örnek; doğum-karakteristik farkı yok (metin beyanı)

## VERİDEN ÇIKARDIĞIMIZ (Aday B)
- **Ne gösteriyor:** Fig 3A+3C+Fig 4 birlikte: famine-BMI etkisi PGI-kovaryatına dayanıklı; rGE küçük ve ns; GxE yok. Seçim-yanlılığı açıklaması Fig-düzeyinde dirençle karşılaşıyor (NULL).
- **Ne göstermiyor:** Göç-seçim tekrarı göstermiyor (kıtlık kohortu, göç yok); küçük rGE/GxE dışlanamaz (güç sınırı yazarlarca not edilmiş).
- **Nedensellik etiketi (K6):** KORELE (NULL) · **Gerekçe:** rGE≈0 + kovaryatlı etki değişmedi → genetik-seçim konfoundingine dirençli famine-BMI ilişkisi; ancak göç-mekanizmasına taşınamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir (genotip konsepsiyonda sabit) · ayrıştırıcı veri var (kardeş-farkı rGE≈0, PGI-RC düzeltmesi Tablo S16 — supplement doğrulanmadı, TASLAK şerhi).
- **İnsana çeviri mesafesi:** Hollanda-1944 bağlamına özgü; Çin/Ukrayna kıtlıklarına genellenemez (yazar şerhi).

## YAZAR İDDİASI (Aday B)
- **Abstract/Discussion'da ne iddia ediliyor:** Büyük-ölçekli genetik konfounding yok; DHWFS doğal-deney geçerli; yöntem genetik-veriyle seçim-yanlılığı taramasına örnek.
- **Veriyle uyumlu mu:** evet (Fig 3–4 sınırları içinde) · **Fark:** küçük-etki rGE/GxE için güç yetersizliği TASLAK şerhi olarak kalır.

## ZAYIFLIKLAR VE UYARILAR (Aday B)
- **Metodolojik:** tek zamanlı BMI (~59 y); PGI eksik kalıtılabilirlik (%17 vs üst-sınır %30–40); ebeveyn-jenerasyonu etki-taşınabilirliği bilinmiyor.
- **İstatistik:** küçük rGE/GxE için güç sınırlı; ölçüm-hatası PGI-RC ile kısmen ele alınmış (supplement doğrulanmadı).
- **Finansman (K11):** metin önizlemesinde çıkar çatışması satırı doğrulanmadı.
- **Tekrarlanabilirlik (K10):** LDpred2 + PRSice2 C+P tutarlı (metin beyanı, supplement doğrulanmadı); bağımsız kohort tekrarı yok.

---

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (kayıt TASLAK; iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (tek-dize görevi; yeni tarama açılmadı)
- **Açtığı veri açığı:** göç-bağlamlı seçim-tavanını geçen Fig-sinyali için veri açığı sürüyor

## HÜKÜM (tek-dize cevabı)
- **repeat-YOK:** `(migration AND selection AND obesity/BMI)` dizesinde göç-bağlamlı Fig-düzeyinde seçim-dirençli tekrar sinyali bulunamadı.
- Aday A (Miwa 2026) göç-seçim zamanlaması taşıyor ancak SEÇİM-TAVANI'na takılır (n=22 + GWAS taşınabilirlik şerhi) → tekrar sayılmaz, TASLAK.
- Aday B (Zhou 2024) Fig-düzeyinde seçim-dirençli NULL taşıyor ancak göç-bağlamı yok → VA-193 göç-tekrarı sayılmaz, TASLAK.
- Ortak (joint) göç+seçim+obezite Fig-sinyali yok.
- **K6:** KORELE (her iki aday için de nedensellik yok) · **K7:** A-uygulanamaz/ayrıştırıcı-yok; B-uygulanabilir/kardeş-farkı+rGE≈0 (supplement-TASLAK şerhiyle).
