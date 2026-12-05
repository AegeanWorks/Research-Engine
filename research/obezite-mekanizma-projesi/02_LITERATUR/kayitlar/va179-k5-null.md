# VA-179 K5 — DOĞUM-AĞIRLIĞI-NULL-KARŞITI + MATERNAL-YAŞ-KONFOUNDER (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T421 VA-179 K5):** Tek görev — doğum-ağırlığı-null-karşıtı + maternal-yaş-konfounder Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo + Fig atıflarından (PMC60670 fullText + PMC12543617 fullText + PMC5366914 fullText). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu kayıt VA-179 omurgasını yeniden okumaz; aynı Fig'e ikinci iddia-no yazmaz. Birincil Fig-kaynağı Parsons 2001 (1958 kohort, maternal-ağırlık sönümü) + ROLO 2025 trajektori-null (maternal-yaş-ayarlı) + Carslake 2017 parental-yaş (maternal-yaş→BMI null/U) üçlüsüdür. Üçü de açık-erişim PMC'dir; kapalı-erişim abstract-sayısı ALINMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1-5 + Fig 1-4 + Results-metin; abstracttan sayı alınmadı).
> **Aleyhte-veri notu (burası LEHTE):** Bu K5 adversarial brifingde "aleyhte" kutbu doğum-ağırlığı-sürücüsüne KARŞI null-kanıtıdır; bu kayıtta aleyhte-veri DOLU tutuldu (V2+V3+V4 null-merdiveni).

---

## ARAMA KÜNYESİ (T421 VA-179 K5, 2026-11-06)

- **Kapsam:** PubMed + PMC tam-metin (açık-erişim), 2001–2025
- **S_K5a (doğum-ağırlığı-null avı):** `("birth weight") AND (BMI OR obesity) AND (maternal weight OR "no relation" OR trajectory)` → Fig-kaynakları: Parsons 2001 PMID 11739217 / PMCID PMC60670 (1958 British kohort, maternal-ağırlık sönümü) + Callanan 2025 PMID 41132617 / PMCID PMC12543617 (ROLO 10-yıllık trajektori-null)
- **S_K5b (maternal-yaş-konfounder avı):** `(maternal age OR parental age) AND (offspring BMI OR birth weight) AND (sibling OR confounding OR "birth order")` → Fig-kaynağı: Carslake 2017 PMID 28345590 / PMCID PMC5366914 (İsveç 3.65M, maternal-yaş→BMI null + DOB-aracılığı ayrıştırması)
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:11739217 → doğrulandı (BMJ 2001;323:1331-1335, PMCID PMC60670, açık) · EXT_ID:41132617 → doğrulandı (J Obes 2025;8884369, PMCID PMC12543617, açık) · EXT_ID:28345590 → doğrulandı (Sci Rep 2017;7:45278, PMCID PMC5366914, açık) · EXT_ID:37667333 → doğrulandı (ROLO-preteen sekonder, PMC10476328, köprü)
- **Tam-metin erişimi:** `PMC60670/fullText` OKUNDU (Tab 1-2 + Fig 1-4 + Results-metin) · `PMC12543617/fullText` OKUNDU (Tab 1-5 + §3.2-3.5 + Discussion) · `PMC5366914/fullText` OKUNDU (Tab 1-3 + Fig 1-3 + Discussion) · `PMC10476328` bu turda yeniden-OKUNMADI (köprü-atfı, sayı taşınmadı)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Fetal and early life growth and body mass index from birth to early adulthood in 1958 British cohort: longitudinal study.
- **Yazarlar / yıl / dergi:** Parsons TJ, Power C, Manor O / 2001 / BMJ 323(7325):1331-1335
- **DOI / PMID:** 10.1136/bmj.323.7325.1331 / PMID 11739217 (PMCID PMC60670, açık-erişim; Europe PMC/PubMed ile doğrulandı 2026-11-06)
- **Tam metne erişildi mi:** evet (PMC60670 fullText; Tablo 1-2 + Fig 1-4 + §Results/Discussion okundu; Fig-düzeyi kanıt)
- **Supplement okundu mu:** hayır (yok; ana-metin Fig/Tab yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T421 VA-179 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (insan, ulusal doğum-kohortu longitudinal + iç-içe konfounder-ayarlama; retrospektif-linkage değil, prospektif-izlem 1958→1991)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gözlenen doğum-ağırlığı beşlileri/üçlüleri (kesim: erkek 2950/3290/3520/3830 g, kadın 2860/3150/3400/3660 g; tertil: 3170/3630 erkek, 3060/3460 kadın) ; insanda ölçülen aralık = aynı toplum-doğum pratik aralığı ; oran ≈ 1 kat
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: 7/11/16/23/33y BMI + 33y obezite ≥30) + L9 (gelişimsel pencere: fetal-büyüme + 7y lineer-büyüme) + L7 (intrauterin-çevre iddiasına ALEHTE; maternal-ağırlık kapısı)
- **İlgili hipotez kartı/kartları:** VA-179 (doğum-ağırlığı × yetişkin-adiposite; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-DEV (test edilen: fetal-programlama → 33y adiposite) + M-OBS (maternal-BMI-konfounder lehine ALEHTE)

## TASARIM

- **Model sistemi:** insan popülasyonu; 1958 British birth cohort (İngiltere/İskoçya/Galler, 3-9 Mart 1958 doğumlular); tekiller (çoğul n=446 dışlandı)
- **n:** toplam 17.414 (%98.2 hedef); 33y verili 10.683 (5375 erkek + 5308 kadın); 7y 12.985 ile karşılaştırılabilir temsiliyet; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** doğum → 7/11/16/23/33y izlem (33y sonlanım-penceresi)
- **Maruziyet / müdahale:** ebe-ölçümü doğum-ağırlığı (pound-ons → gram); fetal-büyüme-vekil: doğum-ağırlığı × ebeveyn-boy/kilo/BMI tertilleri + 33y-boy + 7y-erişkin-boy-yüzdesi; müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** en-alt doğum-ağırlığı beşlisi/üçlüsü referans (Fig 1-2 en-sol); diyet kontrolü yok; negatif-kontrol: maternal-boy (etkisiz) vs maternal-kilo/BMI (söndürücü) ayrıştırması
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok (7/11/16y eğitimli-ölçüm, 23y öz-bildirim, 33y hemşire-ölçümü) / analiz yok (SPSS, cinsiyet-stratifikalı lineer + lojistik)
- **Birincil sonlanım (önceden belirlenmiş):** yaşlara-göre BMI (SD-skor + mutlak kg/m²) + 33y obezite (≥30)
- **Ölçüm yöntemi:** 7/11/16y boy (inç) + kilo (iç-çamaşırı, pound) eğitimli-personel; 23y öz-bildirim (kod-hatası temizli); 33y boy (cm, çıplak-ayak) + kilo (0.1 kg, iç-giyim) + gebe n=256 hariç
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt yok (rutin-kohort ikincil analizi); ön-kayıt yok; kuadratik-lineerlik-testi + beşli/üçlü-kategorizasyon + log-dönüşüm-duyarlılık (sonuç-değişmez)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan longitudinal kohort — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullText Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Parsons Tablo 1-2 + ROLO Tab 1 + Carslake Tab 1 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Parsons analitik (33y verili) | 10.683 (5375 E + 5308 K) | Tab 1 + metin |
| Doğum-ağırlığı ort | E 3380 g / K 3250 g | Tab 1 |
| 33y BMI ort | E 25.63 (SD 4.01) / K 24.60 (SD 4.87) | Tab 1 |
| 7y BMI ort | E 15.95 (1.63) / K 15.89 (1.91) | Tab 1 |
| ROLO analitik (trajektori) | 337 çocuk (181 ≥4 kg %53.7 + 156 <4 kg) | Tab 1 (Callanan 2025) |
| ROLO maternal yaş / erken-BMI | 33.1 (30.6-35.3) y / 25.4 (23.1-28.6) kg/m² | Tab 1 |
| ROLO doğum-ağırlığı medyan | 4.02 (3.77-4.34) kg | Tab 1 |
| Carslake primer BMI | 1.582.530 oğul, ort BMI 21.9 (SD 3.0) 18y | Tab 1 |
| Carslake anne/baba yaş ort | anne 27.6 (5.6) / baba 30.7 (6.5), r=0.761 | Tab 1 + metin |

### V2. Doğum-ağırlığı-null — maternal-ağırlık sönümü (Parsons Tablo 2 + Fig 1-3 + Results-metin — Fig-düzeyi; **en-güçlü-null ★**)

| Model (33y BMI) | Tahmin | %95 GA / hüküm | Kaynak |
|---|---|---|---|
| Ham: en-üst – en-alt beşli fark | E +0.72 / K +0.77 kg/m² | anlamlı (Fig 1, 95% CI barlı) | Results-metin + Fig 1 |
| ★ **Maternal-kilo ayarlı: en-üst – en-alt beşli fark** | **E +0.28 / K +0.13 kg/m²** | **anlamsız (no longer significant)** | **Results-metin + Fig 2** |
| Maternal-BMI ayarlı | aynı-sönüm (kilo ile aynı-etki, metin) | anlamsız | Results-metin |
| Maternal-boy / baba-kilo / SES / gestasyon / parite / anne-yaşı / sigara ayarlı | ilişki DEĞİŞMEZ (etkisiz) | anlamlı-kalır | Results-metin |
| Tablo 2 SD-skor (33y, alt vs üst tertil) | E -0.05 vs +0.10 / K -0.04 vs +0.09 | zayıf (R² %0.3 33y; 7y %1.7 → 33y %0.3) | Tab 2 |
| Örnek mutlak: 3.7→4.2 kg (+0.5 kg) | +0.4 kg/m² (25.8→26.2) | ham-küçük | Results-metin |
| Fig 3 etkileşim (BW × maternal-BMI → 33y obezite) | P>0.05 | null (düşük-BW + yüksek-maternal-BMI risk-artışı YOK) | Results-metin + Fig 3 |
| Fetal-büyüme-vekil (BW/ebeveyn-boy/kilo/BMI veya erişkin-boy) | ilişkisiz | null | Results-metin |

### V3. Makrozomi-trajektori-null — maternal-yaş-ayarlı (Callanan 2025 ROLO Tablo 2-5 + §3.2-3.5 — Fig-düzeyi)

| Sonlanım (≥4 kg vs <4 kg, ayarlı*) | Fark | %95 CI | Kaynak |
|---|---|---|---|
| Ağırlık 10y | +0.01 kg | -1.86 ila 1.89 (null) | Tab 2 |
| Ağırlık 5y | +0.44 kg | -0.20 ila 1.09 (null) | Tab 2 |
| Δ ağırlık 5-10y | -0.001 kg/hafta | -0.004 ila 0.001 (null) | Tab 2 |
| Boy 10y | +0.45 cm | -0.90 ila 1.81 (null) | Tab 3 |
| ★ **BMI 10y** | **-0.01 kg/m²** | **-0.76 ila 0.73 (null, en-dar-klinik-null)** | **Tab 4** |
| BMI 5y | +0.16 | -0.37 ila 0.69 (null) | Tab 4 |
| Δ BMI 5-10y | -0.0006 | -0.003 ila 0.002 (null) | Tab 4 |
| Δ BMI doğum-6ay (tek-anlamlı) | -0.03 | -0.05 ila -0.003 (yavaş-infant, klinik-küçük) | Tab 4 |
| Bel-çevresi 10y | -0.83 cm | -3.24 ila 1.56 (null) | Tab 5 |
| Δ bel 5-10y | -0.004 | -0.01 ila 0.005 (null) | Tab 5 |
| Yazar-hüküm cümlesi | "no strong evidence ... close to the null ... limited evidence for meaningful association" | — | Abstract-dışı Results/Discussion-metin |

\* *Ayar-seti: orijinal-grup + çocuk-cinsiyeti + HP-indeks + **maternal-yaş-doğumda** + etnisite + GWG + sigara + fiziksel-aktivite + özel-diyet + metabolik-komplikasyon + **paternal-BMI** (Tab 2-5 notu).*

### V4. Maternal-yaş-konfounder — BMI-null + DOB-aracılığı (Carslake 2017 Tablo 2-3 + Fig 1-2 — Fig-düzeyi)

| Model (oğul BMI 18y, 5-yıllık maternal-yaş başına) | Tahmin | %95 CI | Kaynak |
|---|---|---|---|
| ★ **Primer ayarlı (e): maternal-yaş → BMI** | **0.00 kg/m²** | **-0.01 ila 0.01 (null)** | **Tab 2** |
| Paternal-yaş → BMI (maternal-yaş-ayarlı) | +0.01 | 0.00-0.02 (sınırda-null) | Tab 3 |
| Ayar-öncesi yön | SEP/doğum-sırası-öncesi zayıf-NEGATİF → sonrası zayıf-POZİTİF | yön-değişimi (konfounder-işareti) | Results-metin |
| Sibling-karşılaştırma (maternal) | +0.59 | 0.56-0.62 (seküler-trend-şişmesi) | Tab 2 |
| Seküler-trend (kısıtlı-veri) | +0.29 | 0.28-0.29 | Tab 2 |
| Doğum-ağırlığı → maternal-yaş (hg/5y) | -0.14 hg | -0.16 ila -0.11 (≈-14 g/5y, küçük-negatif) | Tab 2 |
| Fig 1 şekil | ayarlı hafif-U (en-düşük 20'li-yaş), ham-ters-U | Fig-düzeyi | Fig 1 |
| Yazar-ayrıştırma | DOB-en-etkili-ayar; sibling ≈ parental-DOB-ayarlı-primer → aile-düzeyi-konfounder-dışı seküler-aracılık baskın | metin | Discussion-metin |

### V5. Fig-borcu (tam-metinsiz/taslaklar — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Ki 2016 (PMID 26748345, Prev Med, n=9452, IV-tasarım): çoklu-doğum-IV → BW-z → BMI + hipertansiyon abstract-sayısı ALINMADI (`inPMC` kapalı — bu-kayıt Fig-kaynağı DEĞİL, V-borcu).
- Schellong 2012 (PMID 23082214, düşük-uc OR 0.67-koruyucu) + Zhao 2012 (düşük-vs-normal OR 1.17-null) + Yu 2011 (0.77-null seçim-çıkarınca): bu turda yeniden-okunmadı (VA-179 omurga-kayıtları; sayı taşınmadı).
- Chen 2023 maternal-yaş-U (n=423 kesitsel, OR 1.81/3.34): Fig-düzeyine inilmedi (K1 gereği TASLAK-borcu, sayı ALINMADI).
- Maslin 2024 interpregnancy-null + Lawlor 2011 sibling-GWG-null: bu-kayıt Fig-kaynağı DEĞİL (köprü-atfı, sayı taşınmadı).
- ROLO-preteen 2023 (PMID 37667333, ≥4.5 kg weight-z +0.325 / height-z +0.391 / yağsız-kütle +1.353 ama "no strong cardiometabolic" hükmü): bu turda yeniden-okunmadı (köprü).

- **Dağılım ölçüsü:** ort ± SD (Tab 1) + %95 GA (lineer/lojistik; Fig-bar SE/CI) ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Parsons 33y BMI E 25.63±4.01 / K 24.60±4.87; ham-fark 0.72/0.77 → ayarlı 0.28/0.13 NS; ROLO 10y BMI -0.01 (mutlak-sıfır); Carslake 18y BMI 21.9±3.0, maternal-yaş-etkisi 0.00/5y (mutlak-sıfır)
- **Doz–yanıt (K4):** Parsons hamda zayıf-pozitif/J-eğilimli (Tab 2, Fig 1) → maternal-kilo/BMI-ayarında DÜZ/null (Fig 2); ROLO doz-yanıt YOK (Tab 2-5 tüm Δ 5-10y null, 10y nokta-tahminleri sıfır-bandında); Carslake lineer-null + ayarlı-hafif-U (Fig 1, en-düşük 20'ler) — doz-monotonluğu AİLE/DOB-KONTROLÜNDE BUHARLAŞIR
- **Zaman seyri:** Parsons 7y R² %1.7 → 33y %0.3 (zamanla-sönüm); ROLO erken-fark (doğum +0.54 kg, 6ay +0.52 kg) → 10y 0.01 kg (erken-sönüm, geç-null); Carslake seküler-trend-aracılı (DOB-ayar-en-etkili)
- **Etki büyüklüğü (standardize):** Parsons 33y SD-skor üst-alt farkı ~0.14-0.15 SD (küçük); ayarlı-mutlak 0.13-0.28 kg/m² (SD~4-5'e göre <0.07 SD, NS); ROLO 10y BMI -0.01 (SD~? göre ~0 SD); Carslake 0.00/5y (SD 3.0'a göre 0 SD)
- **Dropout / kayıp veri:** Parsons 17.414 → 10.683 (%61 33y-izlem; 7y-karşılaştırmada temsiliyet-benzer); ROLO 759 doğum → 337 trajektori (%44, seçim: önceki-makrozomik-anne); Carslake primer 1.58M → sibling-kısıtlı 764k (yarı-kayıp, Tab 1; kısıtlı-primer-benzerlik-kontrolü yapıldı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 J-eğrisi (en-ağır-beşlide dikleşme) + Fig 2 maternal-kilo/BMI-ayarlı-DÜZleşme (p-değeri metinde NS) + Fig 3 maternal-BMI-katmanlı-obezite-prevalans-paralelliği + ROLO Supp Fig 1-4 trajektori-şeritleri + Carslake Fig 1 BMI-U-şekli (20'ler-dip)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) 1958 kohortunda doğum-ağırlığı→33y-BMI ham-ilişkisi ders-kitabı-zayıf-pozitiftir (0.72/0.77, Fig 1); AYNI veri maternal-kilo/BMI eklenince 0.28/0.13 NS'e iner (Fig 2). Gestasyon/SES/parite/anne-yaşı/sigara/baba-kilo DEĞİŞTİRMEZ — taşıyıcı maternal-ağırlıktır. Fig 3 etkileşimi NS (P>0.05): düşük-BW + yüksek-maternal-BMI risk-artışı YOK → fetal-kısıtlama-programlama iddiası bu-örneklemde tutmaz.
  - (V3) ROLO'da makrozomi erken-farkı (doğum +0.54) 10y'da 0.01 kg / BMI -0.01 / bel -0.83 null-bandına iner; tüm 5-10y eğimler null. Ayar-setinde maternal-yaş + paternal-BMI VARDIR — null maternal-yaş-kontrolünde ayaktadır.
  - (V4) İsveç 1.58M'de maternal-yaş→18y-BMI lineer 0.00 [-0.01,0.01] null'dur; U-şekli (20'ler-dip) ayar-sonrası belirir. Sibling +0.59 vs seküler +0.29 → within-aile-pozitif seküler-trend-aracılığıdır, nedensel-maternal-yaş-etkisi DEĞİLDİR. Ayar-öncesi-negatif → sonrası-pozitif yön-değişimi aile-düzeyi-SES/doğum-sırası-konfounder-işaretidir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Doğum-ağırlığı korur/yaptırmaz" göstermez (V2 düşük-uc-J eğilimi + erkek-hızlı-boy-etkileşimi P=0.003 hızlı-büyüme-kapısı AÇIK; catch-up-tavanı kilitli-değil).
  - "Maternal-yaş etkisizdir" göstermez (V4 SBP +0.39 ve boy/intelligence-pozitifleri V-borcu-dışı bu-kayıtta test-edilmedi; BMI-null'u kardiyo-null DEĞİLDİR).
  - "Mikrobiyota/SES/genetik kapatıldı" göstermez (V2 baba-ölçümü anne-bildirimi + 1969-kilo-kategorik; V3 önceki-makrozomik-anne-seçilimi + %56-kayıp; V4 DOB-aracılığı + ölçüm-yuvarlama-atenuasyonu yazar-limitli).
- **Nedensellik etiketi (K6):** KORELE (ham) → MATERNAL-AYARDA NULL / TRAJEKTORİDE NULL · **Gerekçe:** aynı maruziyet-ölçümü, aynı sonlanım; yalnızca maternal-ağırlık/BMI veya aile-DOB kontrolü eklenince tahmin null'a iner; paternal-ayar maternal-etkiyi söndürmez ama maternal-ayar paternal-etkiyi söndürür (asimetri)
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet sonlanımdan önce; ancak hızlı-infant-kazanç/catch-up + sık-başvuran-aile + DOB-seküler-trend ayrışmadı; Parsons erkek-hızlı-boy-etkileşimi + ROLO emzirme-duyarlılık-null + Carslake DOB-aracılık-analizi kısmi-ayrıştırır)
- **İnsana çeviri mesafesi:** doğrudan insan; evren 1958-İngiltere + 2007-11-Dublin-seçilmiş + 1951-90-İsveç-erkek-ağırlıklı (genelleme sınırlı: dönem-obezite-prevalansı + ölçüm-karmaşası + kadın-ROLO-küçük-n)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Parsons: "Maternal weight largely explains BW-adult BMI; may be more important risk factor than BW; intergenerational mother-offspring BMI underlies BW-BMI link; other fetal-growth measures needed." Callanan: "No strong evidence macrosomia-trajectory; close to null, limited clinical meaning; early not later growth." Carslake: "Offspring of older mothers higher BMI/BP/height/intelligence/SEP, less smoking; paternal attenuated by maternal; sibling estimates driven by DOB-mediated pathway; intrauterine of older mothers may harm cardio but social advantage."
- **Veriyle uyumlu mu:** evet (Tablo/Fig sayılarıyla birebir: 0.72→0.28/0.77→0.13 NS + 10y -0.01 null + 0.00 null) · **Fark nerede:** yok — yazarlar ham-pozitifi de null-kısmı da aynı-tablolarda raporluyor; "doğum-ağırlığı sürükler" okumasını kendileri reddediyor/tavanlıyor

## MATERNAL-YAŞ / KONFOUNDER ELE ALIŞI (VA-179 zorunlu notu)

- Parsons'ta maternal-yaş + parite + gestasyon + SES + sigara + baba-kilo ham-ilişkiyi DEĞİŞTİRMEDİ (etkisiz-konfounder listesi, Results-metin); SÖNDÜREN yalnızca maternal-kilo/BMI'dir (0.72→0.28 / 0.77→0.13 NS). Maternal-yaş bu-kohortta BW→33y-BMI taşıyıcısı DEĞİLDİR — dışlama-Fig'dir.
- ROLO'da maternal-yaş-doğumda + paternal-BMI + GWG + HP-indeks + metabolik-komplikasyon TÜM trajektori-modellerinde ayarlıdır (Tab 2-5 notu); null bu-paket-ayarında ayaktadır. Emzirme-duyarlılığı (n=183) null-değişmez (Supp Tab 9 atfı).
- Carslake'te maternal-yaş→BMI null'u (0.00) offspring-DOB + ebeveyn-SEP + doğum-sırası + paternal-yaş paket-ayarlıdır (set e); DOB-en-etkili-ayar, doğum-sırası-ikinci-etkilidir. Paternal-yaş maternal-yaş-ayarında sönümler (asimetrik-konfounder). Sibling ≈ parental-DOB-ayarlı-primer → aile-düzeyi-SES-dışı seküler-aracılık baskındır.
- T263/Ç-53 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Parsons maternal-kilo pre-pregnancy anne-bildirimi + 1-stone-kategorik (ölçüm-kaba); baba-boy/kilo anne-bildirimi (1969, 27-grup-midpoint); 23y öz-bildirim-BMI; gebelik-diyabeti n=20 (güç-yok); ROLO önceki-makrozomik-anne-seçilimi (genellenemez) + %56-kayıp + non-fasting-biyobelirteç-yok (bu-kayıt) + çoklu-trajektori-karşılaştırması; Carslake erkek-askerlik-ağırlıklı (kadın-ek-Supp) + DOB-yuvarlama-atenuasyonu + kardeş-dışı-aile-dışlama
- **İstatistik sorunlar:** Parsons çoklu-yaş/üçlü-beşli-karşılaştırması düzeltmesiz (sınır V-sınırında); ROLO spline-knot-sayısı + 5-SD-outlier-duyarlılığı (BMI 6ay-2y +0.009-anlamlılaşır, 2-5y -0.003-anlamlılaşır — kırılgan-kuyruk); Carslake ikili-sonlanımlarda discordant-kardeş-daralması + DOB-mükemmel-korelasyon (within-DOB-ayarlanamaz — aracılık-kilitli)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Parsons Dept of Health fonu, competing-none; ROLO UCD Perinatal Centre + trial ISRCTN54392969; Carslake MRC IEU/Bristol/Karolinska (yazar-beyanlı)
- **Tekrarlanabilirlik (K10):** Parsons-sönümü Power-Manor-Matthews-özeti + CLS-parlamento-kanıt-özetiyle yön-uyumlu; ROLO-null Yelverton-lipid-null + O'Keeffe-metabolik-null ile aynı-kohort-uyumlu; Carslake-BMI-null Lawlor-sibling-GWG-null + Maslin-interpregnancy-null ile aile-kontrol-uyumlu

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3+V4 Fig-sayıları "doğum-ağırlığı geç-adipositeyi doz-bağımlı artırır" formunu bu-örneklemlerde tutmaz + "maternal-yaş bağımsız-sürücüdür" formunun BMI-ayağını tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Doğum-ağırlığı etkisizdir" (catch-up-hızlı-erkek P=0.003 + ROLO-erken-fark + LBW-J-kuyruğu AÇIK); "Maternal-yaş etkisizdir" (SBP/boy/zihinsel-pozitifler test-dışı); "Makrozomi-klinik-önemsizdir" (ROLO-seçilmiş-kohort + 10y-tek-pencere, erişkin-izlem YOK); "Konfounder kapatıldı" (genetik/SES/postnatal-davranış + GWG/emzirme-kısmi + DOB-aracılığı AÇIK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Ki 2016 Prev Med tam-metin (çoklu-doğum-IV, maternal-yaş-ayarlı BW-z→BMI Fig; paywall borcu) · Chen 2023 tam-metin (n=423 maternal-yaş-U, SES-ayarlı Fig; K1-borcu) · Maslin 2024 tam-metin (interpregnancy-null, sibling-obezite OR 7.2 vs LGA 2.13 Tab; açık) · Lawlor 2011 tam-metin (sibling-GWG-null, within 0.00 vs between 0.07; açık) · Parsons-atfı Ong-catch-up + Eriksson-catch-up (hızlı-büyüme-kapısı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) maternal-BMI + GWG + paternal-BMI + emzirme + DOB/SES dörtlüsünü içeren sibling-sabit-etki tekrarı + trimester-spesifik sabit-etki + mikrobiyota-ölçümlü discordant-ikiz tekrarı — VA-179'un açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://pubmed.ncbi.nlm.nih.gov/11739217/
# Parsons 2001, BMJ 323:1331-1335, DOI 10.1136/bmj.323.7325.1331, PMCID PMC60670

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC60670/
# Parsons tam-metin (bu turda okundu)
# Tab 1: 33y BMI E 25.63±4.01 / K 24.60±4.87; BW E 3380 / K 3250 g
# Tab 2: 33y SD-skor alt -0.05 vs üst +0.10 (E), -0.04 vs +0.09 (K); R2 7y %1.7 → 33y %0.3
# Fig 1: ham 0.72 (E) / 0.77 (K) beşli-fark; Fig 2: maternal-kilo-ayarlı 0.28 / 0.13 NS
# Fig 3: BW × maternal-BMI etkileşim P>0.05 null; gestasyon/SES/parite/anne-yaşı/sigara/baba-kilo ETKİSİZ

GET https://pubmed.ncbi.nlm.nih.gov/41132617/
# Callanan 2025, J Obes 8884369, DOI 10.1155/jobe/8884369, PMCID PMC12543617

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC12543617/
# ROLO tam-metin (bu turda okundu)
# Tab 1: n=337 (181 ≥4kg), maternal-yaş 33.1 (30.6-35.3), BMI 25.4 (23.1-28.6), BW 4.02 (3.77-4.34)
# Tab 2: 10y ağırlık +0.01 (-1.86,1.89); Tab 3: boy +0.45 (-0.90,1.81)
# Tab 4: BMI 10y -0.01 (-0.76,0.73); Δ5-10y -0.0006 (-0.003,0.002)
# Tab 5: WC 10y -0.83 (-3.24,1.56); ayar-seti maternal-yaş + paternal-BMI dahil

GET https://pubmed.ncbi.nlm.nih.gov/28345590/
# Carslake 2017, Sci Rep 7:45278, DOI 10.1038/srep45278, PMCID PMC5366914

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC5366914/
# Carslake tam-metin (bu turda okundu)
# Tab 1: BMI N=1.582.530, ort 21.9±3.0; anne 27.6±5.6 / baba 30.7±6.5, r=0.761
# Tab 2: maternal-yaş→BMI 0.00 (-0.01,0.01)/5y (set e); sibling 0.59 (0.56-0.62) vs seküler 0.29
# Fig 1: ayarlı-hafif-U (dip 20'ler); DOB-en-etkili-ayar; paternal maternal-ayarda söner
```

(End of file — T421 VA-179 K5, 2026-11-06)
