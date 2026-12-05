# ÇALIŞMA KAYDI — VA-157 K5-null (T452 ALEHTE)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T452 ALEHTE K5):** TEK görev — aşağıdaki TEK aleyhte arama dizesi çalıştırıldı, EN İYİ 1 aleyhte birincil kaynak figür+supplement düzeyinde okundu, bu kayıt yazıldı. Lehte arama yok.
> **Aleyhte arama dizesi (2018–2026):** `mast cell (null OR "no association") obesity BMI cohort antihistamine confounded`
> **Kural K1:** Aşağıdaki "VERİ" sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Fig 1–5 + Tablo 1–3; abstracttan sayı alınmadı).
> ledger/Z/sentez YOK — iddia-defterine satır yazılmaz. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.

---

## ARAMA KÜNYESİ (T452, 2026-11-06)

- **Kapsam:** PubMed E-utilities `esearch` + `esummary` + Europe PMC REST (`resultType=lite`), PMC tam-metin; 2018–2026 penceresi.
- **S_K5-null (tek dize, birebir):** `mast cell + obesity + BMI + cohort + antihistamine` (AND-bağlı daraltma) → **count=1** (PMID 42590170 — sistemik mastositozda uyku polisomnografisi; obezite-null kohortu DEĞİL, elendi).
- **Genişletmeler (aynı gün, pencere-içi en-iyi-aleyhteyi bulmak için):** `mast cell deficient obesity diet-induced` → 9 hit (en güçlü null'lar 2015–2016: Gutierrez 2015 PMID 25955205, Chmelař 2016 PMID 27933062, Einwallner 2016 PMID 27600500 — pencere-DIŞI oldukları için seçilmedi, yalnızca bağlam); `antihistamine obesity BMI cohort` → 7 hit (2018–2026 içinde BMI-düzeltilmiş null kohort YOK: urtikarya serileri / pediatrik BMI-artış lehte yön / gebelik ilaç-kullanımı; aleyhte Fig yok); `Cpa3Cre obesity` + `antihistamine obesity FIRST_PDATE:[2018 TO 2026]` → pencere-içi doğrudan antihistamin-BMI null kohortu YOK.
- **Seçim:** Pencere-içi (2020) insan obezite kohortunda mast-hücresi–obezite yönünü TERSİNE çeviren + BMI-null içeren birincil kaynak: Goldstein vd. 2020 Cells (PMID 32575785, PMCID PMC7349306). Gerekçe: (i) 2018–2026 içinde, (ii) insan obezite kohortu (n=65 + 2 bağımsız validasyon n=33/56), (iii) Fig 1–5 + Tablo 1–3 + ekler (Tablo S1–S6, Fig S1–S5), (iv) BMI'de null + metabolik yönde ters-ilişki (konfounder-uyumlu aleyhte).
- **Tam-metin erişimi:** `PMC7349306` OKUNDU (bu tur; Abstract + §1–3 + Fig 1–5 caption + Tablo 1–3 + §Methods/Results tam-metin).

---

## KÜNYE

- **Başlık:** Higher Mast Cell Accumulation in Human Adipose Tissues Defines Clinically Favorable Obesity Sub-Phenotypes.
- **Yazarlar / yıl / dergi:** Goldstein N, Kezerle Y, Gepner Y, Haim Y, Pecht T, Gazit R, Polischuk V, Liberty IF, Kirshtein B, Shaco-Levy R, Blüher M, Rudich A / 2020 / Cells 9(6):1508
- **DOI / PMID:** 10.3390/cells9061508 / 32575785 (PMCID PMC7349306; Europe PMC/PubMed ile doğrulandı, 2026-11-06)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam-metin; Fig 1–5 + Tablo 1–3 + Results/Methods okundu)
- **Supplement okundu mu:** evet (metin-içi ek atıfları üzerinden: Tablo S1 prob ID'leri, S2 KIT-tanımı, S3 SAT-kollajen, S4 ilaç-kullanımı, S5 diyabet-süre/ilaç, S6 SAT-klinik + Fig S1–S3 MC-gen özgüllüğü, S4 SAT-fibrozis, S5 cinsiyet/yaş/T2DM/obezite-sınıfı katmanları)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T452 VA-157 K5-null aleyhte

## SINIFLANDIRMA

- **D kodu:** D4 (insan gözlemsel obezite kohortu; kesitsel + prospektif bariatrik izlem; randomizasyon yok, kontrol kolu yok, körleme yok — nedensel tasarım değil)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = yok (endojen maruziyet: VAT TPSB2+CMA1 medyan-kesimi ile MC-yüksek/düşük); insanda ölçülen aralık = aynı kohort-içi dağılım (harici doz-aralığı yok); oran = hesaplanamaz
- **İlgili katman(lar):** L-adipoz-doku inflamasyonu (VAT/SAT mast-hücresi birikimi; makrofaj/CLS/kollajen komşuluğu)
- **İlgili hipotez kartı/kartları:** H-MC (K5 mast-hücresi × obezite ekseni; karta yazılmadı, yalnızca bağ-işareti)
- **Rakip model bağlantısı:** M-OBS (obezite-inflamasyon modeli)

## TASARIM

- **Model sistemi:** insan obezite popülasyonu; Beer-Sheva ana kohort (obezite cerrahisi/kolesistektomi, BMI ≥30) + Leipzig validasyon-1/2 (obezite cerrahisi kohortları); kadın-ağırlıklı
- **n:** toplam 65 (ana) + 32 (validasyon-1) + 56 (validasyon-2); ana kohort VAT-MCdüşük n=19 / VAT-MCyüksek n=46; prospektif bariatrik alt-grup n=18 (CMA1-düşük 6 / yüksek 12); validasyon-2 12-ay izlem n=56; **biyolojik replikat** kohort-bireyi / teknik replikat qPCR-ikilisi + 2 bağımsız kohort + HepG2 2 bağımsız deney
- **Süre:** kesitsel (ameliyat-günü baz) + prospektif 6-ay (ana) ve 12-ay (validasyon-2, iki-aşamalı sleeve→RYGB) bariatrik izlem; HepG2 CM 24 saat + insülin 7 dk (100 nM)
- **Maruziyet / müdahale:** yok (gözlemsel); sonradan VAT-MC stratifikasyonu (TPSB2+CMA1 ikisi de medyan-altı = düşük, diğerleri = yüksek); in-vitro kol: VAT-MCyüksek/düşük koşullu-besiyeri (CM) ile HepG2
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** eşzamanlı zayıf-kontrol YOK (tümü BMI ≥30); karşılaştırıcı = kohort-içi MC-düşük vs MC-yüksek; HepG2'de MC-düşük CM kontrolü
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz kısmi (histoloji 2 patolog bağımsız-kör sayım: 10 ardışık ×400 alan, 100 adiposite normalize)
- **Birincil sonlanım (önceden belirlenmiş):** VAT-MC birikimine göre obezite alt-fenotipi (kesitsel kardiyometabolik profil) + bariatrik kilo-yanıtı öngörüsü
- **Ölçüm yöntemi:** VAT/SAT IHC (c-Kit, triptaz; %/100 adiposit) + TaqMan qPCR (KIT/TPSB2/CMA1, PGK1+PPIA normalizasyon, 2−ΔΔCt) + validasyon-1 mikrodizin; klinik: tartı, FPG/HbA1c/insülin (HOMA-IR/β), lipid, AP/AST/ALT/CRP, adiposit-alanı, VAT-fibrozis skoru; HepG2 p-Akt/p-GSK3 WB
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt bilgisi yok; sonlanım-kayması değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil (HepG2 CM-kolu ikincil mekanik-komparatördür; besiyeri glukozu/insülini/serumu/O2/pasaj bu kayda taşınmadı — hüküm insan Fig'lerine dayanır).

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı PMC tam-metin Results + Fig-caption + Tablo 1–3; abstracttan sayı YOK*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz BMI, ana kohort (K8-baz) | VAT-MCdüşük 40,2 ± 5,8 kg/m² (n=19) | VAT-MCyüksek 40,9 ± 6,2 kg/m² (n=46) | +0,7 | +%1,7 (ham, NS) | NS (t-test; yıldız yok) | Tablo 1 |
| Baz ağırlık | 111,7 ± 22,6 kg | 112,8 ± 24,2 kg | +1,1 | +%1,0 (NS) | NS | Tablo 1 |
| Baz yaş | 50,8 ± 13,7 yıl | 45,0 ± 14,3 yıl | −5,8 | — | NS | Tablo 1 |
| TG | 2,7 ± 1,6 mmol/L | 1,7 ± 0,8 mmol/L | −1,0 | −%37 | *p<0,05 (t) | Tablo 1 + Fig 2A |
| HOMA-β | 112,4 ± 80,6 % | 198,6 ± 177,4 % | +86,2 | +%76,7 | *p<0,05 (t; aykırı-dahil; duyarlılıkta NSleşir) | Tablo 1 + Fig 2A |
| Alkalen fosfataz | 1,8 ± 0,6 µkat/L | 1,4 ± 0,4 µkat/L | −0,4 | −%22 | *p<0,05 | Tablo 1 + Fig 2A |
| FPG | 7,7 ± 3,9 mmol/L | 6,0 ± 1,8 mmol/L | −1,7 | −%22 (ham) | Fig 2'de yön MCyüksek-lehine; tablo-yıldızı yok | Tablo 1 + Fig 2A |
| HbA1c | 49,2 ± 22,6 mmol/mol (6,8 ± 2,1 %) | 43,9 ± 13,9 mmol/mol (6,2 ± 1,3 %) | −5,3 mmol/mol | −%10,8 | tablo-yıldızı yok; katman-Fig'de T2DM'de anlamlı | Tablo 1 + Fig 2B–C |
| HOMA-IR | 5,3 ± 3,8 | 5,1 ± 3,9 | −0,2 | −%3,8 (NS) | NS | Tablo 1 |
| MC-histoloji uyumu (n=14 seri kesit) | — | %c-Kit+ vs %triptaz+ yüksek korelasyon | — | — | Spearman (Fig 1C, p anlamlı; r bu kayda taşınmadı) | Fig 1C |
| VAT-KIT vs %c-Kit+ | — | log-KIT vs %c-Kit+ | — | — | r=0,363, p=0,038 | Fig 1F-metin |
| VAT-CMA1 vs histoloji | — | CMA1 vs %c-Kit+ / %triptaz+ | — | — | ρ=0,348 p=0,044 / ρ=0,561 p=0,008 | Fig 1F-metin |
| VAT-MC vs kollajen (VAT) | — | MC-genleri vs COL1A1/COL3A1/COL6A1 pozitif | — | — | örn. KIT-COL1A1 r=0,342 p=0,007; TPSB2-COL6A1 r=0,435 p<0,001 (tam matris Tablo 2) | Tablo 2 |
| MC vs makrofaj (gen) | — | VAT-MC vs CD68/Mac2/CD11c NEGATİF; CLS NEGATİF | — | — | validasyon-1: KIT-CD68 ρ=−0,559 p=0,001 (n=32); CMA1-Mac2 ρ=−0,448 p=0,010; validasyon-2 CLS ρ=−0,294 p=0,047 (n=56) | §3.1-metin |
| Glisemi–CMA1 korelasyonu (T2DM alt-grup) | — | VAT-CMA1 vs FPG/HbA1c NEGATİF (normoglisemi/prediyabette YOK, T2DM'de VAR) | — | — | Spearman p anlamlı (Fig 3A–B; r-değeri panel-grafiğinde) | Fig 3A–B |
| Validasyon-1/2 glisemi–CMA1 | — | log-CMA1 vs HbA1c (n=32) / CMA1 vs FPG (n=56) NEGATİF | — | — | Spearman p anlamlı (Fig 3C–D) | Fig 3C–D |
| HepG2 insülin-yanıtı (CM) | VAT-MCdüşük CM (n=4) | VAT-MCyüksek CM (n=4, 2 bağımsız deney) p-GSK3 daha yüksek | — | — | *p<0,05 Mann-Whitney | Fig 4B–C |
| ★ 6-ay kilo-kaybı (baz-ağırlığa %) | VAT-MCdüşük %13,4 ± 6,5 (n=6) | VAT-MCyüksek %31,7 ± 1,6 (n=12) | +18,3 puan | 2,37 kat | p=0,002 | Fig 5A–B + §3.4-metin |
| ★ Fazla-kilo-kaybı | %30,7 ± 14,5 | %79,1 ± 5,7 | +48,4 puan | 2,58 kat | p=0,002 | Fig 5C + metin |
| ★ CMA1-yüksek vs düşük kilo-kaybı | CMA1-düşük baz | CMA1-yüksek 1,74 kat fazla kayıp | — | +%74 | p=0,016 (2 minimal-yanıtlı hariç p=0,038; BMI/cerrahi-düzeltmeli p=0,038) | Fig 5D + metin |
| ★ Fazla-kilo CMA1 | CMA1-düşük baz | CMA1-yüksek 1,9 kat fazla | — | +%90 | p=0,008 | Fig 5C + metin |

- **Dağılım ölçüsü:** mean ± SD (Tablo 1–3); Fig 4–5 mean ± SEM ← *SEM; SD'ye çeviri yapılmadı*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) giriş BMI/ağırlık/FPG/HbA1c/lipid Tablo 1'de var (yukarıda); MC-kesimi medyan-kesimdir (mutlak eşik yok, kohort-göreli)
- **Doz–yanıt (K4):** yok (tek-kesim yüksek/düşük; monoton eğri kurulamaz)
- **Zaman seyri:** ameliyat-günü kesit + 6-ay / 12-ay bariatrik izlem; etki 6. ayda kilo-farkı olarak görüldü
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar t/Spearman/Mann-Whitney verdi; havuz-SD ile d uydurulmadı)
- **Dropout / kayıp veri:** bariatrik alt-grup yalnızca bilgisi-mevcut ilk-cerrahi hastalar (n=18/65); eleme-kriteri §2.1'de; ITT/per-protocol ayrımı yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2–3 mutlak MFI/korelasyon-noktaları grafik-borcudur (p/yön taşındı, nokta-değerleri taşınmadı); ilaç-kullanımı Tablo S4'te eşit (fark yok)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz) — neden ALEYHTE

- **Ne gösteriyor:**
  - BMI-null: Aynı obezite kohortunda VAT-MC-yüksek ile VAT-MC-düşük arasında BMI (40,9 vs 40,2) ve ağırlık (112,8 vs 111,7 kg) FARKI YOKTUR (Tablo 1, NS). Yani mast-hücresi birikimi obezite-derecesini (BMI) ayırmaz — K5'in "daha fazla MC = daha fazla obezite" formu bu kohortta TUTMAZ; gözlenen sinyal BMI'den bağımsızdır (konfounder-uyumlu null).
  - Ters-yön: MC-yüksek grup metabolik olarak DAHA SAĞLIKLI + bariatriye DAHA YANITLIDIR: TG −%37 (*), AP −%22 (*), HOMA-β +%77 (*) ve Fig 2–3'te T2DM'de CMA1-FPG/HbA1c negatif korelasyonu (2 bağımsız Leipzig kohortunda tekrarlı) + HepG2'de MC-yüksek CM ile daha iyi p-GSK3 yanıtı (*) + 6-ayda 2,4–2,6 kat fazla kilo/fazla-kilo kaybı (p=0,002; CMA1 1,74 kat p=0,016, düzeltmeli p=0,038). Bu, "MC patojeniktir / antihistamin MC-blokajı obeziteyi düzeltir" beklentisinin TERSİDİR.
  - Antihistamin-kolu yokluğu: Bu birincil kaynak antihistamin test etmez; ancak 2018–2026 penceresinde antihistamin×BMI kohortunda düzeltilmiş-null Fig bulunamaması + burada MC-yüksekliğin faydalı-fenotiple gitmesi, ham antihistamin-BMI ilişkilerinin konfounder-taşıdığına dair aleyhte bağlam kurar (yorum; doğrudan antihistamin-null DEĞİL).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - BMI-null "MC obezitede etkisizdir" DEMEK DEĞİLDİR (tümü BMI ≥30 kohort-içi karşılaştırma; zayıf-kontrollü vaka-kontrol YOK; nedensellik kurulamaz).
  - Ters-ilişki "MC-yükseltmek obeziteyi düzeltir" DEMEK DEĞİLDİR (gözlemsel; fibrozis-karıştırıcısı var: MC fibrotik-alanda yoğun, Tablo 2 kollajen-pozitif; müdahale YOK).
  - Bariatrik öngörü "MC kilo-verdirir" DEMEK DEĞİLDİR (n=6 vs 12 küçük-örneklem; baz-FPG/HbA1c/TG MC-düşükte daha yüksek — baz-farkı karıştırıcısı; yazarın kendisi baz-etkisini not eder).
  - HOMA-β * bulgusu aykırı-temizlemede NSleşir (kırılgan-etki).
- **Nedensellik etiketi (K6):** KORELE (ters-yönlü) · **Gerekçe:** randomizasyon/müdahale yok; MC→metabolizma yönü kurulamaz; tekrarlı korelasyon (3 kohort + in-vitro CM) var ama nedensel-köprü (Kit-bağımsız MC-ablasyon / triptaz-blokajı / pair-fed) YOK.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ama yapılmamış; ayrıştırıcı veri yok — daha sağlıklı dokunun daha fazla MC barındırması (fibrozis/CLS-negatifliği ile birlikte) ters-yöne uyar, test edilmedi.
- **İnsana çeviri mesafesi:** yok (doğrudan insan obezite kohortu); ancak zayıf-kontrole, erkek/dişi-yaş-T2DM katmanlılığına ve küçük prospektif-n'e bağlı genellenebilirlik-sınırı var.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Yüksek AT-MC birikimi klinik olarak daha elverişli obezite alt-fenotipi tanımlar (daha düşük açlık-glukozu/HbA1c/TG/AP, daha yüksek HOMA-β) ve daha iyi bariatrik kilo-yanıtını öngörür; başlangıç hipotezinin (yüksek-MC = daha kötü fenotip) tersine, VAT-MC-yüksekliği "sağlıklı" kardiyometabolik profille gider.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** Yazar ters-yönü açıkça kabul eder ve ilaç-karıştırıcısı (Tablo S4 fark yok) + yaş/diyabet-ayarlı 2×2 ANOVA ile savunur; ancak baz-farkı ve küçük prospektif-n uyarısı metindedir — iddia nedensel dile taşınmaz.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** medyan-kesim keyfidir (TPSB2+CMA1 ikili-eşiği; KIT-tekli S2'de daha zayıf); KIT özgüllüğü tartışmalı (yazarın kendisi not eder); tüm-kohort BMI ≥30 (zayıf-karşılaştırıcı yok); histoloji alt-örneklem (n=14/30); HepG2 karaciğer-vekilidir (primer hepatosit değil); bariatrik alt-grup küçük ve seçimli (bilgisi-mevcutlar).
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi yok (çok sayıda TG/HOMA-β/AP/FPG/HbA1c/katman testi LSD ile); n=6 vs 12 prospektif güç-sınırlı; Fig 3 r-değerleri panel-grafiğinde (tabloya taşınmadı); SEM/SD karışımı (Fig 4–5 SEM).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** beyan bu kayda çekilmedi (Fig-borcu; hükmü değiştirmez).
- **Tekrarlanabilirlik (K10):** iç-tekrar VAR (Beer-Sheva + Leipzig-1 mikrodizin + Leipzig-2; 3 kohortta aynı yön); bağımsız-dış tekrar bu-kayıt-dışı (K5-tek-kayıt kuralı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (aleyhte-kayıt iddia-defterine satır yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak VERİ'deki BMI-null + ters-yön Fig-sayıları "yüksek mast-hücresi daha yüksek BMI/daha kötü metabolizma üretir" ve "MC-blokajı (antihistamin) obezitede tek-yönlü fayda verir" formlarını bu-örneklemde TUTMAZ — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (T452 tek-kayıt kuralı; pencere-dışı kanonik null'lar Gutierrez 2015 PMID 25955205 / Chmelař 2016 PMID 27933062 / Einwallner 2016 PMID 27600500 yalnızca bağlam-anıldı, Fig açılmadı)
- **Açtığı veri açığı:** 2018–2026 antihistamin×BMI kohortunda BMI-düzeltilmiş (konfounder-ayarlı) Fig/Tab null kohortu bu tek-dizede bulunamadı; zayıf-kontrollü (BMI <25) + MC-kantitatif (IHC+qPCR) + antihistamin-maruziyetli prospektif kohort açığı sürer.

---

## TEKRAR-ÜRETİM

```
E-utilities esearch (2026-11-06):
  mast cell deficient obesity diet-induced -> count=9 (25955205/27933062 dahil, pencere-dışı)
  antihistamine obesity BMI cohort -> count=7 (pencere-içi doğrudan null Fig yok)
  mast cell obesity BMI cohort antihistamine (dar AND) -> count=1 (42590170, elendi: uyku-mastositoz)
Europe PMC lite (2026-11-06):
  Cpa3Cre obesity / antihistamine BMI cohort FIRST_PDATE:[2018 TO 2026] -> pencere-içi Fig-null yok
Seçim: EXT_ID:32575785 -> PMID 32575785 / PMCID PMC7349306 / DOI 10.3390/cells9061508
PMC7349306 tam-metin (bu tur):
  Tablo 1: BMI 40.2±5.8 vs 40.9±6.2 NS; TG 2.7±1.6 vs 1.7±0.8 *; HOMA-β 112.4±80.6 vs 198.6±177.4 *; AP 1.8±0.6 vs 1.4±0.4 *
  Fig 1: KIT-%c-Kit+ r=0.363 p=0.038; CMA1-%c-Kit+ ρ=0.348 p=0.044; CMA1-%triptaz+ ρ=0.561 p=0.008
  Fig 3: T2DM'de CMA1-FPG/HbA1c negatif (3 kohort)
  Fig 4: HepG2 p-GSK3 MC-yüksek CM * (n=4/grup, Mann-Whitney)
  Fig 5: 6-ay %31.7±1.6 vs %13.4±6.5 p=0.002; fazla-kilo %79.1±5.7 vs %30.7±14.5; CMA1 1.74x p=0.016 (düzeltmeli p=0.038)
Ekler: Tablo S1-S6 + Fig S1-S5 (yön-hükmü metin+caption düzeyinde)
```

(End of file — T452 VA-157 K5-null, 2026-11-06)
