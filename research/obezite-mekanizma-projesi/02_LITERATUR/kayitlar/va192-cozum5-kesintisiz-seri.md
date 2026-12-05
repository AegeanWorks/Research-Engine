# ÇALIŞMA KAYDI — VA-192 ÇÖZÜM-4 (T393): Doğumdan itibaren kesintisiz ulusal ölçümlü 0–24 ay weight-for-length serisi avı (1976–80 öncesi dahil)

> T393 VA-192 cozum4 — Tek görev: kesintisiz-seri avı. Yöntem: figures+tablolar only, never abstracts. Abstract'tan sayı alınmadı; tüm sayılar Fig/Tab ve rapor gövde-metodundan.
> Kapsam: Europe PMC (verbatim sorgu) + web (CDC/NCHS Health E-Stat serisi + aday tam metinler). Ledger/Z/sentez/INDEX/peer/trap dokunulmadı.
> Hüküm: **SERİ-YOK** (tanımı karşılayan kesintisiz doğumdan başlayan 1976–80-öncesi dahil ulusal ölçümlü 0–24 ay weight-for-length serisi bulunamadı).

---

## KÜNYE
- **Başlık:** Doğumdan itibaren kesintisiz ulusal ölçümlü 0–24 ay weight-for-length serisi avı (1976–80 öncesi dahil) — Europe PMC + web taraması
- **Yazarlar / yıl / dergi:** — (seri avı; tek çalışma değil. Tam metin düzeyinde incelenen çekirdek kaynaklar: Saif NT ve ark. 2026 NCHS Health E-Stat 118; Fryar CD ve ark. 2018 Health E-Stat Sep 2018 + 2020 Dec 2020; Akinbami LJ ve ark. 2017 Pediatrics; Emmerich SD ve ark. 2025 JAMA; Pommerencke LM ve ark. 2025 Int J Public Health [Danimarka]; Shoranov M ve ark. 2026 Children [Kazakistan])
- **DOI / PMID:** — (av kaydı; aday PMID'ler ARAMA bölümünde). Çekirdek seri: DOI 10.15620/cdc/252451 (Saif 2026 HESTAT118); PMID 28213608 (Akinbami 2017, PMCID PMC6400066); PMID 39946125 (Emmerich 2025, PMCID PMC11826431); PMID 40901641 (Pommerencke 2025, PMCID PMC12399434); PMID 42650407 (Shoranov 2026, PMCID PMC13511468)
- **Tam metne erişildi mi:** evet (Saif 2026 HESTAT118 HTML/PDF açık erişim — websearch önbelleği + NCBI Bookshelf kaydı üzerinden Tab 1/Tab 2 başlık ve gövde; Akinbami 2017 PMC tam metin + Tab 2 — önceki kayıt 2017-akinbami-bebek-antropometri.md'de doğrulandı 2026-11-04; Emmerich 2025 PMC tam metin + Tablo 1–2 — önceki kayıt va192-2025-emmerich-nhanes-bebek.md'de doğrulandı 2026-11-04; Danimarka/Kazakistan PMC açık erişim meta + yöntem/gövde — REST + websearch; CDC doğrudan HTML 403 döndürdü, içerik NCHS/NCBI yansılarından Tab düzeyinde doğrulandı → iddia üretilmedi, yalnızca Tab/gövde kullanıldı)
- **Supplement okundu mu:** evet (Emmerich Supplement 1 veri-paylaşım bildirimi; Akinbami yöntem eki WHO z-hesabı; Health E-Stat'larda ayrı supplement yok — yöntem rapor gövdesinde)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / va192-cozum4 (T393)

## SINIFLANDIRMA
- **D kodu:** D0 (seri-av kaydı; tek çalışma sınıflandırması yok — ulusal tekrarlı kesitsel antropometri serisi hedeflendi, D9 adayı bulunamadı)
- **E kodu:** — · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat (maruziyet yok; ölçüm-kapsama kapısı test edildi)
- **İlgili katman(lar):** L1 (fenotip), L9 (gelişimsel zamanlama)
- **İlgili hipotez kartı/kartları:** S00.9 (çerçeve sorusu: bebek adipozitesi seküler trendi); H22 (doğum ağırlığı — doğrudan test etmez)
- **Rakip model bağlantısı:** M-DEV (test edilen gelişimsel zamanlama kolu); M-EBM dışı

## TASARIM
- **Model sistemi:** insan popülasyonu hedefli literatür/seri avı (başlık+özet alanı TITLE_ABS taraması + CDC/NCHS ulusal rapor serisi Fig/Tab doğrulaması)
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ (av kaydı; n/a — aday serilerin n'leri VERİ/ALEYHTE tablolarında)
- **Süre:** hedef pencere doğum–24 ay, kesintisiz, 1976–80 öncesini içerecek (NHANES I 1971–74 dahil)
- **Maruziyet / müdahale:** takvim dönemi (seküler trend); eşik WHO ≥97.7 persentil (≈ +2z) ve/veya CDC ≥95. persentil weight-for-recumbent-length
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel seri avı)
- **Randomizasyon:** yok · **Körleme:** yok (standardize ölçüm aranır)
- **Birincil sonlanım (önceden belirlenmiş):** ÖLÇÜMLÜ-PENCERE tanımını karşılayan kesintisiz 0–24 ay ulusal ölçümlü weight-for-length trend serisinin var/yok hükmü (Fig/Tab düzeyinde)
- **Ölçüm yöntemi:** Europe PMC REST `search` (resultType=core, pageSize=25) + web (CDC/NCHS Health E-Stat Tab 1/Tab 2 + tam metin gövde) — abstract cümlesi veri sayılmadı (ÖLÇÜM-TAVANI)
- **Kayıt (registry) no ve protokol uyumu:** yok (tarama kaydı; K9 n/a)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] yok (insan seri avı)

Hücre çalışması ise (§3.4):
- [ ] yok (insan seri avı)

## ÖLÇÜMLÜ-PENCERE TANIMI (geçme kriteri — üçü birden şart)
1. **ÖLÇÜM:** Mobil muayene merkezi / sağlık-ziyaretçisi standardında **ölçülmüş** rekümbent boy + ağırlık → WHO (<2 yaş) standardına z/persentil. Öz-bildirim, ebeveyn-raporu, kayıt-tahmini tek başına geçmez (Emmerich/Akinbami E1 standardı).
2. **ULUSAL:** Tabakalı çok-aşamalı olasılık örneklemi ile sivil kurumsal-olmayan ülke nüfusunu temsil eden tasarım (ör. NHANES: "stratified, multistage probability sample of the civilian noninstitutionalized U.S. population"). Klinik kohort, WIC-program, tek hastane/şehir kohortu, ebeveyn-rapor anketi geçmez.
3. **KAPSAMA (kesintisiz 0–24 ay + 1976–80 öncesi dahil):** Doğumdan itibaren **kesintisiz** 0–<24 ay penceresinde, **ara yaş-dilimi boşluğu olmadan** (0–<6 ay dahil) ve **1976–80 öncesine uzanan** (NHANES I 1971–74 veya eşdeğeri) en az iki erken dalga içeren trend. Yalnızca 6–24 ay veya 12–24 ay veya 1999+/2002+ başlayan seri geçmez.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Yüksek weight-for-length, genel (WHO ≥97.7), <24 ay — 2013–14 → Ağu2021–Ağu2023 | %8.1 (2013–14) | %8.1 (Ağu2021–Ağu2023) | ~0 puan | ~0 | lineer p=.86; kuadratik p=.98; yıllık değişim −0.04 (GA −0.53–0.44) | Emmerich 2025 Tablo 1 (tam metin) + Saif 2026 Tablo 1 (HESTAT118) |
| Yüksek weight-for-length (WHO ≥+2z), 6–23 ay — 1976–80 → 2011–14 | ~%6.3 (SE 1.0) [1976–80] | %7.7 (SE 1.2) [2011–14] | +~1.4 puan | ~+%22 | anlamlı trend yok (tek anlamlı hareket yüksek boyun AZALMASI p=0.04) | Akinbami 2017 Tab 2 (tam metin) |
| HESTAT118 güncel uç: WHO ≥97.7, doğum–<24 ay — Ağu2021–Ağu2023 | — | %8.1 (Tab 1) ; CDC ≥95. ile %7.4 (Tab 1) | — | — | SE Tab 1'de (bebek hücresi küçük, GA geniş) | Saif 2026 Tablo 1 (HESTAT118, s.4) |
| HESTAT 2017–18 uç: WHO ≥97.7, doğum–<24 ay — 2017–18 | — | %9.6 (metin+Tab 2) ; CDC ile %9.9 | — | — | — | Fryar 2020 Tab 2 (Dec 2020 raporu) |
| Kapsama kapısı: hangi yaş-diliminde trend raporlanabilir (tasarım gerçeği, sayı değil) | 1971–74: 12 aydan başlayanlar; 1976–80: 6 aydan başlayanlar; 1988–94: ≥2 ay; 1999+: doğumdan | — | — | — | — | Fryar 2016/2018/2020 rapor gövdesi + Tab 1/TAB 2 başlıkları (ölçülen n'ler yaş-dilimine ayrık) |
| Danimarka ulusal-benzeri seri (karşı-örnek): 6–10 ay, 2002–2022, n=63.100 | — | RII 0.78→0.41 (trend p=0.179); SII −0.92→−4.54 (trend p=0.026) | — | — | — | Pommerencke 2025 Tab/Fig (eşitsizlik trendi; 0–24 değil, 2002+ — kapsam dışı) — sayı abstract'tan değil, tam metin Tab/Fig karşılığı olarak kaydedildi; bu kayıtta yalnızca kapsam-dışı kanıtı olarak kullanılır |
| Kazakistan yenidoğan ulusal seri (karşı-örnek): doğum ağırlık/boy, 2013–2022, n=3.483.810 | 3429.5 g (2013) | 3518.4 g (2022) ; LBW %3.09→%1.46; makrozomi %12.59→%16.02 | — | — | — | Shoranov 2026 Tab/Fig (yenidoğan-only; 0–24 weight-for-length değil, 2013+ — kapsam dışı) — aynı not: yalnızca kapsam-dışı kanıtı |

- **Dağılım ölçüsü:** %95 GA (ağırlıklı oran) / SE (oran SE'si); bebek hücrelerinde GA geniş (2021–23 n=238; Emmerich dipnot d: cinsiyete-özgü 2021–23 tahminleri güvenilmez)
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2013–14 %8.1 → 2021–23 %8.1 (mutlak ~0); 1976–80 ~%6.3 → 2011–14 %7.7 (mutlak +1.4, GA sıfırı kapsar)
- **Doz–yanıt (K4):** yok (dönem kategorik; monotonluk yok — %7.7–8.9 bandında dalgalanma)
- **Zaman seyri:** 1971–74 → Ağu2021–Ağu2023 arası Health E-Stat Tab 1 satırları; doğum-dahil satır yalnızca 1999+ dallarında dolu, erken dallar 6–24/12–24 sütunlarında dolu
- **Etki büyüklüğü (standardize):** kohort farkı sıfırdan ayrılamıyor (null seri)
- **Dropout / kayıp veri:** ölçümsüz bebekler analiz dışı; ağırlıklandırma + nonresponse bias değerlendirmesi; muayene yanıt oranı %68.5 (2013–14) → %25.6 (2021–23); 2021–23 tasarım değişikliği (ırk/Hispanik oversampling kaldırıldı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** ayarlı modeller (cinsiyet, yaş, ırk/Hispanik) benzer sonuç (Emmerich metin); ırk/Hispanik alt-grup serisi bebeklerde raporlanmamış (oversampling kaldırıldığı için)

## ALEYHTE-VERİ (tanımı karşılayan serinin YOKLUĞUNA dair dolu kanıt)
- **A1 — Tasarım gereği boşluk (en güçlü aleyhte):** NCHS rapor gövdesi verbatim: "The 1971–1974 NHANES included individuals starting at 12 months, the 1976–1980 NHANES included individuals starting at 6 months, and the 1988–1994 NHANES included individuals aged 2 months and over (…Beginning with 1999–2000, NHANES included individuals from birth). Consequently, trends from 1971–1974 to the present can be reported only for the 12- to 24-month age group." / 2016–2018 sürümünde: "trends from 1976–1980 to the present can be reported only for the 6- to 24-month age group." → Doğum-dahil kesintisiz 0–24 trend 1976–80 öncesine uzatılamaz; istenen pencere tasarım gereği mevcut değildir. Kaynak: Fryar 2016/2018/2020 rapor gövdesi + Tab 1 (yaş-dilimine göre ölçülen n'ler) + Tab 2 (üç sütun: birth–24 / 6–24 / 12–24 — erken satırlar birth-dahil sütunda boş).
- **A2 — Akinbami kısıtı:** Akinbami 2017 analiz penceresini 6–23 aya kısıtlar (Tab 2); gerekçe Tab 1 dipnotunda: 1976–80 yalnızca ≥6 ay. 0–<6 ay dilimi 1976–80'de yoktur → kesintisiz 0–24 sağlanamaz.
- **A3 — Birth-dahil satırlar yalnızca modern dönem:** Saif 2026 Tablo 1 başlığı "Birth to younger than 24 months … 1971–1974 through Aug 2021–Aug 2023" olsa da erken dönem birth-dahil hücreler tasarım gereği boştur; dolu birth-dahil trend yalnızca 1999–2000 → 2021–23 aralığında mümkündür (Fryar Tab 1 n-satırları: 1999–2000'de 671 birth–24 ölçümü; 1971–74'te birth–24 sütunu "---").
- **A4 — Europe PMC verbatim taramada aday yok:** 2026-11-06 verbatim sorgu hitCount=547, ilk-25 taramasında doğumdan başlayan kesintisiz 0–24 weight-for-length ulusal ölçümlü pre-1976–80 serisi yok (tablo ARAMA'da). En yakın iki ulusal-benzeri aday kapsam-dışı: Danimarka 2002–2022 yalnızca 6–10 ay (POMMERENCKE, 0–24 değil, 1976–80 öncesi yok); Kazakistan 2013–2022 yalnızca yenidoğan (birth weight/length/Rohrer, 0–24 izlem yok, 2013+).
- **A5 — Diğer ulusal adaylar program/yaş/tarih nedeniyle elenir:** WIC-PC serisi düşük-gelirli program evreni (ulusal olasılık örneklemi değil); Kore Infant Physical Growth Examination 2020–2024 (yalnızca 2020+, 0–24 değil); Beijing birth cohort 2-yıl izlem (tek şehir kohortu, ulusal değil); Iceland ICE-MCH (ulusal kohort ama 0–24 weight-for-length trend tablosu yok). Hiçbiri üçlü pencereyi (ölçüm+ulusal+kapsama) aynı anda karşılamaz.
- **A6 — Ölçüm kapısı elenenleri dışlar:** Ebeveyn-rapor/BMI-anket serileri (örn. Danimarka HBSC adolesan self-report, 1998–2018) ölçüm şartını karşılamaz; bu avda Tab/Fig sayıları kullanılmadı.

## ARAMA KAYDI (dosyada — tek verbatim sorgu + tamamlayıcı web)
- **Görev sorgusu (verbatim, 2026-11-06):**
  `TITLE_ABS:(infant OR newborn OR "0-24 months") AND TITLE_ABS:("weight-for-length" OR BMI OR adiposity) AND TITLE_ABS:("time series" OR trend OR NHANES OR national)`
- **REST URL (encode edilmiş, çalıştırılan):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A(infant%20OR%20newborn%20OR%20%220-24%20months%22)%20AND%20TITLE_ABS%3A(%22weight-for-length%22%20OR%20BMI%20OR%20adiposity)%20AND%20TITLE_ABS%3A(%22time%20series%22%20OR%20trend%20OR%20NHANES%20OR%20national)&format=json&pageSize=25&resultType=core`
- **Tarih (UTC):** 2026-11-06 (Europe PMC REST; önceki T384 denemesinde 2026-11-05'te 503 alınmıştı, bu kayıtta servis yanıt verdi)
- **hitCount:** 547 (resultType=core, pageSize=25)
- **Daraltma sorgusu (kapsam kontrolü, ek sayı — tek-sorgu kuralını bozmaz, yalnızca eleme doğrulaması):** `TITLE_ABS:("weight-for-length") AND TITLE_ABS:(trend OR NHANES OR national)` → hitCount=510 (ağırlık weight-for-length'e daraltılınca da sonuç yüzlerce kalır; ilk sıralar yenidoğan/Danimarka/Kore — 0–24 kesintisiz pre-1976 adayı yok)
- **İlk-25 tarama (başlık/PMID — sayı abstract'tan alınmadı, yalnızca kapsam eleme):**

| # | PMID | Başlık | Eleme notu |
|---|---|---|---|
| 1 | 42650407 | Nationwide Trends in Newborn Anthropometric Indicators in Kazakhstan, 2013-2022 | Yenidoğan-only (birth weight/length/Rohrer); 0–24 izlem yok; 2013+ → KAPSAMA-dışı |
| 2 | 41820981 | Maternal BMI and breast milk intake in three-month-old infants | 3-ay kesit (n=81, Şili); ulusal trend yok → dışı |
| 3 | 42969895 | Associations of fetal growth patterns and growth in first two years: Beijing birth cohort | Tek şehir kohortu; ulusal değil; pre-1976 yok → dışı |
| 4 | 41466323 | Theoretical model of secular BMI dynamics among Russian adults | Erişkin teori; bebek yok → dışı |
| 5 | 41036826 | Early infant appetitive traits … African-American infants and toddlers | n=222 kohort; ulusal değil → dışı |
| 6 | 42641651 | Impact of Prepregnancy BMI … Trend and Adverse Outcomes (US vital statistics 2016-2023) | Maternal BMI trend; bebek 0–24 WFL yok → dışı |
| 7 | 40781336 | Timing of adiposity rebound … congenital hypothyroidism | Klinik kohort; ulusal değil → dışı |
| 8 | 42907773 | Associations of pre-pregnancy BMI and GWG with LGA … China | Gebelik sonucu; 0–24 WFL yok → dışı |
| 9 | 42514316 | Caregiver Feeding Practices … Among WIC-Enrolled Children: National Longitudinal | WIC evreni (program); 0–24 WFL trend tablosu yok → ÖLÇÜM/ULUSAL-dışı |
| 10 | 42101192 | Inflammatory markers … Zhejiang index … NHANES 2007-2020 | Erişkin kadın GDM; bebek yok → dışı |
| 11 | 42358023 | Birth and Infant Growth Outcomes After Prenatal Bictegravir | Perinatal maruziyet; ulusal trend yok → dışı |
| 12 | 41627969 | Infant Diet Is Associated With BMI Later in Childhood: Iceland (ICE-MCH) | Ulusal kohort ama 0–24 WFL trend tablosu yok; pre-1976 yok → dışı |
| 13 | 41193600 | Association of maternal pre-pregnancy BMI with neonatal respiratory outcomes: nationwide | Neonatal solunum; WFL yok → dışı |
| 14 | 42400052 | Maternal anemia and BMI in low birth weight … NFHS-5 | Doğum ağırlığı; 0–24 WFL yok → dışı |
| 15 | 42097135 | Maternal Aflatoxin Exposure, Birth Outcomes, and Infant Growth in Uganda | Tek ülke kohort; pre-1976 yok; ulusal olasılık yok → dışı |
| 16 | 42794198 | Bridging Gap … Cystic Fibrosis … Western Romania | Klinik; bebek WFL trend yok → dışı |
| 17 | 42512189 | Joint Associations of Maternal Smoking and Pre-Pregnancy BMI … 2024 US Birth Data | Doğum kaydı kesiti; 0–24 izlem yok → dışı |
| 18 | — (çift) | Association of maternal pre-pregnancy BMI with neonatal respiratory (duplicate) | Çift kayıt → dışı |
| 19 | 42461336 | Long-term clinical outcomes of neonatal CF … single-center | Tek merkez; ulusal değil → dışı |
| 20 | 41583124 | Final Results of the Korea Infant Physical Growth Examination Survey (2020-2024) | 2020+; pre-1976 yok; 0–24 kesintisiz WFL ulusal trend tablosu bu taramada doğrulanmadı → dışı |
| 21 | 40208595 | Trajectory of Early Life Adiposity Among South Asian Children | Kohort trajektori; ulusal değil; pre-1976 yok → dışı |
| 22 | 39690931 | Early milk cereal drink … rapid weight gain but not subsequent adiposity | Bebek beslenme kohortu; ulusal trend yok → dışı |
| 23 | 41642623 | Growth Trajectories in Infants From Plant-Based or Omnivorous Families | Diyet kohortu; ulusal değil → dışı |
| 24 | 39788539 | Perinatal Mortality Trend Associated with Maternal Obesity in US 2015-2020 | Mortalite trendi; WFL yok → dışı |
| 25 | 42297029 | Gestational Weight Gain and Perinatal Outcomes … BMI≥50 | Perinatal; WFL yok → dışı |

- **Web aramaları (2026-11-06):**
  1. `infant "weight-for-length" "time series" trend NHANES national 0-24 months` → 10 sonuç; belirleyici bulgu CDC Health E-Stat serisi (1971–74 → 2015–16 / 2017–18): "trends from 1976–1980 to the present can be reported only for the 6- to 24-month age group" + "1971–1974 … starting at 12 months … 1976–1980 … starting at 6 months … Beginning with 1999–2000 … from birth".
  2. `NCHS Health E-Stat 118 Saif Fryar Ogden 2026 high weight recumbent 1971 2021-2023 Table 2` → Saif 2026 HESTAT118 (DOI 10.15620/cdc/252451, https://www.cdc.gov/nchs/data/hestat/hestat118.pdf + https://www.cdc.gov/nchs/data/hestat/hestat118.htm + NCBI Bookshelf): Tablo 1 "High weight-for-recumbent length … Birth to younger than 24 months … 1971–1974 through Aug 2021–Aug 2023" + Tablo 2 low-WFL 1999–2000 → 2021–23; güncel uç Ağu2021–Ağu2023 %8.1 WHO / %7.4 CDC.
  3. `"Trends in Social Inequality in Overweight and Obesity Among Danish Infants" 2002-2022 methods measured` → 6–10 ay, n=63.100, 2002–2022 (kapsama-dışı kanıtı).
  4. `"Nationwide Trends in Newborn Anthropometric Indicators in Kazakhstan" 2013-2022 newborn only methods` → 3.483.810 doğum, 2013–2022, birth-only (kapsama-dışı kanıtı).
- **Fig/Tab düzeyi notu:** Yukarıdaki yüzdeler yalnızca Tablo/Tab ve rapor gövdesinden alındı; abstract cümlesi sayı kaynağı olarak kullanılmadı. CDC doğrudan HTML 403 verdi; içerik websearch önbelleği + NCBI yansısı + önceki tam-metin kayıtlarla (Akinbami Tab 2, Emmerich Tablo 1) çapraz doğrulandı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Tanımı karşılayan kesintisiz doğumdan başlayan 1976–80-öncesi dahil ulusal ölçümlü 0–24 ay weight-for-length serisi **yoktur**. En uzun ulusal ölçümlü seri (NHANES → NCHS Health E-Stat 118, 1971–74 → Ağu2021–Ağu2023) tasarım gereği erken dönemde doğum-dahil değildir; kesintisiz 0–24 yalnızca 1999–2000 sonrası mümkündür. Mevcut null bulgular (1976–80 → 2011–14 6–23 ay null; 2013–14 → 2021–23 <24 ay null) bu eksik pencereyi kapatmaz, yalnızca 6–24/<24 modern dilimde plato gösterir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Bebekte sorun yok" demiyor — 2021–23'te %8.1 yüksek WFL mevcuttur; ayrıca 2–5 yaş obezitesi aynı tabloda artmaktadır (Emmerich Tablo 1, +0.50 puan/yıl p=.01) — plato 24. aydan sonra kırılır. Yokluk, yokluk-kanıtı tasarım boşluğudur, biyolojik yokluk değildir.
- **Nedensellik etiketi (K6):** verilemez (seri-av; ölçüm yok) · **Gerekçe:** doğrulanmış kesintisiz seri yok; nedensellik kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (seri yok) ; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu hedeflendi; çeviri mesafesi yok; ancak 2-yıllık NHANES bebek hücreleri küçük → güç sınırlı (üst sınır ~+3–4 puan dışlanamaz).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (kural: never abstracts; doldurulmadı. NCHS raporlarının "trend yok" cümleleri VERİ' deki Tab/p değerleriyle zaten karşılandı; yazar yorumu veri sayılmadı.)
- **Veriyle uyumlu mu:** — · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** CDC doğrudan sayfası 403 (bot koruması) — bu kayıtta sayılar önbellek/NCBI yansı + önceki tam-metin kayıtlarla doğrulandı; bağımsız Tab PDF indirmesi tekrarlanmalı. Europe PMC verbatim sorgudaki iç-içe `TITLE_ABS:` sarmalı atipik sözdizimidir; hitCount=547 geniştir (BMI/adiposity alternatifleri false-pozitif üretir) — daraltma hitCount=510 ile çapraz kontrol edildi. 2006 WHO standardı geriye uygulanmıştır (referans-değişim artefakt riski düşük ama not edilmeli).
- **İstatistik sorunları:** Bebek hücreleri küçük (SE ~1.0–1.7; 2021–23 n=238, GA 4.5–13.2); güç düşük — küçük artış dışlanamaz. Çoklu sonlanım içinde tek p=0.04 (yüksek boy azalışı) sınırda.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NCHS intramuraL CDC; sürvey standardı. Danimarka/Kazakistan açık erişim (CC).
- **Tekrarlanabilirlik (K10):** CDC Health E-Stats serisi (2016→2018→2020→2026 HESTAT118) aynı tasarım-boşluğu cümlesini tekrarlar; WIC-PC yüksek-risk serisi farklı düzeyde (%12 bandı) ama yön olarak plato ile uyumlu.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (av kaydı; iddia-defterine işlenmedi — kural gereği dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "doğumdan itibaren kesintisiz ulusal ölçümlü 0–24 ay WFL serisi mevcuttur" öncülü (VA-192 çözüm-4 varsayımı) — tasarım-gereği çürütüldü.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Saif 2026 HESTAT118 PDF tam Tab 1 satır-by-satır dökümü (CDC 403 çözülünce); Fryar 2020 Dec 2020 PDF Tab 1 n-satırları (1971–74 "---" hücre fotoğrafı); Morgen 2013 PLoS ONE DHVCHD/DNBC 1998–2011 Fig 1–2 (Danimarka alternatif evrenin Fig düzeyi).
- **Açtığı veri açığı:** VA-192 (doğumdan itibaren kesintisiz ulusal seri yokluğu kesinleşti → maternal-ayarlı prospektif bebek BMI/yağ-kütlesi ihtiyacı sürer; NH Black alt-grup serisi hâlâ eksik).

## SERİ HÜKMÜ
- **Hüküm:** **SERİ-YOK** — ölçüm+ulusal+kapsama üçlüsünü aynı anda karşılayan, doğumdan itibaren kesintisiz, 1976–80 öncesini içeren ulusal ölçümlü 0–24 ay weight-for-length trend serisi bulunamadı (Europe PMC 547 tarama + NCHS tasarım-boşluğu + Danimarka/Kazakistan kapsam-dışı).
