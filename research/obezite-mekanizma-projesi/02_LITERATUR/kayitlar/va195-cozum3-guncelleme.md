# VA-195 ÇÖZÜM-3 GÜNCELLEME — 2024-2026 macro distribution validation taraması (T380)

> **TASLAK** — yalnızca API metadata (başlık/künye) tarandı; Fig/Supplement okunmadı → iddia üretmez.
> Kapsam: tam olarak TEK arama dizesi (T380 VA-195 AJAR-resolution-3).
> Kurallar: figures+supplements only, never abstracts · **DAĞILIM-TAVANI + YÖN-TAVANI uygulandı.**
> Ledger/Z/sentez/iddia/INDEX'e dokunulmadı. Gather-only.

---

## KÜNYE
- **Kayıt türü:** arama-güncelleme kaydı (tek çalışma kaydı değil; şablon `99_SABLONLAR/calisma-kaydi.md` üzerine kurulu)
- **Arama dizesi (verbatim, TEK):** `TITLE_ABS:((craving OR "macronutrient") AND TITLE_ABS:(2024 OR 2025 OR 2026) AND TITLE_ABS:(obesity OR weight))`
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:((craving%20OR%20%22macronutrient%22)%20AND%20TITLE_ABS:(2024%20OR%202025%20OR%202026)%20AND%20TITLE_ABS:(obesity%20OR%20weight))&format=json&pageSize=25&resultType=core`
- **hitCount:** 69
- **Taranan:** ilk-25 (API dönüş sırası, `pageSize=25`, `resultType=core`)
- **Kayıt tarihi / sorgu tarihi (UTC):** 2026-11-05
- **Tam metne erişildi mi:** hayır (yalnızca başlık/künye tarandı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Fig okundu mu:** hayır (hiçbir adayda Fig/Supplement açılmadı)
- **Abstract okundu mu:** hayır (kural gereği abstract asla kaynak değildir; kayda alınmadı)

## SINIFLANDIRMA
- **D kodu:** uygulanamaz (arama kaydı; tek maruziyet yok) — GUIDELINE §3.1'e göre kodlanmadı
- **E kodu:** uygulanamaz · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = —
- **İlgili katman(lar):** belirtilmedi (VA-195 çözüm-3 güncelleme taraması)
- **İlgili hipotez kartı/kartları:** yok (TASLAK tarama iddia bağlamaz)
- **Rakip model bağlantısı:** yok

## TASARIM
- **Model sistemi:** literatür taraması (Europe PMC REST, `resultType=core`); insan popülasyonu yok (kayıt düzeyi)
- **n:** toplam hit 69 ; taranan 25 ; **biyolojik replikat** — / teknik replikat —
- **Süre:** tek zaman noktası (2026-11-05)
- **Maruziyet / müdahale:** — (tarama kaydı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** Fig düzeyinde 2024-2026 macro-distribution validation güncellemesi var mı? (craving/macronutrient + obesity/weight eklemli DAĞILIM Fig'i; evet/hayır)
- **Ölçüm yöntemi:** — (Fig okunmadı)
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)

### Tasarım kontrol listesi
- Hayvan/hücre kontrol listesi uygulanamaz (arama kaydı).

### Tavan kuralları (bu kayda nasıl uygulandı)
- **DAĞILIM-TAVANI:** yalnızca Fig/Supplement'te eklemli makro-dağılım Fig'i (craving/macronutrient + obesity/weight aynı Fig içinde; bireysel nokta / histogram / SD ile dağılım) `update-found=EVET` sayılır. Ortalama-fark Fig'i, başlık/özet eşleşmesi, derleme sentezi, atıf sayısı veya hitCount dağılım kanıtı değildir. Fig açılmadan hiçbir sayısal değer yazılmadı.
- **YÖN-TAVANI:** kesitsel ilişkiden yön/nedensel iddia çıkarılamaz; temporal Fig kanıtı olmadan yön tavanı KORELE'de kalır.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | PMID / Kaynak:ID | Yıl / Dergi | Başlık (kısa) | Eleme (Fig açılmadan, metadata) |
|---|---|---|---|---|
| 1 | 42942981 / MED:42942981 | 2026 / Nutrients | AI-driven dietary assessment software, narrative review | Derleme (narrative review); yeni birincil makro-dağılım Fig'i yok → hariç |
| 2 | 42897694 / MED:42897694 | 2026 / Obes Rev | GLP-1 pharmacotherapies, eating behavior/appetite SRMA | Derleme-sentez (SRMA); craving/makro eklemli dağılım Fig'i yok → hariç |
| 3 | 42498030 / MED:42498030 | 2026 / J Nutr | Protein recommendations 2025-2030 Dietary Guidelines | Perspektif/guideline yorumu; craving-dağılım validasyon Fig'i yok → hariç |
| 4 | — / PPR:PPR1183969 | 2026 / preprint | Appetite dysregulation, weight regain after GLP-1 SR | Preprint derleme (SR); birincil dağılım Fig'i yok → hariç |
| 5 | 42731837 / MED:42731837 | 2026 / BMJ Open | FOODY Play study protocol, pregnancy food viewing | Protokol; sonuç Fig'i yok → hariç |
| 6 | 42936370 / MED:42936370 | 2026 / Obes Pillars | Hepatic reprogramming after bariatric surgery, review | Derleme; makro-dağılım validasyon Fig'i yok → hariç |
| 7 | 42189538 / MED:42189538 | 2026 / JAMA Netw Open | Semaglutide in daily cigarette use, RCT | Sonlanım sigara kullanımı; makro-dağılım/obezite Fig'i yok → hariç |
| 8 | 42799596 / MED:42799596 | 2026 / J Hum Lact | Nutritional interventions lactating women SR | Derleme (laktasyon kilo-kaybı); craving/makro-dağılım Fig'i yok → hariç |
| 9 | 41515130 / MED:41515130 | 2025 / Nutrients | Dietary/behavioral strategies weight loss, narrative review | Anlatı derlemesi; birincil dağılım Fig'i yok → hariç |
| 10 | 42106813 / MED:42106813 | 2026 / Nutr Metab | Personalized nutrition cardiometabolic biomarkers SRMA | Derleme-sentez; eklemli makro-dağılım Fig'i yok → hariç |
| 11 | 42734908 / MED:42734908 | 2026 / JAMA Pediatr | Human milk fortification RCT | Yenidoğan fortifikasyonu; obezite makro-dağılım Fig'i yok → hariç |
| 12 | 42868688 / MED:42868688 | 2026 / Burns | Burn care: glutamine/vit-C/macronutrient ratios SRMA | Başlıkta macronutrient geçiyor ancak popülasyon yanık-bakımı; obezite makro-dağılım validasyonu değil + derleme-sentez → hariç (DAĞILIM-TAVANI) |
| 13 | — / PPR:PPR1245131 | 2026 / preprint | Retatrutide side effects Reddit users | Preprint gözlem (sosyal-medya özbildirim); dağılım Fig'i yok → hariç |
| 14 | 41829986 / MED:41829986 | 2026 / Nutrients | Personalised nutrition obesity/prediabetes genotypes SR | Derleme (genotip); eklemli craving/makro-dağılım Fig'i yok → hariç |
| 15 | 42095221 / MED:42095221 | 2026 / Front Nutr | 2025-2030 US vs Italian guidelines comparison | Politika karşılaştırması; birincil dağılım Fig'i yok → hariç |
| 16 | 40897637 / MED:40897637 | 2025 / Obesity | Setmelanotide monogenic/syndromic obesity cohort | Monogenik/sibsendromik kohort; craving/makro-dağılım Fig'i yok → hariç |
| 17 | 41373949 / MED:41373949 | 2025 / Nutrients | Macro/micronutrient supplementation GLP-1, review | Derleme (supplement önerisi); birincil dağılım Fig'i yok → hariç |
| 18 | 41079472 / MED:41079472 | 2025 / Malays J Med Sci | Naltrexone/bupropion single-centre experience | Tek-merkez deneyim; dağılım Fig'i yok → hariç |
| 19 | 41288225 / MED:41288225 | 2026 / Nutr Rev | Malnutrition-helminth infection immune response | Konu-dışı (helmint/malnütrisyon); obezite makro-dağılım yok → hariç |
| 20 | 39858209 / MED:39858209 | 2025 / Animals | Hypocaloric diets obese dogs meta-analysis | Hayvan (köpek) meta-analizi; craving/makro-dağılım validasyon Fig'i yok → hariç |
| 21 | 41857743 / MED:41857743 | 2026 / Trials | Smoking cessation CBT/mindfulness protocol | Protokol (sigara bırakma); obezite makro-dağılım yok → hariç |
| 22 | 41107910 / MED:41107910 | 2025 / J Health Popul Nutr | Circadian nutrition and obesity review | Derleme (sirkadiyen zamanlama); craving/makro eklemli dağılım Fig'i yok → hariç |
| 23 | 41578493 / MED:41578493 | 2026 / Medicine | Aerobic + diet obese adolescents | Girişimsel çalışma başlığı; craving/makro-dağılım validasyon Fig'i başlıkta yok → hariç (Fig açılmadı) |
| 24 | 42433278 / MED:42433278 | 2026 / EClinicalMedicine | Mesoporous silica glycaemic control SHINE trial | Sonlanım glisemik kontrol (prediyabet/T2D); makro-dağılım Fig'i yok → hariç |
| 25 | 41697556 / MED:41697556 | 2026 / Endocrine | GLP-1RAs smoking cessation review | Derleme (sigara bırakma); obezite makro-dağılım Fig'i yok → hariç |

- **Dağılım ölçüsü:** — (Fig okunmadı)
- **Baz değer (baseline) ve mutlak ölçek:** — (K8 uygulanamaz; Fig yok)
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** — % ; nasıl ele alınmış —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (Fig açılmadı)
- **Özet sayılar:** hitCount 69; taranan 25; taranmayan 44 (26–69, ilk-25 dışı); Fig düzeyinde doğrulanmış 2024-2026 makro-dağılım validasyon güncellemesi **0**

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** verilen TEK dizeyle 69 hit döndü; ilk-25 metadata taramasında Fig düzeyinde doğrulanmış makro-dağılım validasyon güncellemesi YOK. Başlıkta `macronutrient` geçen tek kayıt (#12) yanık-bakımı SRMA'sıdır, obezite makro-dağılım validasyonu değildir; başlıkta `craving` geçen kayıt yok (eşleşmeler TITLE_ABS içinden, çoğunlukla abstract/yıl-sayısı kaynaklı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** başlık/özet eşleşmesi Fig kanıtı değildir; derleme/protokol/preprint/RCT yan-sonlanımı güncelleme sayılmaz. Ayrı makalelerdeki wanting ve dağılım bulguları birleştirilip eklemli sayılmaz.
- **update-found?:** **HAYIR (Fig düzeyi)** — figures+supplements only kuralı gereği abstract/metadata eşleşmesi EVET tetiklemez; DAĞILIM-TAVANI aşılamadı.
- **Nedensellik etiketi (K6):** KORELE (tavan) · **Gerekçe:** doğrulanmış Fig tahmini yok; DAĞILIM-TAVANI aşılamadı, YÖN-TAVANI gereği yön iddiası kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri var mı: hayır (Fig yok).
- **İnsana çeviri mesafesi:** değerlendirilemedi (Fig yok).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (tarama kaydı; tek yazar iddiası yok; abstract okunmadı)
- **Veriyle uyumlu mu:** — · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** yalnızca metadata taraması; iç içe `TITLE_ABS` sözdizimi yıl filtresi değil sayı-arar → çok false-positive (2025-2030 guideline, yıl-sayısı eşleşmeleri). Tek dizgi kuralı gereği daraltma yapılmadı.
- **İstatistik sorunları:** yok (tahmin çıkarılmadı; n<5 vb. değerlendirilmedi).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok ; etki büyüklüğü tekrarda — (REST URL + tarih ile tekrarlanabilir arama).
- **Durum:** **TASLAK** — Fig/Supplement doğrulanmadan iddia/sentez girişi yapılmaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK tarama iddia bağlamaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (Fig aşamasına geçen aday yok)
- **Açtığı veri açığı:** yok (yeni Fig kanıtı yok)
