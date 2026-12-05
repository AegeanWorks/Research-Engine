# ÇALIŞMA KAYDI — Rimbach 2022, IAEA DLW tekrarlanabilirliği + kısa-dönem kompozisyon-null (VA-195)

> Sorgu: `TITLE_ABS:("doubly labeled water" OR DLW) AND TITLE_ABS:(weight OR plateau OR "weight loss") AND TITLE_ABS:(longitudinal OR serial OR trajectory)` — Europe PMC REST + web, damga 2026-11-04. Bu sorgu ham hitCount 26 verdi (yüksek gürültü); Fig/Tab + seri-DLW + DXA/izotop-kompozisyon filtresiyle bu kayda inildi. T280 omurgasını (Breit 2025 DLW bandı, Lichtman, Siroux) tekrarlamaz; üzerine su-bölmesi + stabilite-penceresi + birey-içi korelasyon derin-kesiti ekler.

## KÜNYE
- **Başlık:** Total energy expenditure is repeatable in adults but not associated with short-term changes in body composition
- **Yazarlar / yıl / dergi:** Rimbach R, Yamada Y, Sagayama H, Ainslie PN ve ark. + IAEA DLW Database Consortium (Pontzer H, Speakman JR son-yazarlar) / 2022 / Nature Communications 13:99
- **DOI / PMID:** 10.1038/s41467-021-27246-z / PMID 35013190 (PMCID PMC8748652, açık erişim; 2026-11-04 doğrulandı)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–2 + Tablo 1 + Methods sayıları çıkarıldı)
- **Supplement okundu mu:** kısmen (Suppl Fig 1a–c + Suppl Note 1 metin-göndermesi; aralık-etkisi yok hükmü metinden)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-195

## SINIFLANDIRMA
- **D kodu:** D3 (insan, prospektif-tekrarlı gözlemsel kohort, objektif maruziyet biyobelirteci: seri DLW + izotop-seyreltme kompozisyonu)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = eser-izotop DLW (fizyolojik su havuzunu bozmaz) ; insanda ölçülen aralık = serbest-yaşam TEE/TBW (doğrudan aynı yöntem) ; oran = ~1 kat
- **İlgili katman(lar):** L1 (ölçüm-hatası / enerji dengesi)
- **İlgili hipotez kartı/kartları:** S01.11 (Ö2: gürültü bandı; G05 durağan-faz yorumu)
- **Rakip model bağlantısı:** M-EBM (lehte-nötr: düşük-TEE risk hipotezine karşı null; alım-kanalı bu kayıtta test edilmedi)

## TASARIM
- **Model sistemi:** insan yetişkin + çocuk, serbest-yaşam; IAEA DLW veritabanı v3.1.2 (6.787 TEE ölçümü, 23 ülke; ortak hesaplama denklemiyle yeniden-hesaplanmış)
- **n:** toplam 395 birey (tekrarlı ölçümü olanlar): **348 yetişkin** (696 TEE ölçümü) + **47 çocuk** (114 TEE ölçümü) ; kompozisyon-model alt-kümesi: **267 yetişkin (20–60 y)** + >4-hafta alt-kümesi **53 yetişkin** ; **biyolojik replikat** 395 katılımcı / teknik replikat yok (DLW: ~1–2 haftalık entegre ortalama)
- **Süre:** tekrar-aralığı ortalama ± SD **1.9 ± 2.9 yıl** (tüm tekrarlı çiftler); kompozisyon modelleri: **7.4 ± 12.2 hafta** (N=267) ve **29.1 ± 12.8 hafta** (N=53, >4 hafta koşulu)
- **Maruziyet / müdahale:** yok (gözlemsel tekrar; enerji kısıtlaması yok, habitüel diyet/aktivite)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (birey-kendinin-kontrolü: birey-içi vs bireyler-arası varyans ayrıştırması)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (karışık-model, körleme raporlanmadı)
- **Birincil sonlanım (önceden belirlenmiş):** (1) yaş/cinsiyet/FFM/FM-düzeltilmiş TEE tekrarlanabilirliği R (ICC); (2) düzeltilmemiş TEE ile FM / %FM arası birey-içi (re) ve bireyler-arası (rind) korelasyon
- **Ölçüm yöntemi:** TEE = DLW (izotop seyreltme, ortak denklem); vücut ağırlığı = tartı; FFM = **izotop-seyreltme TBW / hidrasyon sabiti** (yaş-kilo varyasyonuna göre düzeltilmiş dilüsyon-alanı + FFM-hidrasyonu); FM = ağırlık − FFM; %FM türetildi
- **Kayıt (registry) no ve protokol uyumu:** veritabanı-ikincil-analizi (NCT yok); tüm çalışmalar yerel-etik-onaylı (Methods); sonlanım kayması değerlendirmesi uygulanamaz (kayıtlı RKÇ değil)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş
- [ ] Sükroz/nişasta eşlenmiş
- [ ] Termonötralite belirtilmiş (___ °C)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş
- [ ] Barındırma (tekli/çoklu) belirtilmiş
- [ ] Her iki cinsiyet

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM
- [ ] Serum tipi/konsantrasyonu ___
- [ ] O₂ gerilimi ___ %
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı
- [ ] Hücre hattı + pasaj no ___
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Düzeltilmiş-TEE tekrarlanabilirlik R, tümü (N=395) | R = 0.54, SE 0.035 | — | — | — | CI 0.472–0.608; p-LRT <0.0001, p-perm <0.001 | Fig 1a + metin |
| Düzeltilmiş-TEE tekrarlanabilirlik R, yetişkin (N=348) | R = 0.64, SE 0.033 | — | — | — | CI 0.578–0.703; p-LRT <0.0001, p-perm <0.001 | Fig 1b + metin |
| Düzeltilmiş-TEE tekrarlanabilirlik R, çocuk (N=47) | R = 0.00, SE 0.077 | — | — | — | CI 0.000–0.262; p-LRT = 1.0, p-perm = 1.0 (ns) | Fig 1c + metin |
| Vücut-ağırlığı tekrarlanabilirlik R, tümü | R = 0.96, SE 0.004 | — | — | — | CI 0.952–0.967; p <0.0001 | Fig 1d + metin |
| Vücut-ağırlığı tekrarlanabilirlik R, yetişkin | R = 0.94, SE 0.006 | — | — | — | CI 0.929–0.952; p <0.0001 | Fig 1e + metin |
| Vücut-ağırlığı tekrarlanabilirlik R, çocuk | R = 0.38, SE 0.107 | — | — | — | CI 0.166–0.583; p-LRT <0.0001, p-perm = 0.012 | Fig 1f + metin |
| Tablo 1 Model 1 (N=267): TEE–FM rp / rind / re | -0.07 / -0.09 / 0.04 | — | — | — | %95 CI: (-0.16–0.04) / (-0.21–0.05) / (-0.10–0.16) — üçü de ns | Tablo 1A |
| Tablo 1 Model 2 (N=267): TEE–%FM rp / rind / re | -0.04 / -0.01 / -0.05 | — | — | — | %95 CI: (-0.14–0.07) / (-0.15–0.12) / (-0.19–0.06) — üçü de ns | Tablo 1A |
| Tablo 1 Model 3 (N=53, >4 hf): TEE–FM rp / rind / re | 0.09 / 0.07 / 0.29 | — | — | — | %95 CI: (-0.16–0.31) / (-0.29–0.40) / (-0.02–0.47) — üçü de ns | Tablo 1B |
| Tablo 1 Model 4 (N=53, >4 hf): TEE–%FM rp / re | 0.19 / 0.18 | — | — | — | %95 CI: (-0.06–0.38) / (-0.09–0.40) — ns (rind metin-baskıda tutarsız, hükme alınmadı) | Tablo 1B |
| Fig 2a: bazal-düzeltilmiş-TEE → Δağırlık (N=267) | eğim -0.001 ± 0.002 | — | — | — | t = -0.612, df 265, p = 0.541, adj-R² = -0.002 (ns) | Fig 2a + metin |
| Fig 2b: bazal-düzeltilmiş-TEE → Δ%yağ | eğim 0.020 ± 0.017 | — | — | — | t = 1.206, df 265, p = 0.229, adj-R² = 0.001 (ns) | Fig 2b + metin |
| Fig 2c: Δ(düzeltilmiş-TEE) → Δağırlık | eğim 0.009 ± 0.003 | — | — | — | t = 2.563, df 265, p = 0.01, adj-R² = 0.020 (zayıf-pozitif; yön: TEE-artan daha ağır) | Fig 2c + metin |
| Fig 2d: Δ(düzeltilmiş-TEE) → Δ%yağ | eğim -0.023 ± 0.022 | — | — | — | t = -1.042, df 265, p = 0.298, adj-R² = 0.0003 (ns) | Fig 2d + metin |
| Ort-düzeltilmiş-TEE → Δağırlık / Δ%yağ | 0.001 ± 0.003 / 0.017 ± 0.019 | — | — | — | p = 0.692 / p = 0.336 (ikisi de ns) | metin (Fig 2 efsanesi) |

- **Dağılım ölçüsü:** tekrarlanabilirlikte SE + %95 CI (bootstrap); korelasyonlarda %95 kredibil-aralık; regresyonlarda SE + t + adj-R²
- **Baz değer (baseline) ve mutlak ölçek (K8):** IAEA havuzu 23 ülke; TEE mutlak MJ/gün değeri bu kaydın VERİ'si değil (düzeltilmiş-artık skorlar kullanıldı); ağırlık-kompozisyon mutlakları havuz-heterojenliği nedeniyle raporlanmadı
- **Su bölmesi (VA-195 zorunlu):** TBW = dilüsyon-alanı (toplam-vücut-su havuzu); FFM-hidrasyonu (FFM'in su-içeriği) yaş + vücut-ağırlığı varyasyonuna göre düzeltildi; FFM izotop-seyreltmeden, FM = ağırlık − FFM (Methods)
- **Ölçüm-hata bandı:** yazar-tartışması: FFM'deki küçük hatalar (ölçüm-impresizyonu + hidrasyon-sabiti varyasyonu) kg/hafta hızlarını şişirir; kısa aralıklar hatayı büyütür; >4-hafta kısıtı etkiyi azaltır (Discussion)
- **Doz–yanıt (K4):** yok (gözlemsel; tek-maruziyet yok)
- **Zaman seyri:** tekrar-aralığı 1.9 ± 2.9 yıl (tam tekrar-kümesi); kompozisyon penceresi 7.4 ± 12.2 hf (N=267) ve 29.1 ± 12.8 hf (N=53); Suppl Fig 1a–c: aralık uzadıkça R düşmedi
- **Etki büyüklüğü (standardize):** Fig 2c adj-R² = 0.020 (açıklanan varyans %2)
- **Dropout / kayıp veri:** havuz-ikincil-analizi; eksik-DLW/DXA aralığı analiz-dışı (imputasyon raporlanmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 bootstrap-dağılımları (nokta + CI, yukarıda); Fig 2 saçılım-eğimleri (Tablo-dışı, metin-hükmüyle)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) Düzeltilmiş-TEE yetişkinde tekrarlanabilir-duraylı bir özelliktir (R 0.64) ama tartı kadar değil (R 0.94) — bireysel enerji-açığı okuması tartı-kadar-keskin değildir. (ii) Kısa-dönemde (haftalar) düşük-TEE yağlanmaya gitmez, yüksek-TEE yağlanmadan korumaz: TEE–FM / TEE–%FM birey-içi + bireyler-arası korelasyonların TAMAMI ns (Tablo 1, N=267 ve N=53). Tek anlamlı sinyal ters-yönlüdür (ΔTEE-artan daha ağır, R² %2) — nedensel okunamaz, eşzamanlı-kütle etkisidir. (iii) Su-bölmesi (dilüsyon-alanı + hidrasyon-düzeltmesi) kompozisyonun ve TEE'nin ayrılmaz parçasıdır; kısa-aralık hızları su-gürültüsüne gömülür.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Uzun-dönem kilo-alım riskini göstermez (pencere haftalar; yazarın Discussion-uyarısı). "TEE şişmanlatmaz" evrensel-hüküm değildir — test edilen aralık haftalar-mertebesidir. Çocuk-null'unun mekanizmasını göstermez (büyüme-gürültüsü yorumu yazar-spekülasyonudur).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** manipülasyon yok; birey-içi (re) + bireyler-arası (rind) ayrışması nedensel-yön vermez; tek longitudinal-öncelik (bazal-TEE → Δağırlık) ns
- **Ters nedensellik kontrolü (K7):** uygulanabilir (düşük-TEE → yağlanma mı, yağlanma → TEE mi) ; ayrıştırıcı veri var — kısmen (bazal-TEE'nin Δağırlık/Δ%yağı öngörememesi + ΔTEE–Δağırlık eşzamanlılığı, ters-yönü desteklemez ama dışlamaz)
- **İnsana çeviri mesafesi:** doğrudan insan serbest-yaşam DLW verisi; ancak IAEA-havuz heterojenliği (23 ülke, çok-protokol) + çocuk-kümesi küçük (N=47)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** TEE yetişkinde tekrarlanabilir (çocukta değil); yaş/cinsiyet/FFM/FM-düzeltilmiş TEE kısa-dönem ağırlık/kompozisyon değişimiyle ilişkili değil (tek-pozitif ΔTEE–Δağırlık hariç); düşük-TEE kilo-alım risk-faktörü değildir, yüksek-TEE korumaz (test edilen aralıklar için).
- **Veriyle uyumlu mu:** evet · **Fark nerede:** "risk-faktörü değildir" dili aralık-sınırlıdır (haftalar); yazar Discussion'da bu sınırı kendisi koydu

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** havuz-ikincil-analizi (protokol-heterojenliği: DXA YOK, kompozisyon izotop-türevi; tartı-protokolleri merkezden-merkeze değişir); mutlak TEE (MJ/gün) raporlanmadı (artık-skor analizi); fiziksel-aktivite/diyet eşzamanlı-ölçülmedi (alım-kanalı kör)
- **İstatistik sorunları:** N=53 alt-kümesi dar (Tablo 1B CI'ları geniş, ör. re 0.29 CI -0.02–0.47); çoklu-model (4 model + 6 regresyon) — yazar düzeltme raporlamadı, ancak ana-hüküm null olduğu için şişme-riski lehte-değil
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NSF + NIH (R01 DK080763, P30 DK072476) + Novo Nordisk Fonden; bildirilen COI yok
- **Tekrarlanabilirlik (K10):** IAEA-havuzu içi (ortak-denklem yeniden-hesabı); bağımsız-tekrar bu kayıtla test edilmedi; Wong 2014 DLW-reprodüksiyon zinciriyle yön-uyumlu

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** T280-1128 zinciri (bireysel objektif bant ±120–270 kcal/gün; bu kayıt: tartı R 0.94 vs TEE R 0.64 + kısa-aralık FM-null → durağan-fazın bir kısmı ölçüm/su-gürültüsüdür)
- **Bu çalışmanın zayıflattığı iddia(lar):** "düşük-TEE kısa-dönemde yağlanmayı öngörür" (Tablo 1 + Fig 2a–b null)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Speakman 2023 IAEA seküler-TEE (T293-L2'de kayıtlı); Wong 2014 DLW-reprodüksiyon (metodoloji-zincir); POWERS protokolü (PMID 41249847, VA-195 tasarım girdisi — seri-DLW+DXA + ağırlık-stabilite koşulu)
- **Açtığı veri açığı:** VA-195 (bireysel su-bölmesi + REE/k ayrıştırmalı kilo-kaybı-plato kohortu; bu kayıt kilo-kaybı-değil serbest-yaşam dalgalanmasıdır)
