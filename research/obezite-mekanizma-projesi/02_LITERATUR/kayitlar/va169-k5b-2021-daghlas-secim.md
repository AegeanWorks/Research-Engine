# ÇALIŞMA KAYDI ŞABLONU

> Karşı-kanıt kaydı (va169-k5b): Genetik BMI-yatkınlığı vardiyaya SEÇİLİMİ artırıyor (ters-nedensellik) → kesitsel süre–BMI gradyanı maruziyet-birikimi olarak okunamaz.
> Europe PMC sorgusu (2026-11-04): TITLE_ABS:("shift work") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(selection OR "healthy worker" OR confounding) — bu kayıt sorgu-kümesinden seçildi (31 hit, 2 sayfa) ve PMID/DOI Europe PMC core-kayıt ile doğrulandı.

---

## KÜNYE
- **Başlık:** Selection into shift work is influenced by educational attainment and body mass index: a Mendelian randomization study in the UK Biobank
- **Yazarlar / yıl / dergi:** Daghlas I, Richmond RC, Lane JM, Dashti HS, Ollila HM, Schernhammer ES, Smith GD, Rutter MK, Saxena R, Vetter C / 2021 / Int J Epidemiol 50(4):1229–1240
- **DOI / PMID:** 10.1093/ije/dyab031 / PMID 33712841 (PMCID PMC8562336; Europe PMC core-kayıt ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin; Tab 1–3 + Fig 1–3 doğrulandı)
- **Supplement okundu mu:** hayır (ek zip açılmadı; tüm sayılar ana metin Tab/Fig/metinden — ekten iddia üretilmedi; S1–S4 ana-metin atıflarıyla referanslandı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va169-k5b (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** (öneri) D4 — insan genetiği (Mendelian randomizasyon; 91-SNP BMI GRS + 68-SNP eğitim GRS, UKB dışı GWAS ağırlıkları, r²<0.10 clump) → yön belirlemede güçlü. Nihai kod ana oturum kararı.
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = gözlenen aralık (BMI +1 SD ≈ 4.7 kg/m²; eğitim −1 SD ≈ 3.6 yıl, UKB çalışan örneklemi içi) ; insanda ölçülen aralık = aynı örneklem ; oran = 1 kat (gözlemsel MR; deneysel doz yok)
- **İlgili katman(lar):** L1 (popülasyon seçilimi / sağlıklı-çalışan yanlılığı)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; süre-sürücü kartına ALEHTE veri)
- **Rakip model bağlantısı:** M-OBS (gözlemsel vardiya–BMI ilişkisinde ters-seçim/karıştırma)

## TASARIM
- **Model sistemi:** insan popülasyonu; UK Biobank çalışan katılımcıları, Avrupa-atalı (European ancestry); ortanca yaş 53 [IQR 47–59], %49 erkek
- **n:** toplam 190573 (analizde 190569 Tab 2) ; grup başına: vardiyasız 159900 + bazen 13411 + sık 17258 (gece-analizinde: vardiya-ama-gecesiz 15288 + bazı-gece 8726 + sık-gece 6629) ; **biyolojik replikat** yok / teknik replikat yok (SNP-GRS maruziyet vekili)
- **Süre:** kesitsel maruziyet (başlangıç anketi 2006–2010 işe-alım) + yaşam-boyu çevrimiçi alt-örneklem (n≈118699 iş-geçmişi) ve vardiyadan-ayrılma alt-analizi
- **Maruziyet / müdahale:** genetik risk skorları (BMI GIANT 91 SNP; eğitim SSGAC 68 SNP; + alkol ADH1b, sigara CHRNA5, WHRadjBMI, T2D, CAD, LDL) → öz-bildirim sık vardiya / sık gece-vardiyası odds'u
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** "never/rarely" vardiya referans grubu; yaşam-boyu analizde hiç-vardiya-yapmamış referansı
- **Randomizasyon:** yok (gözlemsel; MR analojisi: mayozda rastgele dağılım varsayımı) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** güncel sık-vardiya statüsü (sometimes / frequent vs never-rarely) + sık-gece-vardiyası; ikincil: yaşam-boyu ≥1 vardiya-işi, vardiyayı-bırakma öyküsü
- **Ölçüm yöntemi:** tartı/boy (BMI kg/m²), anket-vardiya (9–17 dışı tanımı), genotipleme + PLINK risk-profili; horizontally-pleiotropi duyarlılıkları (IVW-RE, MR-Egger, weighted-median, MR-PRESSO, MVMR)
- **Kayıt (registry) no ve protokol uyumu:** UKB başvurusu 6818; ön-kayıt yok; anlamlılık eşiği Bonferroni-benzeri α=3.13×10⁻³ (8 maruziyet × 2 sonlanım) — iddia-değil güç-derecelendirme (K9 — sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): (uygulanamaz — insan MR)

Hücre çalışması ise (§3.4): (uygulanamaz — insan MR)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal BMI, gündüz (n=159900) | 27.08 ± 4.62 kg/m² | — | — | — | — | Tab 2 |
| Bazal BMI, bazen-vardiya (n=13411) | 27.94 ± 4.89 | gündüze fark +0.86 | +3.2% | — | — | Tab 2 |
| Bazal BMI, sık-vardiya (n=17258) | 28.14 ± 4.91 | gündüze fark +1.06 | +3.9% | — | — | Tab 2 |
| Bazal eğitim-yılı, gündüz / bazen / sık | 16.01±4.70 / 15.40±4.82 / 14.55±4.78 yıl | sık−gündüz −1.46 yıl | — | — | — | Tab 2 |
| Birey-düzeyi GRS: +BMI → bazen-vardiya | referans never-rarely | OR 1.21 | — | — | %95 GA 1.08–1.35, p=9.20×10⁻⁴ | Fig 2 + metin |
| Birey-düzeyi GRS: +BMI → sık-vardiya | referans | OR 1.25 | — | — | GA 1.14–1.38, p=7.40×10⁻⁶ | Fig 2 + metin |
| Birey-düzeyi GRS: +BMI → sık-GECE-vardiyası | referans | OR 1.44 | — | — | GA 1.23–1.68, p=4.00×10⁻⁶ | Fig 3 + metin |
| Birey-düzeyi GRS: düşük-eğitim → sık-vardiya | referans | OR 2.22 | — | — | GA 1.89–2.63, p<2×10⁻¹⁶ | Fig 2 + metin |
| Birey-düzeyi GRS: düşük-eğitim → sık-GECE | referans | OR 2.94 | — | — | GA 2.27–3.85, p<2×10⁻¹⁶ | Fig 3 + metin |
| Özet-MR IVW: +1 SD BMI (+4.7 kg/m²) → sık-vardiya | — | OR 1.30 | — | — | GA 1.14–1.47, p=5.58×10⁻⁵ | Tab 3 |
| Özet-MR IVW: −1 SD eğitim (−3.6 yıl) → sık-vardiya | — | OR 2.40 | — | — | GA 2.22–2.59, p=4.84×10⁻²⁰ | Tab 3 |
| MR-Egger BMI / eğitim | — | BMI 1.51 / eğitim 5.26 | — | — | BMI GA 1.05–2.16 p=0.03; eğitim GA 2.22–12.5 p=3.3×10⁻⁴ | Tab 3 |
| Weighted-median BMI / eğitim | — | BMI 1.34 / eğitim 2.22 | — | — | BMI GA 1.13–1.59 p=8.68×10⁻⁴; eğitim GA 1.72–2.94 p=1.01×10⁻⁹ | Tab 3 |
| Heterojenlik Q (pleiotropi-küreseli) | — | eğitim Q=76 / BMI Q=126 | — | — | eğitim p=0.13; BMI p=0.01 (outlier yok, MR-PRESSO) | Tab 3 + metin |
| Egger-kesişimi (dengesiz-pleiotropi) | — | BMI 0.00 / eğitim 0.02 | — | — | BMI p=0.37; eğitim p=0.07 (null ile uyumlu) | metin |
| MVMR (karşılıklı-ayarlı): BMI / eğitim → sık-vardiya | — | BMI 1.18 / eğitim 2.56 | — | — | BMI GA 1.08–1.31 p=1.94×10⁻³; eğitim GA 2.12–3.13 p=1.48×10⁻²³ | metin (Qstrength eğitim 2407/Fadj 15.4; BMI 4393/Fadj 28) |
| Yaşam-boyu ≥1 vardiya-işi: BMI / eğitim | — | BMI 1.17 / eğitim 1.40 | — | — | BMI GA 1.06–1.28 p=1.68×10⁻³; eğitim GA 1.20–1.64 p=2.68×10⁻⁵ | Tab S2 atfı + metin |
| Vardiyadan-ayrılma öyküsü (herhangi maruziyet) | — | tümü null | — | — | — | Fig 2–3 + Tab S3 atfı |
| Erken-uyku tercihi GRS → sık-vardiya / sık-gece | — | OR 0.99 / 0.96 | — | — | GA 0.96–1.04 p=0.79; GA 0.90–1.02 p=0.16 (aracılık YOK) | metin |

- **Dağılım ölçüsü:** ort ± SD (Tab 2); OR + %95 GA (lojistik/MR)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) sık-vardiya başlangıç-BMI farkı +1.06 kg/m² (27.08→28.14) — kesitsel gradyanın tamamı maruziyet-birikimi DEĞİL, giriş-farkı içeriyor
- **Doz–yanıt (K4):** 3 düzey (never-rarely / sometimes / frequent; gece: yok/bazı/sık) ; monotonik EVET (BMI: 1.21→1.25→1.44; eğitim: 1.32→2.22→2.94 — gece+sıklıkla BÜYÜYOR, ters-seçim doz-bağımlı) ; eğri şekli monoton-artan
- **Zaman seyri:** tek-zamanlı genetik vekil; hız YOK — etkinin birikim-hızı hakkında veri ÜRETMEZ
- **Etki büyüklüğü (standardize):** +1 SD BMI → sık-vardiya odds'unda +%30 (IVW); −1 SD eğitim → ×2.40 odds — eğitim etkisi BMI etkisinden ~4–5 kat büyük (log-ölçekte)
- **Dropout / kayıp veri:** UKB işe-alım yanıtı %5.5 (seçim-kırpılması); çevrimiçi yaşam-boyu alt-örneklem ~118699 (güç-asimetrisi: ayrılma-analizi 10 kat küçük)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2–3 nokta-tahmin + GA çubukları (tütün/alkol/T2D/CAD/LDL/WHRadjBMI tümü null — figürde sıfır-çizgisinde); Tab 1 GWAS-kaynak/SNP-sayısı (BMI GIANT 91 SNP; eğitim SSGAC 68 SNP)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Genetik BMI-yatkınlığı vardiyaya GİRİŞİ artırıyor (nedensel ok ters-yönlü): +4.7 kg/m² → sık-vardiya OR 1.30, sık-gece OR 1.44; etki gece+sıklıkla büyüyor. Eğitim-BMI MVMR'da BAĞIMSIZ (BMI 1.18, eğitim 2.56). Uyku-zamanlaması aracılık ETMİYOR (OR≈1.0).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Vardiya BMI'yı X kadar artırır" okumasıbu örneklemde KİRLETİLMİŞTİR: Tab 2'deki +1.06 kg/m² kesitsel farkın bir kısmı giriş-seçimi (MR-tahmini yönünde). Çalışma vardiyanın BMI'ya ileri-etkisini DIŞLAMIYOR (çift-yönlü MR'ın diğer kolu test edilmedi).
- **Nedensellik etiketi (K6):** KATKILI (ters-yön) · **Gerekçe:** MR + pleiotropi-duyarlılıkları tutarlı (IVW/Egger/WM/MVMR aynı yön), Egger-kesişimi null, MR-PRESSO outlier yok; ancak UKB %5.5 katılım + Avrupa-atalı kısıtı (genellenebilirlik sınırı)
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri var EVET — genetik vekil (doğuştan sabit, vardiyadan ETKİLENEMEZ) + vardiyadan-AYRILMA'da null (Tab S3) → etki giriş-seçimi, çıkış-değil
- **İnsana çeviri mesafesi:** doğrudan insan + fizyolojik aralık (E1); ancak UKB sağlıklı-gönüllü (%5.5) + 40–69 yaş + Avrupa-atalı → genç/küresel-vardiya evrenine genellenemez; mekanizma (ağırlık-damgası/SES-kanalı) ölçülmedi (cinsiyet-katkısızlığı raporlandı, P_int>0.05)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Liability to lower educational attainment and higher BMI may influence selection into shift work. This phenomenon may bias epidemiological studies of shift work performed in the UKB." + "Cross-sectional studies investigating obesity as an outcome may be at high risk for bias; estimates reflect forward+reverse causal effects; shift-worker-restricted analyses risk collider bias."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar ileri-etkiyi İNKAR etmiyor ("does not invalidate circadian-misalignment contribution; adjust for BMI/education")

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** UKB %5.5 katılım (kendi-içinde seçim/kollider-riski — yazar-beyanlı); öz-bildirim vardiya (tek-soru, sıklık-kategorisi); 40–69 yaş aralığı (genç-giriş seçilimi gözlenemez); mekanizma ölçülmedi
- **Seçim analizleri (kayıt zorunluluğu):** (i) entry-BMI: RAPORLANMIŞ — Tab 2 +1.06 kg/m² + MR-nedensel (IVW 1.30); (ii) exit-direction: RAPORLANMIŞ — vardiyadan-ayrılma TÜM maruziyetlerde null (Tab S3); (iii) tenure: YOK (süre-analizi yok — süre-sürücüye doğrudan-süre kanıtı ÜRETMEZ, yalnızca kesitsel gradyanı KİRLETİR); (iv) dropout: UKB %5.5 + çevrimiçi-alt-örneklem küçülmesi; (v) doz-bağımlı giriş: VAR (gece+sıklıkla büyüyen OR)
- **İstatistik sorunları:** BMI GRS heterojenliği Q p=0.01 (hafif pleiotropi-dışı heterojenlik; RE-IVW + Egger/WM ile karşılandı); eğitim-MR'da assortatif-çiftleşme/nüfus-tabakalanması kalıntısı dışlanamaz (40PC + merkez + Townsend duyarlılığı SONUÇSUZ-değişim — Tab S4); Egger düşük-güçlü
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH R01DK105072/R21OH011052/R01DK107859/R01DK102696 + MGH + Diabetes UK + Manchester + Fin-akademiler + MRC; CV Circadian-Light-Therapy danışma + DOE danışmanlık; MKR Novo-Nordisk/Roche fon + GSK hissesi (beyan-şeffaf)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar ___ ; etki büyüklüğü tekrarda ___ (ana oturum doldurur; aday: NMCD-2024 ters-yön MR — vardiya→BMI OR 1.246 ile ÇİFT-YÖNLÜ tablo kurulabilir)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (sentez ekibi satır eşleştirecek)
- **Bu çalışmanın zayıflattığı iddia(lar):** süre-sürücü (duration-driver): (i) kesitsel +1.06 kg/m² farkın tamamı birikim DEĞİL (giriş-seçimi OR 1.30/gece 1.44), (ii) gece-ağırlıklı gradyan ters-seçimde DAHA GÜÇLÜ (1.44>1.25) → "gece-dozu birikimi" okuması alternatif-açıklamasız savunulamaz, (iii) vardiya-kısıtlı analizlerde kollider-riski
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Vetter 2018 (UKB gece-vardiyası×genetik-T2D, PMID 29440150); Howe 2017/Smith-BMI-SES MR (seçim-mekanizması üçgenlemesi); NMCD 2024 shift→metabolik MR (çift-yön tamamlayıcı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez ekibince) — UKB-dışı kohortta giriş-BMI + tenure-katmanlı tekrar; ağırlık-damgası/iş-beceri-kanalı ölçümü
