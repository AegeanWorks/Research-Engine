# ÇALIŞMA KAYDI — VA-179 U-EĞRİSİ KOHORTU (LBW / MAKROZOMİ) + MATERNAL-YAŞ FİGÜR TARAMASI

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md`. Kural K1: VERİ sayılarla dolu; yazar cümlesi yalnızca YAZAR İDDİASI'nda.

---

## KÜNYE
- **Başlık:** Nonlinear association between birth weight and overweight/obesity in children aged 3–6 years: a retrospective analysis of 13 cities in China
- **Yazarlar / yıl / dergi:** Liu S, Li S, Zhang S, Song J, Tu C, Huang H / 2026 / Front Nutr (Sec. Nutritional Epidemiology, Vol.13)
- **DOI / PMID:** DOI 10.3389/fnut.2026.1883738 / PMID 42845592
- **Tam metne erişildi mi:** evet (Frontiers açık erişim, 23.09.2026 yayımı; Fig1–Fig6 + Tab1–Tab3 tam metinden okundu; abstract kullanılmadı)
- **Supplement okundu mu:** evet (Appendix Tab A1–A4 duyarlılık: karma-etkili lojistik + eşik-değişimi + gestasyonel-yaş-çıkarma)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T421 VA-179 U-eğrisi taraması

## SINIFLANDIRMA
- **D kodu:** D3 (insan gözlemsel retrospektif kohort / tarama; STROBE uyumlu)
- **E kodu:** E1 (insan gözlemsel doz-kategori karşılaştırması) · **Gerekçe:** kullanılan doz = kategorik doğum ağırlığı (<2.5 / 2.5–4.0 / ≥4.0 kg, ort 2.20 / 3.36 / 4.22 kg) ; insanda ölçülen aralık = aynı kohort içi doğal dağılım (1.5–6.0 kg RCS aralığı) ; oran = farmakolojik kat-değil, kategori-karşıtlığı (gözlemsel, doz-yükseltme yok)
- **İlgili katman(lar):** L2 (erken-yaşam / gelişimsel programlama) — L1 antropometri sonlanımı
- **İlgili hipotez kartı/kartları:** VA-179 (doğum-ağırlığı × adipozite U-eğrisi sorgusu); H22 maternal-yaş/Ç-53 bağlamı bu kayda iddia-üretmez
- **Rakip model bağlantısı:** M-DEV (gelişimsel programlama) · M-OBS (gözlemsel konfounder: maternal-BKİ/GDM/genetik/SES)

## TASARIM
- **Model sistemi:** insan popülasyonu; Jiangsu Fiziksel Uygunluk Taraması 3 dalga (2011/2015/2019), 13 şehir, 3–6 yaş; %51.1 erkek (11.932) / %48.9 kız (11.430); ortalama yaş 4.91 (SD 1.04)
- **n:** toplam 23.362 ; grup başına LBW 475 (%2.0) / Normal 20.334 (%87.1) / Makrozomi 2.553 (%10.9) ; **biyolojik replikat** 23.362 çocuk / teknik replikat yok (tek BMI ölçümü)
- **Süre:** doğum → 3–6 yaş izlem (retrospektif); tarama dalgaları 2011 (7.658) / 2015 (7.008) / 2019 (8.696)
- **Maruziyet / müdahale:** doğum ağırlığı kategorisi (ebeveyn + doğum belgesi, 0.1 kg): LBW <2.5 kg / Normal 2.5–4.0 kg / Makrozomi ≥4.0 kg; sürekli değişken olarak RCS (referans 3.4 kg, 5 knot: 5/27.5/50/72.5/95 persentil)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Normal doğum ağırlığı (2.5–4.0 kg) referans; diyet/çözücü yok (gözlemsel)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (açık kayıt)
- **Birincil sonlanım (önceden belirlenmiş):** 3–6 yaş fazla kilo / obezite / birleşik (Çin WS/T 423-2022 BMI-SDS: fazla kilo +1SD–+2SD; obezite ≥+2SD, ≥+3SD dahil)
- **Ölçüm yöntemi:** stadiometre (0.1 cm) + standart elektronik tartı (0.1 kg) → BMI kg/m²; ki-kare + ANOVA + çok-değişkenli lojistik + RCS + forest-plot alt-grup + karma-etkili lojistik
- **Kayıt (registry) no ve protokol uyumu:** STROBE uyumlu retrospektif analiz; Etik: Ningbo Univ Spor Bilimleri TY 2025046; ön-kayıt/registry no yok → K9: sonlanım-kayması dışlanamaz (kesitsel sonlanım), ancak Tab2→Tab3→Fig6 zinciri tutarlı

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (insan)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — evet (E/K ayrı Tab1/Tab2 + forest)

Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Fazla kilo prevalansı (makrozomi vs normal) | Normal: 3.773/20.334 = %18.6 (%95 GA 18.0–19.1) | Makrozomi: 627/2.553 = %24.6 (22.9–26.3) | +6.0 pp | +32.3 rel | ayarlı OR 1.464 (1.326–1.616), p<0.001 | Tab2 + Tab3b |
| Obezite prevalansı (makrozomi vs normal) | Normal: 1.637/20.334 = %8.1 (7.7–8.4) | Makrozomi: 434/2.553 = %17.0 (15.6–18.5) | +8.9 pp | +109.9 rel | ayarlı OR 2.346 (2.087–2.648), p<0.001 | Tab2 + Tab3b |
| Birleşik fazla kilo/obezite (makrozomi vs normal) | Normal: 5.410/20.334 = %26.6 (26.0–27.2) | Makrozomi: 1.061/2.553 = %41.6 (39.6–43.5) | +15.0 pp | +56.4 rel | ayarlı OR 2.006 (1.839–2.188), p<0.001 | Tab2 + Tab3b |
| Fazla kilo (LBW vs normal) — ALEYHTE null | Normal %18.6 | LBW: 79/475 = %16.6 (13.4–20.3) | −2.0 pp | −10.8 rel | ayarlı OR 0.834 (0.645–1.078), p=0.165 NS | Tab2 + Tab3b |
| Obezite (LBW vs normal) — ALEYHTE koruyucu-yönlü | Normal %8.1 | LBW: 27/475 = %5.7 (3.8–8.2) | −2.4 pp | −29.6 rel | ayarlı OR 0.628 (0.421–0.946), p=0.027 | Tab2 + Tab3b |
| Birleşik (LBW vs normal) — ALEYHTE | Normal %26.6 | LBW: 106/475 = %22.3 (18.6–26.3) | −4.3 pp | −16.2 rel | ayarlı OR 0.736 (0.585–0.928), p=0.010 | Tab2 + Tab3b |
| Birleşik (term-LBW vs term-normal) — GESTASYONEL-YAŞ tabakası | Term-normal referans (n≈20.481 term havuzu içi) | Term-LBW: daha düşük birleşik risk | — | — | p=0.001 (anlamlı düşük) ; etkileşim p<0.05 (Fig5) | Fig3a/Fig5a forest |
| Birleşik (preterm-LBW vs preterm-normal) — GESTASYONEL-YAŞ tabakası | Preterm-normal referans (preterm n=1.539, %6.6; LBW içi preterm ~%60) | Preterm-LBW: fark yok | — | — | p>0.05 NS ; etkileşim kaynağı gestasyonel-yaş | Fig3a/Fig5a + metin §3.4 |
| Fazla kilo (term-LBW) — GESTASYONEL etkileşim | Term-normal referans | Term-LBW düşük fazla-kilo riski | — | — | etkileşim p=0.002 (Fig3); preterm/post-term fark yok | Fig3a forest |
| RCS doz-yanıt (sürekli DA → obezite/birleşik riski, ref 3.4 kg) | Ref 3.4 kg OR=1 | Alt aralık 1.5–4.0 kg: yatık eğim; üst aralık 4.0–6.0 kg: dik yükseliş | — | — | P-nonlinearity <0.001 (obezite + birleşik); P-overall <0.001 | Fig6 + Fig2 (ağırlık/BMI) |
| RCS doz-yanıt (sürekli DA → fazla kilo riski) — ALEYHTE zayıf | Ref 3.4 kg OR=1 | İki uçta yassı, ortada artış | — | — | P-nonlinearity =0.021 (sınırda/zayıf) | Fig6 metni |
| Maternal-yaş (doğurganlık yaşı) univariate — MATERNAL-YAŞ figürü | <25y: obezite %8.4 (922/11.001); 25–29y %9.2 (849/9.233); ≥30y %10.4 (321/3.082) | Fazla kilo: %19.1 / %19.4 / %18.5; birleşik: %27.5 / %28.6 / %28.9 | +2.0 pp (≥30 vs <25 obezite) | +23.8 rel | ki-kare: fazla kilo p=0.531 NS; birleşik p=0.122 NS; obezite p=0.001; DA ort: 3.42 / 3.44 / 3.47 kg p<0.001 | Tab1 + Tab2 |
| Maternal-yaş forest-etkileşimi (makrozomi etkisi maternal-yaşa göre değişir mi) — MATERNAL-YAŞ figürü | Normal-DA referans (her maternal-yaş alt-grubunda) | Makrozomi OR tüm doğurganlık-yaşı alt-gruplarında >1, p<0.01; alt-grup farkı yok | — | — | etkileşim p>0.05 NS (Fig4b/Fig5b/Fig3b) | Fig3b/Fig4b/Fig5b forest |
| Gestasyonel-yaş duyarlılık (modelden çıkarma) — GESTASYONEL-YAŞ tavanı | Tam model (8 kovaryat: yaş/cinsiyet/yıl/bölge/kır-kent/gestasyonel-yaş/doğurganlık-yaşı/anne-eğitimi) | Gestasyonel-yaş-çıkarılmış model: OR/p minimal değişim | — | — | kümeleme ICC 0.011–0.018 (varyansın %1.1–1.8'i); gestasyonel-yaş konfounder-değil, efekt-modifiye-edici | Appendix A1/A2/A4 + §3.6 |
| Eşik-duyarlılık (LBW <2.6 / makrozomi ≥3.9) — ALEYHTE sağlamlık | Tab3b referans | LBW-fazla kilo OR 0.834→0.757; LBW-obezite OR 0.628→0.844, p NS'leşir; makrozomi OR'lar düşer ama yön korunur | — | — | LBW-obezite anlamlılığı kaybolur → düşük-uc etkisi kırılgan | Appendix A3 + §3.6 |

- **Dağılım ölçüsü:** SD (sürekli: DA SD 0.46 kg; ağırlık SD 4.24 kg; BMI SD 2.48) / prevalans %95 GA (Tab2 ki-kare); OR %95 GA lojistik (Tab3). *(SEM yok; çeviri gerekmedi)*
- **Baz değer (bazal) ve mutlak ölçek (K8):** Toplam fazla kilo %19.2 (4.479), obezite %9.0 (2.098), birleşik %28.2 (6.577); Normal-DA baz %18.6 / %8.1 / %26.6 üzerinde makrozomi mutlak +6.0 / +8.9 / +15.0 pp. OR tek başına yorumlanmadı.
- **Doz–yanıt (K4):** 3 kategori + sürekli RCS (5 knot); monotonik değil, alt-uc yassı / üst-uc dik nonlineer (J-değil, U-değil); fazla-kilo eğrisi zayıf (p=0.021).
- **Zaman seyri:** etki 3 yaşta en belirgin, yaş büyüdükçe azalır (makrozomi-birleşik genç-yaş etkileşimi p<0.001; obezite genç+kent+düşük-anne-eğitimi p<0.05); dalga-yılı modifikasyonu yok (p>0.05).
- **Etki büyüklüğü (standardize):** Makrozomi-obezite OR 2.346 (büyük-orta); makrozomi-fazla kilo 1.464 (orta); LBW-obezite 0.628 (ters-yönlü küçük, kırılgan).
- **Dropout / kayıp veri:** gestasyonel-yaş 10 eksik + doğurganlık-yaşı 46 eksik + anne-eğitimi 12 eksik; SPSS eksik-değişken eleme (listwise); kayıp <%0.3, ITT/per-protocol ayrımı yok (gözlemsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig2 infleksiyon (ağırlık <3.4 kg solu, BMI ≈3.4 kg); Fig3–5 forest alt-grup OR aralıkları (makrozomi-obezite 1.65–3.19, birleşik 1.58–2.45, tüm p<0.01); Fig6 eğri-şekli (1.5–4 kg yassı, 4–6 kg dik); preterm-LBW ~%60 notu metinden.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Üst-uc (makrozomi) 3–6 yaş adipoziteyi tutarlı artırır (OR 1.46–2.35, mutlak +15.0 pp birleşik); eğri alt-ucta yassı / üst-ucta dik nonlineerdir (P<0.001). Etki 8-kovaryatlı modelde (gestasyonel-yaş + doğurganlık-yaşı + anne-eğitimi dahil) korunur; kümeleme ICC <%2.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Simetrik U göstermiyor. Alt-uc artışı yok; LBW null (fazla kilo p=0.165) veya ters-yönlü (obezite OR 0.628, birleşik 0.736) ve alt-grup/eşik-duyarlılığında sönümlenir (2.6 kg eşiğinde NS). LBW→adipozite U-okuması bu kohortta desteksiz. Maternal-yaş tek başına birleşik riski açıklamaz (univariate NS) ve makrozomi etkisini modifiye etmez (forest etkileşim NS).
- **Nedensellik etiketi (K6):** KATKILI (makrozomi-kolu, tavanlı) / KORELE-tavanlı (LBW-kolu, null/koruyucu-yönlü, gestasyonel-modifiyeli) · **Gerekçe:** zamansallık var (doğum→3-6 yaş) + doz-yanıt üst-ucta (RCS) + tutarlılık (tüm alt-gruplarda makrozomi p<0.01), ancak maternal-BKİ/GDM/glisemi/postnatal catch-up/beslenme/aktivite ölçülmedi; rezidüel konfounder açık; kesitsel sonlanım + ön-kayıtsızlık K6'yı GEREKLİ/YETERLİ'ye kapatır.
- **Ters nedensellik (K7):** uygulanabilir değil (maruziyet doğumda, sonlanım yıllar sonra; ters-yön olanaksız) ; ayrıştırıcı veri olarak gestasyonel-yaş tabakası + doğurganlık-yaşı ayarlaması kullanıldı: gestasyonel-yaş çıkarma OR'ları değiştirmez (konfounder-değil), ancak term/preterm heterojenliği LBW sinyalini sıfırlar (efekt-modifikasyonu).
- **İnsana çeviri mesafesi:** tek ülke (Jiangsu Çin) + WS/T 423-2022 kesimleri (CDC/WHO/IOTF ile birebir değil); 3–6 yaş erken-pencere (erişkin-adipoziteye genelleme yok); doğum ağırlığı ebeveyn-beyan + belge karması; maternal-BKİ/GDM yokluğu çeviriyi kısaltır.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Doğum ağırlığı 3–6 yaş kilo/BMI ve fazla kilo/obezite riskiyle nonlineer ilişkili; alt aralıkta yatık, üst aralıkta dik; LBW etkisi sınırlı ve gestasyonel-yaşa bağımlı; makrozomi normal ağırlığa göre belirgin yüksek risk taşır, etki yaş büyüdükçe azalır; prematüriteye bağlı LBW ile malnütrisyona bağlı (term) LBW ayrılmalı; catch-up büyüme ileri araştırılmalı.
- **Veriyle uyumlu mu:** evet / kısmen · **Fark nerede:** RCS + Tab3 + forest sayıları iddiayı taşır; ancak yazarların "koruyucu LBW" dili (OR 0.628/0.736) alt-grup/eşik kırılganlığına karşı fazla güçlü (Fig4a/Fig5a + A3'te sönümlenir); maternal-yaş/SES tartışması Tab1/Tab2/forest ötesine genellenemez (maternal-BKİ/GDM verisi yok).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Retrospektif + tek-nokta BMI sonlanımı (3–6 yaş kesitsel); doğum ağırlığı/kovaryatlar tarama-kayıtlarına dayanır; maternal-BKİ/GDM/glisemi, GWG, emzirme, postnatal büyüme-hızı/catch-up, beslenme/aktivite/uyku yok; tek ülke + tek kesim standardı (WS/T 423-2022); erkek/kent/kuzey/2019-yılı yüksek-prevalans tabakaları konfounder-kümesi.
- **İstatistik sorunları:** LBW hücresi küçük (475, olay 27 obezite) → güç-düşük, p sınırda (0.027/0.010) ve çoklu alt-grup testinde şişme riski; forest çoklu-karşılaştırma düzeltmesiz; RCS knot/ref (3.4 kg) araştırmacı-seçimi; ICC küçük ama p anlamlı (0.035–0.047) — kümeleme raporlandı, etkisi <%2.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Makalede beyan edilen fon/çıkar tarandı; bulguyu geçersiz kılmaz (detay tam metin Statements bölümünde).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayda dahil değil ; etki büyüklüğü tekrarda — ; iç-duyarlılık (karma-etkili + eşik + kovaryat-çıkarma) stabil, ancak eksternal 2024–26 daraltması (He-NHANES OR 2.629, Tian-risk-kümesi) bu dosyaya iddia-olarak yazılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** Ledger/defter/Z-skoru/senteze yazılmadı (kural gereği); iddia-no eşlenmedi — yalnızca ham Fig/Tab kaydı.
- **Bu çalışmanın zayıflattığı iddia(lar):** Ledger/defter/Z-skoru/senteze yazılmadı (kural gereği); simetrik-U ve maternal-yaş-sürücüsü okumalarına karşı ham aleyhte-veri (LBW-null/koruyucu + term/preterm heterojenliği + maternal-yaş-etkileşimsizliği) yukarıdaki VERİ tablosunda tutuldu.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bu turda yeni okuma önerilmedi (tek-görev kilidi); aday listesi bu dosyaya yazılmadı.
- **Açtığı veri açığı:** maternal-BKİ/GDM/glisemi + paternal-BKİ + GWG + emzirme + hızlı-infant-büyüme (catch-up) tabakalı LGA→erişkin-adipozite izlemi (Fig-düzeyi, K7-paketli) — bu dosyada açılmadı, deftere yazılmadı.
