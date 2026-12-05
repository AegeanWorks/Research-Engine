# ÇALIŞMA KAYDI — va160-h2ra-ppi-v1 (T466 VA-160-revival: H2RA-vs-PPI / H2RA-vs-H1RA kilo avı → YENİ-YOK)

> **Bu kayıt tek-görevlik bir uygunluk avıdır (H2RA-vs-PPI veya H2RA-vs-H1RA × kilo/BMI-sonlanımı, karşılaştırmalı-tasarım + Fig/Tab-no, 2010–2026).**
> **Kural K1 gereği:** VERİ'deki sayılar yalnızca Europe PMC REST hitCount / EXT_ID-doğrulama / tam-metin XML keyword-sayımı ve Fig/Tab/gövde-metninden gelir; abstract cümlesi VERİ değildir, iddia üretmez.
> **Abstract yasak:** aşağıda abstracttan efficacy-sayısı VERİ'ye alınmadı; abstract yalnızca eleme-gerekçesi (sonlanım = kilo-değil / kol = H2RA-değil) için başlık-düzeyinde kullanıldı → **kayıt TASLAK, iddia üretmez (D4/E3 tavanı).**
> Şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı. Ledger / iddia-defteri / sentez YOK; chunk / INDEX / peer / trap dosyasına DOKUNULMADI.

---

## KÜNYE
- **Başlık:** Yetişkin H2RA-vs-PPI (veya H2RA-vs-H1RA) karşılaştırmasında kilo/BMI-sonlanımlı BİRincil kaynak var mı? (Europe PMC 2010–2026, Fig-düzeyi avı)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (aday PMID'ler VERİ tablosunda; YASAK-17 dışı YENİ uygun kayıt 0; kritik EXT_ID'ler Europe PMC ile doğrulandı, geri-çekme bayrağı YOK)
- **Tam metne erişildi mi:** kısmen (2 tam-metin XML açıldı: PMC11730594 + PMC12258370 keyword-sayımı; 2 PMC 500 verdi: PMC4706510 + PMC11615133; Fig/Tab kilo-hükmü kurulmadı) → **kayıt TASLAK, iddia üretmez**
- **Supplement okundu mu:** uygulanmaz (uygun kayıt yok; aday suppl durumu core'dan: 40659386 hasSuppl=Y ancak kilo-kolu yok, 39805983 hasSuppl=N)
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T466 VA-160-revival

## SINIFLANDIRMA
- **D kodu:** D4 (tarama-tavanı — Fig/Tab yeniden-digitize edilmedi; tüm hükümler başlık/özet + 2 XML keyword + REST damgası düzeyinde, iddia üretmez)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** L1 (vücut ağırlığı/BMI enerji-akışı sonlanımı, hedef) + L7 (GERD/asit-baskılama GI bağlamı) + L8 (ksenobiyotik/ilaç düğümü: H2RA vs PPI/H1RA)
- **İlgili hipotez kartı/kartları:** H02 (histamin/H2, T243) — VA-160 hattı
- **Rakip model bağlantısı:** M-MB (mikrobiyota/asit-baskılama aracılığı) + M-EBM (alım/harcama zemini) — nedensellik için değil, karıştırıcı ekseni olarak

## TASARIM (arama protokolü)
- **Model sistemi:** insan literatürü; Europe PMC REST (`resultType=core`) + `fullTextXML` keyword-sayımı; damga tarihi 2026-11-07
- **n:** serbest-metin 136 + 450 isabet (gürültülü); TITLE_ABS-üçlü 44 isabet; TITLE_ABS-H2RA-kilo 17 isabet; TITLE_ABS-H1-H2-kilo 2 + 5 + 1 isabet; TITLE_ABS-PPI-kilo-değişimi 29 isabet; aday-detay 9 EXT_ID; fullTextXML 4 deneme (2 başarılı + 2 HTTP-500)
- **Süre:** tek-günlük kesit (2026-11-07)
- **Maruziyet / müdahale:** görev-dizesi (aynen, değiştirilmeden):
  1. `H2RA PPI weight BMI comparison cohort`
  2. `famotidine proton pump inhibitor body weight`
  3. Tamamlayıcı TITLE_ABS (daraltma, aynen):
  `TITLE_ABS:(famotidine OR cimetidine OR H2RA OR histamine-2) AND TITLE_ABS:(PPI OR proton pump) AND TITLE_ABS:(weight OR BMI OR obesity)`
  `TITLE_ABS:(H2RA) AND TITLE_ABS:(weight OR BMI)`
  `TITLE_ABS:(famotidine OR cimetidine OR H2RA) AND TITLE_ABS:(antihistamine OR H1) AND TITLE_ABS:(weight OR BMI OR obesity)`
  `TITLE_ABS:(loratadine OR cetirizine OR fexofenadine) AND TITLE_ABS:(famotidine OR cimetidine OR ranitidine) AND TITLE_ABS:(weight OR BMI OR obesity)`
  `TITLE_ABS:(PPI OR proton pump) AND TITLE_ABS:(weight gain OR weight change OR BMI change) AND TITLE_ABS:(cohort OR prospective)`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** YASAK-PMID kontrolü (aşağıda 17 PMID; VA-160/T243 çıpaları) + Europe PMC `EXT_ID` doğrulama (her kritik aday hitCount=1, geri-çekme bayrağı YOK) + başlık-özet üç-kavram eşleşme kontrolü + 2 fullTextXML keyword-doğrulaması
- **Randomizasyon:** uygulanmaz (arama kaydı) · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden, T466): (a) karşılaştırmalı-tasarım H2RA-vs-PPI **veya** H2RA-vs-H1RA (H2RA-kolu şart; PPI/H1RA-kolu şart; tek-kollu / birleşik-maruziyet sayılmaz), (b) kilo/BMI-sonlanımı = **outcome** (baz-kovaryat / eşleştirme-değişkeni sayılmaz), (c) Fig/Tab-no (sayı Fig/Tab/gövde-metninden), (d) 2010–2026, (e) yetişkin hedef (pediatrik not-olarak ayrı), (f) YASAK-17 dışı YENİ, (g) abstract yasak (tam-metin Fig/Tab şart)
- **Ölçüm yöntemi:** başlık-özet taraması + aday-özet outcome/kol kontrolü + 2 PMC fullTextXML keyword-sayımı (`weight/BMI/body mass/obes`); Fig açılmadı (figür-düzeyi hüküm YOK → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** (K9) uygulanmaz (arama kaydı)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar yalnızca REST hitCount / EXT_ID / XML keyword-sayımı; yorum yok*

| Sonlanım | Kontrol / payda | Müdahale / bulgu | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Serbest-metin-1 | — | `H2RA PPI weight BMI comparison cohort` → **hitCount 136** (2026-11-07, core, FIRST_PDATE 2010–2026) — ilk-25 başlıkta kilo-outcome'lu H2RA-vs-PPI YOK (mortalite/GIB/renal/kemik-ağırlıklı gürültü) | — | — | — | Europe PMC REST (hitCount=136) |
| Serbest-metin-2 | — | `famotidine proton pump inhibitor body weight` → **hitCount 450** (aynı tarih/core) — ilk-25 başlıkta kilo-outcome'lu H2RA-vs-PPI YOK | — | — | — | Europe PMC REST (hitCount=450) |
| TITLE_ABS-üçlü (H2RA×PPI×kilo) | — | `TITLE_ABS:(famotidine OR cimetidine OR H2RA OR histamine-2) AND TITLE_ABS:(PPI OR proton pump) AND TITLE_ABS:(weight OR BMI OR obesity)` → **hitCount 44** — gerçek kilo-outcome'lu 2 kayıt (aşağıda), ikisi de pediatrik + YASAKLI | — | — | — | Europe PMC REST (hitCount=44) |
| TITLE_ABS-H2RA-kilo | — | `TITLE_ABS:(H2RA) AND TITLE_ABS:(weight OR BMI)` → **hitCount 17** — aynı 2 gerçek isabet (Bridgman 40696806 + Stark 30377188); geri-kalan kırık/kemik/derleme | — | — | — | Europe PMC REST (hitCount=17) |
| TITLE_ABS-H1-H2-kilo | — | `TITLE_ABS:(famotidine OR cimetidine OR H2RA) AND TITLE_ABS:(antihistamine OR H1) AND TITLE_ABS:(weight OR BMI OR obesity)` → **hitCount 2** — ikisi de H2RA-vs-H1RA kilo-karşılaştırması DEĞİL (metabolik-enerji-mekanik + domuz-akciğer-perfüzyon) | — | — | — | Europe PMC REST (hitCount=2) |
| TITLE_ABS-H1-spesifik | — | `TITLE_ABS:(loratadine OR cetirizine OR fexofenadine) AND TITLE_ABS:(famotidine OR cimetidine OR ranitidine) AND TITLE_ABS:(weight OR BMI OR obesity)` → **hitCount 5** — H2RA-vs-H1RA kilo-kohortu 0 (H1-H2-reseptör-enerji + olgu + premedikasyon + G-CSF-kemik-ağrısı + ürtiker-GERD) | — | — | — | Europe PMC REST (hitCount=5) |
| TITLE_ABS-antihistamin-kilo | — | `TITLE_ABS:(antihistamine) AND TITLE_ABS:(weight gain OR BMI) AND TITLE_ABS:(famotidine OR cimetidine OR H2RA)` → **hitCount 1** — domuz-akciğer, kilo-kohortu DEĞİL | — | — | — | Europe PMC REST (hitCount=1) |
| TITLE_ABS-PPI-kilo-değişimi | — | `TITLE_ABS:(PPI OR proton pump) AND TITLE_ABS:(weight gain OR weight change OR BMI change) AND TITLE_ABS:(cohort OR prospective)` → **hitCount 29** — tek asit-baskılama isabeti ZES 26164604 (aşağıda; H2RA-kolu YOK) | — | — | — | Europe PMC REST (hitCount=29) |
| Uygun YENİ H2RA-vs-PPI kilo-kaydı (yetişkin, outcome=kilo/BMI, Fig/Tab, YASAK-dışı) | beklenen ≥1 | **0 (sıfır)** | — | — | — | bu kayıt (tarama) |
| Uygun YENİ H2RA-vs-H1RA kilo-kaydı | beklenen ≥1 | **0 (sıfır)** | — | — | — | bu kayıt (tarama) |

### Aday-eleme tablosu (en yakınlar; abstract-sayısı VERİ'ye alınmadı, yalnızca eleme-gerekçesi)

| # | Aday (PMID / PMCID) | Tasarım (özet + 2 XML) | Neden ELENDİ (kriter-harf) |
|---|---|---|---|
| A1 | 39805983 / PMC11730594 — Miedziaszczyk 2025 Sci Rep, omeprazol-vs-famotidin böbrek-nakli RKÇ (n=24, 12+12) | Randomize H2RA-vs-PPI (şart-a TUTAR) | (b) ELENDİ: kilo/BMI **outcome DEĞİL** — fullTextXML: `weight:1, BMI:2, body mass:1` yalnızca kayıt-günü baz-kovaryat ("age, gender, weight, height, BMI… collected") + Tablo-1 baz-karşılaştırma ("no significant differences in BMI"); kilo-değişim Fig/Tab YOK. Primer: takrolimus + GFR. |
| A2 | 40659386 / PMC12258370 — Chen 2025 BMJ Open Gastroenterol, PPI-vs-H2RA TriNetX 1:1 PSM (n=126155 eşleşmiş) | Retrospektif H2RA-vs-PPI head-to-head (şart-a TUTAR) | (b) ELENDİ: kilo/BMI **outcome DEĞİL** — fullTextXML: `weight:0, BMI:7` yalnızca eşleştirme-değişkeni + Tablo-1 baz ("BMI 28.98±7.00" + "average BMI 29"); outcome renal/kemik/IDA (eGFR, CKD, osteoporoz, kırık, IDA). Kilo-değişim Fig/Tab YOK. |
| A3 | 26164604 / PMC4706510 — Riff 2016 Pancreas, ZES'te asit-baskılama-sonrası kilo (n=60; PPI-kontrollü 30 + cerrahi 20) | Retrospektif kohort, kilo-outcome VAR (şart-b kısmen) | (a) ELENDİ: **H2RA-kolu YOK** — "Acid control was achieved with appropriate-dose PPI therapy" + cerrahi-kol; H2RA-vs-PPI karşılaştırması YOK. Ayrıca nadir-hastalık (gastrinoma + diyare/kilo-kaybı) + erişim 500 (Fig-doğrulamasız). |
| A4 | 41530505 / PMC12872683 — Xiong 2026 Aging Clin Exp Res, PPI-kas-kütlesi NHANES (n=18629, DXA) | Kesitsel, kas-kütlesi-outcome | (a)+(b) ELENDİ: **H2RA-kolu YOK** (PPI-vs-non-user; OR 1.64 abstractta, VERİ'ye alınmadı) + outcome kas-kütlesi (kilo/BMI-değil). |
| A5 | 35664030 / PMC9165339 — Amjad 2022 Prz Gastroenterol, COVID H2RA-vs-PPI ev-ilacı (39 H2RA + 86 PPI, N=396) | Retrospektif H2RA-vs-PPI head-to-head yetişkin (şart-a TUTAR) | (b) ELENDİ: kilo/BMI **outcome DEĞİL** — primer mortalite + sekonder readmisyon/YBÜ/ARDS; obezite %44.4 **baz-komorbidite**. Kilo-değişim Fig/Tab YOK. |
| A6 | 39465618 / PMC11615133 — Liu 2024 JPGN, KF'li bebeklerde asit-bloker + büyüme (n=145, %56 ABT) | Prospektif kohort, büyüme-outcome | (a)+(e) ELENDİ: **birleşik-maruziyet** (H2RA **veya** PPI vs non-user; "H2RA was commonly prescribed in infancy before transitioning to PPI") — head-to-head YOK + pediatrik-KF (pankreas-yetmezliği) + sonuç null ("Growth improvements were not significantly greater"). Fig-doğrulamasız (PMC 500). |
| A7 | 30377188 — Stark 2019 Gut, erken-çocukluk asit-süpresyon + obezite (n=333353; %11.8 H2RA, %3.3 PPI) | Kohort, H2RA + PPI ayrı-kollar + obezite-outcome (şart-a/b başlıkta TUTAR-görünümlü) | (c)+(e)+(f) ELENDİ: **YASAKLI** (T243-çıpa) + **pediatrik** (ilk-2-yaş maruziyet → çocukluk-obezitesi; T466 yetişkin-hedefi dışı) + kapalı-erişim (`inPMC=N`, Fig-doğrulamasız → TASLAK). Head-to-head H2RA-vs-PPI tahmini YOK (her-ilaç-vs-maruziyetsiz). |
| A8 | 40696806 / PMC12599587 — Bridgman 2025 Acta Paediatr, infant-ASM + C.diff + 5-yaş BMI-z (n=1025, %4 H2RA) | Kohort + medyasyon, BMI-z-outcome + Fig/Tab (şart-a/b kısmen) | (e)+(f) ELENDİ: **YASAKLI** (T243-çıpa, va160-k5c-tavanda sayısal) + **infant** (3/6/12-ay ASM → 5-yaş BMI-z; T466 yetişkin-hedefi dışı). Yetişkin H2RA-vs-PPI emülasyonu DEĞİL. |
| A9 | 42027967 / PMC13100435 — Hsieh 2026 Ther Adv, anti-PUD-ilaçları + hiperlipidemi (Taiwan NHIRD) | Kohort, H2RA + PPI ayrı-kollar | (b) ELENDİ: outcome hiperlipidemi (kilo/BMI-değil). |
| A10 | 39761829 / PMC12264346 — Leary 2025 Chest, famotidin-PAH RKÇ (n=80, 24-hf) | Plasebo-kontrollü famotidin RKÇ (H2RA-kolu VAR) | (a)+(b) ELENDİ: **PPI-kolu YOK** + primer 6MWD (kilo-outcome YOK). |

- **Dağılım ölçüsü:** uygulanmaz (uygun kayıt yok; A1/A2 baz-SD'leri VERİ'ye alınmadı — outcome-değil)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) uygun H2RA-vs-PPI kilo-K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Aday-tekil K8'ler outcome-olmadığından üçlü-kritere girmez (A1 kayıt-günü ağırlık/boy/BMI + Tablo-1; A2 eşleştirilmiş BMI 28.98±7.00 + Tablo-1).
- **Doz–yanıt (K4):** uygulanmaz (uygun kayıt yok)
- **Zaman seyri:** uygun kayıtta değerlendirilemez; A3'te 6/12/18/24-ay PPI-kilo-artışı abstractta ancak H2RA-kolsuz olduğundan VERİ'ye alınmadı
- **Etki büyüklüğü (standardize):** hesaplanamaz (uygun kayıt yok)
- **Dropout / kayıp veri:** tarama %100 değil (44+17+2+5+1+29 başlık + 9 aday-özet + 2 XML; başlığında sinyal taşımayan eş-kohort kaçmış olabilir)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)
- **YASAK-PMID kontrolü (17 PMID, EXT_ID-doğrulamalı):** 8388285 + 8388286 + 15163444 + 6364798 + 2861650 + 12119661 + 9822940 + 11208394 + 23984393 + 37935487 + 20706200 + 33348647 + 12883589 + 12650950 + 30377188 + 40696806 + 29717405 — bu turda YENİ adaylarla çakışma YOK (A7/A8 yasaklı-tekrar; A1–A6/A9–A10 yasak-dışı ancak outcome/kol-elendi). Geri-çekme bayrağı kritik adaylarda YOK (core `retraction:N`).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:**
  - 2026-11-07 itibarıyla, 2010–2026 Europe PMC taramasında **yetişkin H2RA-vs-PPI (veya H2RA-vs-H1RA) + kilo/BMI-outcome + Fig/Tab** üçlüsünü birlikte taşıyan **YENİ (YASAK-17-dışı) birincil kaynak YOK → YENİ-YOK.**
  - En yakın head-to-head'ler (A1 transplant-RKÇ + A2 TriNetX-126K + A5 COVID-396) karşılaştırma-doğru ancak outcome-yanlış (GFR/takrolimus; renal/kemik/IDA; mortalite/YBÜ) — kilo/BMI yalnızca baz-kovaryat.
  - En yakın kilo-outcome'lar (A7 Stark-333K + A8 Bridgman-1025) maruziyet/outcome-doğru-görünümlü ancak **pediatrik + YASAKLI** — T466 yetişkin-hedefine giremez.
  - H2RA-vs-H1RA kolunda TITLE_ABS-tarama **sıfır** uygun kohort verdi (2+5+1 isabetin tamamı mekanik/olgu/perfüzyon).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - YENİ-YOK = "H2RA kilo-yapar/yapmaz" DEĞİLDİR; yalnızca head-to-head kilo-Fig'i yok.
  - A1/A2'deki baz-BMI-eşitliği (A1 "no significant differences in BMI"; A2 eşleştirilmiş ~29) kilo-null kanıtı olarak OKUNAMAZ (outcome-değil).
  - A3'teki PPI-kilo-artışı (ZES) H2RA-etkisi olarak OKUNAMAZ (H2RA-kolu yok + gastrinoma/diyare-tavanı).
  - A4'teki PPI-kas OR'u H2RA-karşıtı olarak OKUNAMAZ (H2RA-kolu yok + kas≠kilo).
  - A7/A8 pediatrik-pozitifliği yetişkine TAŞINAMAZ (yaş + endikasyon + mikrobiyota-penceresi farklı).
- **Nedensellik etiketi (K6):** uygulanamaz (uygun kayıt yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı H2RA-vs-PPI kilo-ölçümü yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: endikasyon-kanalı tüm adaylarda açık ancak tabakalı-tahmin hiçbirinde yok (detay ZAYIFLIKLAR'da).
- **İnsana çeviri mesafesi:** uygulanamaz (uygun kayıt yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** A1: "Omeprazol takrolimus-konsantrasyonunu değiştirir; nakil-fonksiyonuna famotidin/omeprazol etkisi yok." A2: "PPI'da CKD/osteoporoz/kırık/IDA riski yüksek." A3: "Asit-baskılama-sonrası ZES'te kilo-artışı (novel)." A5: "Ev-H2RA PPI'ya üstün değil (mortalite)." A8: "H2RA→C.diff→5-yaş-BMI-z dolaylı-pozitif." Hiçbir yazar-iddiasında yetişkin H2RA-vs-PPI kilo-Fig'i yoktur.
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — Fig açılmadı) · **Fark nerede:** tam-metin Fig/Tab okunmadan uyum hükmü verilemez (D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS/TITLE + 9 aday-özet + 2 XML; 44+17+29 isabetin tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-kohort kaçmış olabilir); 2 PMC 500 (Fig-doğrulamasız); kapalı-erişim Stark-30377188 Fig-açılamadı; Figler yeniden-digitize edilmedi (D4 tavan); claims/reçete-serileri geri-çekilme-dönemine yığılmış + validasyonsuz-kod riski.
- **Endikasyon-konfandı (VA-160 zorunlu notu — açık):**
  - **GERD/obezite çift-yönlüdür:** obezite→GERD (asit-duyarlılık↑, hiyatal-herni, intra-abdominal-basınç/LES-bozulması, vagal-anormallik; Barak-2002 iskeleti, PMID 12119661, D0) ters-oku açıktır. H2RA/PPI reçetesi GERD-şiddetiyle doğar; obezlerde asit-süpresan-fazlalığı ilacın kilo-yapmasından DEĞİL, kilonun reçete-doğurmasından kaynaklanabilir (confounding-by-indication). Bu turdaki **hiçbir adayda endikasyon-tabakalı kilo-tahmini YOK.**
  - **Aday-bazında kanal:** A1 böbrek-nakli (takrolimus + immünosupresyon + diyet/ödem); A2 TriNetX (BMI-eşleşmesine rağmen rezidüel: diyabet %24, İKH %18, KY %11, nikotin %11, glukokortikoid/bifosfonat-kullanımı; OTC-maruziyet kayıp); A3 ZES (gastrinoma-ishal/kilo-kaybı + kür-kilo-alımı; PPI-vs-cerrahi); A5 COVID-ev-ilacı (obezite %44.4 baz-komorbidite; sigara PPI'da %42.5 vs H2RA'da %18.2, p=0.03 — kanal-kanıtı); A6 KF-pankreas-yetmezliği (%60 vs %26); A7/A8 infant-antibiyotik/mikrobiyota-penceresi (A8 C.diff OR 2.27 + BMI-z-β 0.31 YASAKLI-tekrar).
  - **PPI-ikamesi:** 1989-sonrası PPI'ların H2RA'yı dışlaması + ranitidin-geri-çekilmesi (Choi/Gunning) reçete-trendini endikasyondan bağımsız oynatır; head-to-head bile bulunsa ikame-dönemi sınıflama-kayması Tablo-1'de düzeltilmeden atıf kurulamaz.
  - **OTC-körlüğü:** reçete = maruziyet-vekilidir (Levy-IQVIA-eksik; Ratliff-OTC-%35–50-kayıp; Saad-EMR-dışı-bilinmiyor — önceki VA-160 kayıtları). Doz-merdiveni (T329 §2.3: reçete-sayısı/DDD/süre + ilaç-adı üçlüsü) hiçbir adayda kilo-outcome ile eşlenmedi.
  - **Famotidin/simetidin ayrımı KAPANMADI (T329-Ö5):** A1 famotidin-20 mg vs omeprazol-20 mg (tek-doz, transplant); A2 tüm-PPI vs tüm-H2RA birleşik; A7/A8 H2RA-birleşik. İlaç-ayrımlı kilo-hükmü YOK.
  - **Hüküm:** endikasyon-karışması tavanı, hypothetical-head-to-head bile bulunsa bireysel-atfı öldürür (T329-Ö3). Bu kayıt head-to-head kilo-Fig'i BULAMADI; VA-160 açığı SÜRÜYOR.
- **İstatistik sorunları:** uygulanmaz (uygun kayıt yok); A3 PPI-kilo p<0.005 + A5 mortalite HR 0.84 [0.35–2.05] özet-düzeyinde taşındı, iddia üretilmiyor.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama-kaydının kendisi için fon beyanı yok; adayların fon beyanı bu turda okunmadı.
- **Tekrarlanabilirlik (K10):** sorgu-dizeleri (yukarıda aynen) + tarih (2026-11-07) + hitCount'lar (136 / 450 / 44 / 17 / 2 / 5 / 1 / 29) + EXT_ID-doğrulamalar (39805983/40659386/40696806/30377188/42027967/39761829/33516648/29717405/41530505) + 2 XML keyword-sayımları bu kayıtta; aynı REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (YENİ-YOK; ana oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum işler; NOT: "yetişkin H2RA-vs-PPI kilo-Fig'i var" tipinde atıfsız iddialara karşı fren-kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (YENİ-YOK; en yakınların tam-metin Fig-borcu ana-oturumca değerlendirilir: Riff-2016 ZES PMC4706510 H2RA-kolsuz; Liu-2024 KF PMC11615133 birleşik-maruziyet)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler; bu kayıt yazmaz) endikasyon-ayarlı prospektif yetişkin-H2RA→kilo kohortu / H2RA-vs-PPI hedef-deneme-emülasyonu (reçete-öncesi-BMI + GERD-şiddeti + antibiyotik-eşleşmesi, 1–5 yıl BMI-değişimi, famotidin/simetidin-ayrımlı, doz-merdivenli, OTC-kapsamlı) + aynı-kaynakta reçete×kilo eklemli-Fig — VA-160 açığı SÜRÜYOR

## SON NOT (arama-damgası — ana oturum denetimi için)
- Europe PMC REST 2026-11-07: serbest-metin 136 + 450; TITLE_ABS-üçlü 44; H2RA-kilo 17; H1-H2 2; H1-spesifik 5; antihistamin 1; PPI-kilo-değişimi 29. EXT_ID: 39805983/40659386/40696806/30377188/42027967/39761829/33516648/29717405/41530505 hitCount=1 (geri-çekme YOK).
- fullTextXML 2026-11-07: PMC11730594 len=78524 (`weight:1, BMI:2` baz-only); PMC12258370 len=151405 (`weight:0, BMI:7` matching+Tablo-1-only); PMC4706510 + PMC11615133 HTTP-500 (Fig-doğrulamasız → TASLAK).
- Abstract-sayıları VERİ'ye alınmadı (K1). Stark-30377188 + Bridgman-40696806 sayıları bu kayda alınmadı (YASAKLI-tekrar + pediatrik + Fig-doğrulaması bu-tur-dışı).
- Hüküm: **YENİ-YOK.**

(End of file — T466 va160-h2ra-ppi-v1; YENİ-YOK arama-kaydı; sayılar REST/XML damgasından, abstracttan sayı ALINMADI; sayı UYDURULMADI.)
