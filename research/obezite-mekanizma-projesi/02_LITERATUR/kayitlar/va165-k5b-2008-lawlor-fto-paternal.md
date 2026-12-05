# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

> Sorgu damgası: 2026-11-04 · Europe PMC REST + web: TITLE_ABS:("maternal obesity" OR GDM) AND TITLE_ABS:(offspring) AND TITLE_ABS:(genetic OR confounding OR "paternal") → 312 hit (Python urllib ile doğrulandı; PowerShell DNS çözemedi). Bu kayıt atanan sorgu-kümesi dışından web-tamamlayıcı olarak seçildi; klasik paternal-simetri/FTO-IV karşı-kanıtı olduğu için Europe PMC core-kayıt ile PMID/DOI doğrulandı. K5b adversarial havuz kaydı.

---

## KÜNYE
- **Başlık:** Exploring the Developmental Overnutrition Hypothesis Using Parental-Offspring Associations and FTO as an Instrumental Variable
- **Yazarlar / yıl / dergi:** Lawlor DA, Timpson NJ, Harbord RM, Leary S, Ness A, McCarthy MI, Frayling TM, Hattersley AT, Davey Smith G / 2008 / PLoS Medicine 5(3):e33
- **DOI / PMID:** 10.1371/journal.pmed.0050033 / PMID 18336062 (PMCID PMC2265763; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y)
- **Tam metne erişildi mi:** evet (PMC2265763 fullTextXML; Abstract + Results + Table 1–3 + Fig 1–3 metin-içi okundu — sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** evet (Text S1 + Table S2 missing-data + Table S3 non-paternity duyarlılığı metin-içi atıflarıyla; S1 korelasyon tablosu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va165-k5b (counter-evidence subagent)

## SINIFLANDIRMA
- **D kodu:** (öneri) D4 — prospektif doğum kohortu + paternal negatif-kontrol + offspring-genotip ayarlı tek-varyant enstrümantal değişken (FTO) triangülasyonu · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = per-1-SD ebeveyn BMI (standardize; kg/m² duyarlılığı da var) ; insanda ölçülen aralık = aynı (ALSPAC gebe BMI dağılımı) ; oran = ~1 kat (gözlemsel-enstrümantal)
- **İlgili katman(lar):** L1 (fenotip: DXA total yağ-kütlesi 9–11y + lean-kütle) + L9 (gelişimsel pencere: pre-pregnancy → 9–11y)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: maternal-obezite intrauterin programlama → yavru adipositesi) + M-OBS (yöntem: paternal negatif-kontrol + FTO iletim-karıştırması ayrışımı)

## TASARIM
- **Model sistemi:** insan popülasyonu; ALSPAC prospektif popülasyon-doğum kohortu (1991–1992 Avon, İngiltere; tekil canlı doğumlar); 9y ve 11y kliniklerine çağrılan sağ-kalanlar
- **n:** toplam 7.808 (9y veya 11y DXA'ya katılan); parental-trio analiz 4.091 (%52); FTO-IV analiz 3.263 (%42); eligible 9y 7.221 + 11y 6.710 ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet pre-pregnancy (kayıt anketi) → sonlanım 9y ve 11y DXA
- **Maruziyet / müdahale:** maternal + paternal pre-pregnancy BMI (gebelikte öz-bildirim anketi); maternal FTO rs9939609 A-alleli (additif model) — offspring FTO ayarlı/ayarsız; müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** paternal-BMI negatif-kontrol (aynı ailesel karıştırmayı paylaşır, intrauterin-yol YOK) + offspring-FTO ayarlaması (iletim-yolu kapatma, Fig 1 DAG); diyet kontrolü yok
- **Randomizasyon:** yok (Mendel-randomizasyonu enstrümantal) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** yavru cinsiyet-yaş standardize total yağ-kütle z-skoru (DXA) 9–11y; sekonder lean-kütle z-skoru
- **Ölçüm yöntemi:** DXA total/trunkal yağ + total/trunkal lean (total≈trunkal korelasyonlu, yalnızca total raporlanıyor; Table S1); ebeveyn boy-kilo öz-bildirim; FTO genotipleme (maternal + offspring)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel kohort; K9 ön-kayıt yok; missing-data Text S1 + Table S2 (allele frekansları outcome'lu/outcome'suz aynı, HWE sapması yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan prospektif kohort + aile-genetik IV — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: trio n | — | 4.091 trio; IV n 3.263 | — | — | — | Fig 2 + metin |
| Gözlemsel maternal BMI → yağ-kütle z (per-1-SD maternal BMI, tüm modeller) | paternal-eğim ref | +0.24 SD | — | — | %95 CI 0.22–0.26 | Abstract + Table 1 |
| Gözlemsel paternal BMI → yağ-kütle z (per-1-SD paternal BMI) | — | +0.13 SD | maternal–paternal = +0.11 SD | maternal %85 daha büyük | %95 CI 0.11–0.15; P_dif <0.001 | Abstract + Table 1 |
| kg/m² ölçeği (tam-ayarlı Model 3 eşdeğeri): maternal | — | +0.06 SD per 1 kg/m² | — | — | %95 CI 0.05–0.07 | metin (Table 1) |
| kg/m² ölçeği: paternal | — | +0.04 SD per 1 kg/m² | fark p=0.002 | — | %95 CI 0.03–0.05 | metin (Table 1) |
| Maternal BMI → lean-kütle | — | yağ-etkisinden zayıf; paternal-lean ile benzer | — | — | Table 1 | Table 1 |
| Non-paternity duyarlılığı (Table S3): maternal–paternal fark | varsayılan 0.11 SD | %10 non-paternity 0.08 SD; %20 non-paternity 0.05 SD (robust ama sönümlü) | −0.03 / −0.06 SD | −%27 / −%55 | Table S3 | metin + Table S3 |
| Maternal FTO → maternal BMI (per A-alleli) | — | +0.09 SD | — | — | %95 CI 0.04–0.14 | metin (Table 2 bağlamı) |
| Offspring FTO → offspring yağ-kütle (per A-alleli) | — | +0.13 SD | — | — | %95 CI 0.09–0.18 | metin |
| Offspring FTO → lean-kütle | — | +0.03 SD | — | — | %95 CI 0.00–0.06 | metin |
| Offspring FTO-yağ etkisi maternal-kiloya göre: normal (<25) vs ≥25 | 0.13 [0.08–0.18] | 0.11 [0.04–0.18] | — | — | P_interaction=0.87 | metin |
| **FTO-IV offspring-FTO AYARSIZ: maternal BMI → yağ-kütle** | — | **OLS ile uyumlu (nedensel görünüyor = konfoundlu)** | — | — | first-stage F=12.9 | **Table 3 + metin** |
| **FTO-IV offspring-FTO AYARLI: maternal BMI → yağ-kütle z (per-1-SD)** | — | **−0.08 SD** | **OLS'ten −0.32 SD sapma (işaret tersine)** | — | **%95 CI −0.56–0.41; OLS ile fark p=0.17** | **Abstract + Table 3** |
| Fig 3 medyan total yağ-kütle 9y (maternal×offspring genotipi) | maternal-genotip strata içi etkisiz | offspring A-alleli arttıkça tüm maternal-stratalarda yağ artıyor | — | — | Fig 3 (11y aynı) | Fig 3 + metin |
| FTO-konfounder kontrolü (Table 2) | maternal/offspring FTO konfounderlarla ilişkisiz | kilolu/obez anneler manuel-sınıf/düşük-eğitim/yüksek-parite ile ilişkili | — | — | Table 2 | Table 2 |

- **Dağılım ölçüsü:** lineer beta %95 CI (z-skoru) + P_dif (maternal-paternal z-testi) + IV 2SLS CI + first-stage F
- **Baz değer (baseline) ve mutlak ölçek:** (K8) z-skoru birimi; kg/m² duyarlılığı raporlanıyor (0.06 vs 0.04 SD per kg/m²)
- **Doz–yanıt (K4):** sürekli-per-SD / per-alleli additif; doz-seviyesi yok (tek-enstrüman)
- **Zaman seyri:** tek-sonlanım 9–11y (iki klinik birleştirilmiş); doğum→9y nedensel-pencere
- **Etki büyüklüğü (standardize):** gözlemsel maternal 0.24 vs paternal 0.13 (fark 0.11, non-paternity %20'de 0.05); IV ayarlı −0.08 [−0.56–0.41] (null, geniş-CI)
- **Dropout / kayıp veri:** 7.808 → 4.091 trio (%52) + 3.263 IV (%42); Text S1 + Table S2'de missing-data yanlılığı önemli değil
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 akış (kayıp-kademe sayıları metinde); Fig 3 medyan-yağ genotip-strata barları (sayısal tablo ana-metin alıntısı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Offspring-FTO ayarlanmadan maternal-FTO nedensel görünürken ayarlanınca işaret tersine dönüp nulla sönüyor (−0.08 [−0.56–0.41]); Fig 3'te yağ yalnızca offspring-alleliyle artıyor, maternal-genotip strata-içi etkisiz. Gözlemsel maternal-paternal fark (0.11 SD) non-paternity %20'de 0.05 SD'ye iniyor — küçük ve iletimle açıklanabilir büyüklükte.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Maternal-BMI intrauterin-etkisi sıfırdır-kanıtlandı" göstermiyor — IV CI geniş (−0.56–0.41), küçük-etki dışlanamaz (yazar-limiti); 9–11y sonrası yaşlarda büyüme olasılığı açık bırakılıyor.
- **Nedensellik etiketi (K6):** KORELE → İLETİM-KONFOUNDER (öneri — ana oturum hükmeder) · **Gerekçe:** ayarsız-IV→ayarlı-IV çöküşü (Table 3) + Fig 3 strata-paterni + küçük maternal-paternal farkın non-paternity ile sönümü (Table S3)
- **Ters nedensellik kontrolü (K7):** tasarım-gereği ayrışık (germline enstrüman; ters-yön olanaksız) + paternal negatif-kontrol mevcut
- **İnsana çeviri mesafesi:** doğrudan insan; evren ALSPAC tek-kohort 1991–92 İngiltere (yüksek-gelirli) → diğer-kökenlere genelleme-sınırlı; BMI öz-bildirimli

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Ne parental-karşılaştırma ne FTO-IV, gebelikte daha büyük maternal BMI'nın 9–11y yağ-kütlesinde belirgin etkisi olduğunu düşündürmüyor; gelişimsel-aşırı-beslenme son-obezite-epidemisini sürüklemiş olası-değil; diyet/aktivite müdahaleleri epidemiyi yavaşlatabilir/durdurabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** maternal-paternal fark istatistiksel-anlamlı (p<0.001) olduğu için yazar ilk-yaklaşımı "zayıf-destek" sayıyor; esas hüküm IV-nulla + farkın epidemiyi açıklayamayacak küçüklüğüne dayanıyor (0.11→0.05 SD)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ebeveyn-BMI öz-bildirimli; tek-lokus IV (FTO) zayıf-enstrüman (F 10.1 ayarlı, R² küçük); ALSPAC tek-kohort; DXA 9/11y birleştirilmiş
- **İstatistik sorunları:** IV CI çok geniş (−0.56–0.41), OLS-IV fark testi güçsüz (p=0.17); çoklu-model karşılaştırması; Table 1 nokta-tahminleri ana-metin özetli
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC, Wellcome Trust, Oxford/Exeter merkez fonları (makale-içi beyan)
- **Tekrarlanabilirlik (K10):** bu kayıtta bağımsız-tekrar yok; yazar Avustralya-kohortu (güçlü-maternal) vs ALSPAC (eşit) çelişkisini tartışıyor; Richmond 2017 çok-varyantlı MR bu kaydı tamamlıyor

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** maternal-BMI → 9–11y yağ-kütlesi güçlü-intrauterin-etki iddiası: (i) ayarlı-FTO-IV −0.08 [−0.56–0.41] (Table 3), (ii) Fig 3'te maternal-genotip strata-içi etkisizliği, (iii) maternal-paternal farkın 0.11→0.05 SD'ye sönümü (Table S3)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Frayling 2007 FTO-GWAS (ref 15, enstrüman-kaynağı); Alspac parental-eşitlik çalışması (ref 10); Richmond 2017 32/97-varyant MR (bu brifing eşi)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) çok-varyantlı maternal/offspring-ayrıştırmalı IV + paternal-genotip üçlüsü ile dar-CI tekrarı gerekli
