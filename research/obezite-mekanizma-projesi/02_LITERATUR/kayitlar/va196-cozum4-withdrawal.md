# ÇALIŞMA KAYDI — VA-196 cozum4 withdrawal (tarama kaydı, gather-only)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md`
> Kural: figür+supplement yalnızca; abstract asla veri değildir.
> R1-TAVANI + KESIT-AYRIMI: T359/T360/T374 kesitleri TEKRAR-YOK (bu kayıt okunmadı, alıntılanmadı). İddia üretilmez.

---

## KÜNYE
- **Başlık:** VA-196 cozum4 withdrawal — withdrawal contrast: semaglutide / Look AHEAD × regain/weight (Europe PMC, ilk-25 ekran, Fig-düzeyi withdrawal sayıları)
- **Yazarlar / yıl / dergi:** tarama kaydı (tek çalışma değil); Europe PMC REST 2026-11-05
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ tablosunda)
- **Tam metne erişildi mi:** kısmen (1 PMC fullTextXML yoklandı: PMC9542252 STEP-1 extension; diğer 24 adayda bu turda full-text Fig yoklaması YOK → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** PMC9542252 için varlık yoklandı (MEDIA 2, SUPPLEMENT_MENTIONS 33; içerik açılmadı); diğerlerinde hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / swarm worker T388 VA-196 AJAR-resolution-4

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; tek çalışma sınıflaması yok)
- **E kodu:** yok · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** L-kodu yok (gather-only; katman ataması yapılmadı)
- **İlgili hipotez kartı/kartları:** H yok (hipotez eşlemesi yapılmadı)
- **Rakip model bağlantısı:** yok

## TASARIM
- **Model sistemi:** Europe PMC REST `search` (resultType=core, pageSize=25); exactly ONE search string (verbatim):
  - `(withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(semaglutide OR "Look AHEAD")`
- **n:** hitCount=283; RETURNED=25 (ilk-25 ekran); bu turda Fig yoklaması yapılan=1 (PMC9542252)
- **Süre:** tek sorgu 2026-11-05 (ilk denemede HTTP 503 sonrası retry ile 200)
- **Maruziyet / müdahale:** yok (literatür taraması)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** Figure-level withdrawal sayıları veya explicit withdrawal-YOK: her adayda çekilme/uzatma fazına ait Fig/Tab/Supp düzeyinde sayı var mı, yoksa withdrawal-YOK mu
- **Ölçüm yöntemi:** Europe PMC JSON + PMC fullTextXML `<fig>`/`<table-wrap>`/`<media>` sayımı; abstract metni veri olarak kullanılmadı
- **Kayıt (registry) no ve protokol uyumu:** yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] uygulanamaz (tarama kaydı)

Hücre çalışması ise (§3.4):
- [ ] uygulanamaz (tarama kaydı)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | PMID / PMCID | Başlık (kısaltılmış) | Yıl | inPMC | Withdrawal Fig-düzeyi (bu tur) | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 1 | 42673571 / PMC13529306 | Weight Regain Trajectories After Discontinuation of Semaglutide or Tirzepatide (Bayesian longitudinal meta-analysis) | 2026 | Y | yoklandı-hayır (fullTextXML bu turda açılmadı; Fig 2 caption harici değer çıkarılmadı) → withdrawal-YOK (bu tur) | — (TASLAK) |
| 2 | 42507673 / PMC (Y) | Impact of semaglutide withdrawal ... REST trial study protocol | 2026 | Y | protokol; sonuç Fig'u yok → withdrawal-YOK (bu tur) | — (TASLAK) |
| 3 | 42908410 / — | Transient Adipose Inflammatory Remodeling during High-Dose Semaglutide-Induced Weight Loss and Regain (fare) | 2026 | N | Fig-YOK (PMC yok) → withdrawal-YOK (bu tur) | — (TASLAK) |
| 4 | 42878727 / — | Advances in disease management ... obesity and knee osteoarthritis | 2026 | N | Fig-YOK (PMC yok) → withdrawal-YOK (bu tur) | — (TASLAK) |
| 5 | 42060800 / PMC (Y) | Semaglutide in obesity and T2D: review STEP 1-5 | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 6 | 42921178 / PMC (Y) | Durability of Semaglutide Effects After Treatment Discontinuation in HIV-Associated Lipohypertrophy | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 7 | 42941232 / PMC13707256 | Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 RA: Systematic Review | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 8 | 41705640 / — | Post-semaglutide weight regain in females with obesity (mikrobiyota/safra/CNS) | 2026 | N | Fig-YOK (PMC yok) → withdrawal-YOK (bu tur) | — (TASLAK) |
| 9 | 42457940 / PMC (Y) | Vutiglabridin overcomes GLP-1 RA-associated weight-loss plateau | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 10 | 42978208 / — | Next-generation incretin therapeutics for polyendocrine metabolic ovarian syndrome | 2026 | N | Fig-YOK → withdrawal-YOK (bu tur) | — (TASLAK) |
| 11 | 42534203 / PMC (Y) | Post-cessation Weight Regain After Weight Management Medications (SR+MA) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 12 | 42163990 / PMC (Y) | Weight trajectories after last tirzepatide or semaglutide prescription (federated network) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 13 | 42948675 / PMC (Y) | Impact of Incretin-Based Therapies ... PCOS | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 14 | — / PMC13443650 | Effects of Semaglutide on Body Weight in Clozapine-Treated Schizophrenia and Obesity (RCT) | — | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 15 | 42729958 / PMC (Y) | Weight regain following discontinuation of GLP-1 RAs (SR+MA) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 16 | PPR1211927 / — (preprint) | Anti-GIPR Antagonist Antibodies ... Non-rebound Weight Loss in DIO Mice | 2026 | N | Fig-YOK → withdrawal-YOK (bu tur) | — (TASLAK) |
| 17 | 41909366 / PMC (Y) | Weight Regain After GLP-1-Based Therapy Discontinuation: Failure, Physiology, or Follow-Up Gap | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 18 | 42847871 / — | Ischemic colitis associated with oral semaglutide with recurrence upon rechallenge | 2026 | N | Fig-YOK → withdrawal-YOK (bu tur) | — (TASLAK) |
| 19 | 42559252 / PMC (Y) | From Weight Loss to Organ-Specific Disease Modification (narrative review) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 20 | 42868875 / PMC (Y) | Long-term metabolic regulation in era of GLP-1 RAs (Ayurvedic+biomedical review) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 21 | 42588312 / PMC (Y) | Structured Exercise During and After Incretin-Based Pharmacotherapy Discontinuation | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 22 | 42314683 / PMC (Y) | Negative effects of semaglutide on bone in obese mice | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 23 | 42718598 / PMC (Y) | Use of incretin RAs in metabolic bariatric surgery (SR+MA) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 24 | 41116804 / PMC (Y) | Rebound or Retention: MA of Weight Regain After Discontinuation of GLP-1 RAs | 2025 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| 25 | 42652226 / PMC (Y) | Efficacy and Safety of Semaglutide in PCOS (scoping review) | 2026 | Y | yoklandı-hayır → withdrawal-YOK (bu tur) | — (TASLAK) |
| REF | 35441470 / PMC9542252 | Weight regain and cardiometabolic effects after withdrawal of semaglutide: The STEP 1 trial extension [trend dosyasındaki Fig-verified referans; bu sorgunun ilk-25'inde yer almadı, kontrast için eklendi] | 2022 | Y | Fig-DOGRULANDI (bu tur): ExAS n=327; wk0-68 kayıp %17.3 (SD 9.3) sema / %2.0 (SD 6.1) plasebo; wk68-120 geri-alım 11.6 pp (SD 7.7) / 1.9 pp (SD 4.8); net wk0-120 %5.6 (SD 8.9) / %0.1 (SD 5.8); duyarlılık: non-user Fig 1C %5.6/%0.3; alt-grup Fig 1B/Tab S3 | Fig 1A/1B/1C/1D + Tab 2/S1/S3/S4 (PMC9542252 fullTextXML; caption Fig-0002/0003 + Tab 2/S1 atıfları doğrulandı) |

- **Dağılım ölçüsü:** REF satırında SD (SEM değil); diğer satırlarda uygulanamaz (TASLAK)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) REF: ExAS baz ~105.5 kg, BMI 37.6 kg/m2, %67 kadın (Tab 1 atıflı; değer Tab'dan, abstract'tan değil)
- **Doz–yanıt (K4):** —
- **Zaman seyri:** REF: wk68 tedavi sonu (kesik çizgi), wk68→120 off-treatment uzatma (Fig 1A zaman ekseni)
- **Etki büyüklüğü (standardize):** hesaplanmadı
- **Dropout / kayıp veri:** REF dahil çıkarılmadı (ITT/per-protocol ayrımı bu turda kodlanmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figürden piksel okuma yapılmadı; yalnızca Fig/Tab atıflı body cümlelerindeki sayılar alındı)
- **Withdrawal-count (Fig-düzeyi):** ilk-25 içinde Fig-düzeyi withdrawal sayısı çıkarılan=0; explicit withdrawal-YOK (bu tur)=24 + 1 protokol (toplam 25). Kontrast referansı (ilk-25 dışı REF) Fig-DOGRULANDI=1. Abstract'taki geri-alım cümleleri sayı olarak alınmadı.
- **R1-TAVANI:** uygulandı — oran/etki/idda yok; yalnızca tarama + 1 REF Fig-sayısı.
- **KESIT-AYRIMI (T359/T360/T374 TEKRAR-YOK):** bu kayıt T359/T360/T374 kesitlerini okumadı ve içermez; kesit ID'si `va196-cozum4-withdrawal` yenidir; önceki `va196-cozum3-withdrawal` dosyasına dokunulmadı/okunmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 283 hit içinden ilk-25 tarandı; bu turda Fig-düzeyi withdrawal sayısı çıkarılan kayıt yok (25/25 withdrawal-YOK bu tur). Kontrast için STEP-1 extension (PMC9542252) Fig 1A/Tab S1 düzeyinde withdrawal sayıları verir (REF satırı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Abstract'taki "çoğu geri alır" cümleleri Fig-verisi değildir; 25 kayıttaki semaglutide/Look AHEAD eşleşmesi withdrawal-kanıtı sayılmaz. REF satırı bu sorgunun hit'i değil, yalnızca kontrast çapasıdır.
- **Nedensellik etiketi (K6):** yok · **Gerekçe:** gather-only tarama.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil.
- **İnsana çeviri mesafesi:** değerlendirilmedi.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** okunmadı/kaydedilmedi (figür+supplement yalnızca kuralı; abstract veri değildir).
- **Veriyle uyumlu mu:** değerlendirilemez (TASLAK) · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ilk denemede HTTP 503 alındı; retry ile 200 alındı. İlk-25'in 16'sı derleme/protokol/in-vivo; yalnızca başlık/özet eşleşmesine dayanarak dahil edildiler — Fig yoklaması yapılmadı.
- **İstatistik sorunları:** Fig-düzeyi sayılar yalnızca REF kayıtta (n=327 ExAS) doğrulandı; diğer 25 kayıtta Fig durumu bilinmiyor (TASLAK). Piksel okuma/yorumlama yapılmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** sorgu URL'si tekrarlanabilir (hitCount=283, pageSize=25, resultType=core); bağımsız tekrar yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (gather-only; iddia-defteri satır no verilmedi)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMC9542252 Fig 1 + Tab S1/S3/S4 ve 2 supplement (ileride değer okuması için); ilk-25 içinden PMC13529306 Fig 2 + 1 supplement (yoklanmadı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) — yeni satır açılmadı (INDEX/ledger/Z'ye dokunulmadı)
