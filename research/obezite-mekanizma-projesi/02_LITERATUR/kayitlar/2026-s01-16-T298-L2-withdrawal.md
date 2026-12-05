# S01.16 · Tur T298 (VA-197) · L2 DALGASI — SURMOUNT-4 / STEP-4 bırakma-sonrası regain eğrisi + plato-mekaniği taraması

> **Sorgu (Europe PMC REST, TEK arama-dizesi, tarih damgası 2026-11-04):**
> `TITLE_ABS:(SURMOUNT-4 OR STEP-4) AND TITLE_ABS:(withdrawal OR regain OR re-randomization)`
> **Çağrı:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(SURMOUNT-4%20OR%20STEP-4)%20AND%20TITLE_ABS:(withdrawal%20OR%20regain%20OR%20re-randomization)%20AND%20FIRST_PDATE:[2021-01-01%20TO%202026-12-31]&format=json&pageSize=25&resultType=core`
> **Tarama sonucu:** hitCount **101** (resultType=core; pageSize=25 ilk dilim çekildi, relevance-varsayılan sıralama; 26–101. dilimler bu turda taranmadı).
> **Gürültü notu:** `STEP-4` tire-tokenizasyonu nedeniyle jenerik "step" (basamak/prosedür) içeren kayıtlar da ızgaraya takılır; ayrıca `withdrawal` terimi ilaç-dışı alanlardan (benzodiazepin, opioid, pliyometrik, su-stresi "withdrawal-to-availability") 17 alakasız kaydı ızgaraya soktu. Aşağıda S01.16-relevansa göre 8 aday listelendi; kalan 17 kayıt randomize-kesinti tasarımı taşımadığı için elendi.
> **Kapsama-boşluğu (önemli):** STEP-4 çekirdek RKÇ (Rubino 2021, PMID 33755728) bu dizeyle YAKALANAMADI — başlık/özette `withdrawal / regain / re-randomization` terimi geçmiyor. STEP-1 extension (Wilding 2022) de aynı nedenle grid-dışıdır. Her ikisinin ayrı detay kaydı repo'da mevcuttur (`2021-step4-kesinti-mekanizma.md` Fig-doğrulamalı; STEP-1-ext için `2026-s01-16-L2-kesinti-arama.md` TOP-2 abstract-ön-notu). Bu tur o kayıtları TEKRAR üretmez, yalnızca VA-197 plato-sorusuyla köprüler.
> **Filtre:** `FIRST_PDATE:[2021-01-01 TO 2026-12-31]` (2021–2026).
> **Odak (VA-197):** bırakma-sonrası regain eğrilerinin **plato-mekaniği taşıyıp taşımadığı** — her adayda ayrı değerlendirildi (monoton geri-alım mı / yavaşlayan-yaylanan eğri mi / doz-bağımlı idame mi; alım-vs-EE ayrımı var mı).
> **Kural uyumu:** Sayılar yalnızca Fig/Tablo/Results-metninden alındı; abstract'tan kayıt üretilmedi (abstract-düzeyi kayıtlar TASLAK işaretli, iddia üretmez). Tam-metnine ulaşılamayan / bu turda açılmayan adaylar Fig-borcuna yazıldı, sayı UYDURULMADI.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu; aşağıdaki her KAYIT aynen o formata uyar ("VERİ sayılarla dolmadan kayıt tamamlanmaz" ilkesi uygulandı).
> **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)

---

## ADAY LİSTESİ (8; S01.16-relevans sırasıyla)

| # | Yıl · İlk yazar · Dergi | Başlık (kısaltılmış) | PMID / DOI | Neden alındı / not |
|---|---|---|---|---|
| 1 | 2024 · Aronne · JAMA | Continued Treatment With Tirzepatide for Maintenance of Weight Reduction: SURMOUNT-4 RCT | PMID 38078870 / DOI 10.1001/jama.2023.24945 / PMCID PMC10714284 | VA-197 çekirdeği. 36-hf lead-in sonrası continue-vs-placebo (52 hf). Repo'da Fig-doğrulamalı ayrı detay kaydı var (`2024-surmount4-kesinti-mekanizma.md`); burada yalnızca plato-değerlendirmesi köprülendi. |
| 2 | 2026 · Horn · JAMA Intern Med | Cardiometabolic Parameter Change by Weight Regain on Tirzepatide Withdrawal (SURMOUNT-4 post-hoc) | PMID 41284285 / DOI 10.1001/jamainternmed.2025.6112 / PMCID PMC12645400 (OA) | Bu turun TEK Fig-doğrulamalı yeni kaydı (Fig 1–3 + Tab 1–2 okundu). Regain-derecesine göre tabakalı kardiyometabolik geri-dönüş. |
| 3 | 2026 · Horn · Lancet | SURMOUNT-MAINTAIN: MTD-devam vs 5 mg-düşürme vs plasebo (112 hf) | PMID 42119587 / DOI 10.1016/s0140-6736(26)00656-2 (paywalled, inPMC=N) | TASLAK — tam-metin yok, Fig-borcu. Doz-düşürme idame kolu plato-sorusuna dolaylı kanıt taşıyabilir. |
| 4 | 2026 · Marchetti · Metabolites | Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 RAs: Systematic Review | PMID 42941232 / DOI 10.3390/metabo16100757 / PMCID PMC13707256 (OA) | TASLAK — bu turda tam-metin açılmadı, Fig-borcu. 18 rapor / 16 çalışma-ailesi anlatısal sentezi; havuz-tahmini YOK. |
| 5 | 2025 · Gibble · Obesity | Tirzepatide Associated With Improved HRQoL in SURMOUNT-4 | PMID 40903801 / DOI 10.1002/oby.70011 / PMCID PMC12559773 (OA) | TASLAK — bu turda tam-metin açılmadı, Fig-borcu. PRO-değişimi regain-kategorisine göre; eğri-şekli testi değil. |
| 6 | 2026 · Quimbayo-Cifuentes · Cureus | Weight Regain After GLP-1-Based Therapy Discontinuation (editoryal) | PMID 41909366 / DOI 10.7759/cureus.104259 / PMCID PMC13031337 (OA) | TASLAK — birincil veri YOK (görüş yazısı). Set-point / sarkopenik-obezite iddiaları hipotez düzeyinde. |
| 7 | 2026 · Shah · Diabetes Obes Metab | Clinical Management of Weight Regain and Cardiometabolic Consequences (narrative review) | PMID 41889156 / DOI 10.1111/dom.70713 (paywalled, inPMC=N) | TASLAK — tam-metin yok, Fig-borcu. Model-tabanlı "12-ayda bazale dönüş" cümleleri ölçülmüş eğri değildir. |
| 8 | 2026 · Khanna · Indian J Pharmacol | Semaglutide STEP 1–5 review | PMID 42060800 / DOI 10.4103/ijp.ijp_686_25 / PMCID PMC13258287 (OA) | TASLAK — bu turda tam-metin açılmadı, Fig-borcu. STEP-4 withdrawal + STEP-5 2-yıllık idame bağlamı. |

> Not: ilk-25'in geri kalanı (örn. #7 pliyometrik-withdrawal, #9–#10/#12/#15 ilaç-çekilmesi psikiyatri/nöroloji, #16/#18 su-stresi "withdrawal-to-availability", #13 ropeginterferon "three-step", #17 SMART "three-step", #19 petrol-rezervuar "injection-withdrawal", #20 organoid dondurma, #22 cannabis, #23 kereste-derecelendirme, #24 astım, #8 switch-uzlaşı-görüşü) randomize-kesinti tasarımı taşımadığı için elendi. #8 (semaglutid↔tirzepatid switch dozu) kesinti-dozlamasına değinse de birincil kesinti-eğrisi sunmaz — okuma-listesine bırakıldı.

---

# KAYIT 1 — SURMOUNT-4 çekirdek RCT, Aronne 2024 (PMID 38078870) [AYRI DETAY KAYDI VAR — VA-197 PLATO KÖPRÜSÜ]

## KÜNYE
- **Başlık:** Continued Treatment With Tirzepatide for Maintenance of Weight Reduction in Adults With Obesity: The SURMOUNT-4 Randomized Clinical Trial
- **Yazarlar / yıl / dergi:** Aronne LJ, Sattar N, Horn DB, Bays HE, Wharton S, Lin WY, Ahmad NN, Zhang S, Liao R, Bunck MC, Jouravskaya I, Murphy MA, SURMOUNT-4 Investigators / 2023-çevrimiçi, 2024-basılı / JAMA 331(1):38–48
- **DOI / PMID:** 10.1001/jama.2023.24945 / PMID 38078870 (registry: NCT04660643; PMCID PMC10714284)
- **Tam metne erişildi mi:** evet (repo detay kaydı `2024-surmount4-kesinti-mekanizma.md`: PMC tam metin + Tablo 1–3 + Fig 1–2 + Supplement eFig/eTab başlık ve metin-içi atıfları, 2026-11-04)
- **Supplement okundu mu:** evet (ayrı detay kaydında; bu turda yeniden açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197 — köprü kaydı, sayı tekrarı yok)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #25). Sayılar için ayrı detay kaydına bakılır; bu kayıt yalnızca VA-197 plato-sorusunu yanıtlar.

## SINIFLANDIRMA
- **D kodu:** D2 (insan, randomize-withdrawal RKÇ; kilo klinik tartıyla objektif; alım/EE objektif ölçülmedi — ayrı detay kaydından)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = tirzepatid MTD 10 veya 15 mg QW SC ; insanda ölçülen aralık = aynı (onaylı terapötik doz) ; oran = 1 kat
- **İlgili katman(lar):** L2 (bırakma-sonrası kilo-seyri)
- **İlgili hipotez kartı/kartları:** VA-197 (plato-mekaniği)
- **Rakip model bağlantısı:** M-EBM (alım-rebound bağlamı; EE-kompanzasyonu bu kaynaktan test edilemez)

## TASARIM
- **Model sistemi:** insan; diyabetsiz, BMI ≥30 veya ≥27 + ≥1 komplikasyon; randomize set ort. yaş 48, %70,6 kadın, ort. bazal kilo 107,3 kg (ayrı detay kaydı §TASARIM)
- **n:** toplam 783 lead-in'e giren ; randomize 670 (devam 335 / plasebo 335)
- **Süre:** 36 hf açık-etiket lead-in + 52 hf çift-kör randomize-withdrawal (36→88. hf)
- **Maruziyet / müdahale:** tirzepatid MTD devam vs eşleşen plasebo + her iki kolda yaşam-tarzı danışmanlığı (reçete, ölçüm değil)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo + aynı yaşam-tarzı
- **Randomizasyon:** var (1:1, tabakalı) · **Körleme:** katılımcı var / uygulayıcı var / analiz var
- **Birincil sonlanım (önceden belirlenmiş):** 36→88. hf % kilo değişimi
- **Ölçüm yöntemi:** klinik tartı + mezura + laboratuvar + PRO. Alım (ad-libitum/koğuş) ve harcama (DLW/oda/RMR) ÖLÇÜLMEDİ
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT04660643; alım/EE sonlanımı protokole de konulmadı (tasarımda yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (bu turda tablo doldurulmadı — sayılar ayrı detay kaydındadır, tekrar yazılmadı) | — | — | — | — | — | `2024-surmount4-kesinti-mekanizma.md` Fig 2 + Tab 2 + Suppl eFig 2A/eTab 3 |

- **Dağılım ölçüsü:** ayrı detay kaydında (Fig 2 = ort. ± %95 CI; Tab 2 = LS-mean %95 CI)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) ayrı detay kaydında (0. hf 107,3 kg; 36. hf ~85,2 kg)
- **Doz–yanıt (K4):** değerlendirilemez (çift-körde doz ayarlaması yasak)
- **Zaman seyri:** plasebo-kolda 36→64. hf +10,0 puan, 64→88'e +4,0 puan daha (Tab 2'den türetildi, ayrı detay kaydı) — 52-hf penceresinde monoton yükseliş, plato YOK
- **Etki büyüklüğü (standardize):** raporlanmadı (ayrı detay kaydı)
- **Dropout / kayıp veri:** 600/670 (%89,6) tamamladı (ayrı detay kaydı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** eFig 6 waterfall 0→88 % değişim (saf 36→88 geri-alım waterfall'u ana makalede YOK — ayrı detay kaydı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Plasebo-kolu 52 hf boyunca monoton geri-kazanır (+14,0 puan treatment-regimen); geri-alımın ~2/3'ü ilk 28 haftada toplanır ama eğri 88. hfda hâlâ yükselmektedir — pencere-içi plato YOKTUR. Devam-kolu ayrıca −5,5 puan kaybeder (idame-platosu da bu pencerede gözlenmez).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Yavaşlama ≠ plato — 64→88 arası hız düşüşü yeni bir denge-noktası kanıtı değildir; alım-vs-EE ayrımı bu denemeyle YAPILAMAZ (her iki ölçüm de yok).
- **Plato-mekaniği değerlendirmesi (VA-197):** TAŞIMIYOR — bırakma-sonrası eğri 52-hf penceresinde plato-mekaniği (alım-sabitlenmesine bağlı yataylaşma) göstermez; monoton bazale-dönüş paternidir. Bireysel heterojenite (eFig 3 kümülatif, eFig 5 box-plot) grup-ortalaması plato-hükmünü geçersiz kılar.
- **Nedensellik etiketi (K6):** KATKILI (kesinti → regain, randomize-çekilme) · **Gerekçe:** 36. hfada randomize ilaç-çekilmesi regain'i üretti; ancak alım-vs-EE yolu ölçülmediği için mekanizma etiketi VERİLEMEZ
- **Ters nedensellik kontrolü (K7):** kısmen — run-in-tolere-seçilimi + öngördürücü-tabaka yokluğu (ayrı detay kaydı)
- **İnsana çeviri mesafesi:** doğrudan insan RKÇ; mesafe POPÜLASYONDA (diyabetsiz, %71 kadın, %80 Beyaz, run-in-seçilimi)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Withdrawing tirzepatide led to substantial regain; continued treatment maintained and augmented reduction; obesity is chronic, long-term treatment needed."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** kilo-trajektorisi iddiası UYUMLU; alım-mekanizması cümlesi bu denemenin ölçümü DEĞİL (ref-çaprazı ayrı denemeler)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** alım/harcama/DXA sonlanımı YOK; run-in-tolere-seçilimi (%11 elendi)
- **İstatistik sorunları:** hiyerarşi-dışı destekleyiciler eksploratuvar; saf 36→88 waterfall tablolaşmadı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Eli Lilly sponsor (tasarım/analiz/yazımda yer aldı)
- **Tekrarlanabilirlik (K10):** MAINTAIN (KAYIT 3) tasarım-tekrarı sayılır — molekül-içi, ayrı kayıt

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satırı Stage-3'te — bu dosya iddia YAZMAZ)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Bırakma-sonrası 52 hfda yeni plato kurulur" (eğri monoton; zayıflar)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** KAYIT 2 (Horn post-hoc, regain-tabakalı kardiyometabolik); KAYIT 3 (MAINTAIN, doz-düşürme idamesi)
- **Açtığı veri açığı:** kesinti-kohortunda alım-vs-EE ayrışımı (DLW/ad-libitum + RMR) + geri-alım öngördürücü-tabakası

---

# KAYIT 2 — SURMOUNT-4 post-hoc regain-tabakası, Horn 2026 (PMID 41284285) [ÇEKİRDEK KANIT — Fig-doğrulamalı]

## KÜNYE
- **Başlık:** Cardiometabolic Parameter Change by Weight Regain on Tirzepatide Withdrawal in Adults With Obesity: A Post Hoc Analysis of the SURMOUNT-4 Trial
- **Yazarlar / yıl / dergi:** Horn DB, Linetzky B, Davies MJ, Laffin LJ, Wang H, Murphy MA, Zimner-Rapuch S, Lau E, Arad AD, Lee CJ / 2026 (çevrimiçi 24-Kas-2025) / JAMA Intern Med 186(2):157–167
- **DOI / PMID:** 10.1001/jamainternmed.2025.6112 / PMID 41284285 (PMCID PMC12645400; registry NCT04660643)
- **Tam metne erişildi mi:** evet (PMC OA; Results + Table 1–2 + Fig 1–3 başlık/açıklama + eFigure 2 waterfall atfı metinden doğrulandı; supplement eFig/eTab metin-içi atıflardan, dosyaları açılmadı)
- **Supplement okundu mu:** hayır (Suppl 2 eFig 1 akış + eFig 2 waterfall + eFig 3–6 tüm-dönem eğrileri + eTab 1–2 — AÇILMADI, Fig-borcu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #3). Tam-metin Fig/Tab doğrulaması YAPILDI.

## SINIFLANDIRMA
- **D kodu:** D2 — **TAVANLI.** Gerekçe: ana RCT'nin post-hoc alt-kümesi (plasebo-kolu, ≥%10 kaybedenler); regain-kategorisi randomize DEĞİL (gözlemsel tabaka); kilo-sonlanımı objektif tartı
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = tirzepatid MTD 10/15 mg QW (lead-in; %94,8'i 15 mg) ; insanda ölçülen aralık = aynı ; oran = 1 kat. NOT: E1 ilaç-maruziyetine aittir; regain-kategorisi doz kavramı taşımaz
- **İlgili katman(lar):** L2 (bırakma-sonrası kilo-seyri + kardiyometabolik geri-dönüş)
- **İlgili hipotez kartı/kartları:** VA-197 (plato-mekaniği)
- **Rakip model bağlantısı:** M-EBM (kardiyometabolik geri-dönüş kilo-regain'e bağlı; alım/EE yolu ölçülmedi)

## TASARIM
- **Tasarım notu:** POST-HOC gözlemsel tabakalama (SURMOUNT-4 plasebo-kolunda ≥%10 kaybedenler, n=308; regain-derecesine göre 4 kategori: <%25 / %25–<50 / %50–<75 / ≥%75; payda = 0→36. hf kaybı)
- **Model sistemi:** insan; SURMOUNT-4 plasebo-kolu alt-kümesi; 219 kadın (%71,1) / 89 erkek; yaş 47,1 ± 12,2; 0. hf kilo 106,7 ± 23,1 kg, BKİ 38,4 ± 7,0
- **n:** toplam 308 (kategori: 54 / 77 / 103 / 74) ; **biyolojik replikat** 308 insan / teknik replikat yok
- **Süre:** 36 hf lead-in (tirzepatid) + 52 hf withdrawal-izlemi (36→88. hf); analiz Şub-2024–Mar-2025
- **Maruziyet / müdahale:** YOK (gözlemsel tabaka; herkes plaseboya geçti + yaşam-tarzı sürdü)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kategori-içi karşılaştırma (<%25 referans-benzeri); kovaryat: 0. hf + 36. hf değeri, ülke, cinsiyet, MTD
- **Randomizasyon:** yok (tabaka randomize değil; ana randomizasyon plasebo-koluna idi) · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (ana çalışma çift-kördü; post-hoc analiz körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** YOK (post-hoc; sonlanımlar: 36→88. hf kardiyometabolik değişimler)
- **Ölçüm yöntemi:** tartı + mezura + KB + lipitler + HbA1c/FSG/insülin + HOMA2-IR/HOMA2-B (log-dönüşümlü: lipit/insülin/HOMA). Alım/EE ÖLÇÜLMEDİ
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT04660643 (ana çalışma); post-hoc ön-kayıtsız — keşifsel yorumlanır

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | <%25 regain (n=54) | %25–<50 (n=77) | %50–<75 (n=103) | ≥%75 (n=74) | p (kategoriler-arası) | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Dağılım (88. hf) | 54 (%17,5) | 77 | 103 | 74 | — (≥%25: 254, %82,5; ≥%50: ~1/2; ≥%75: ~1/4; >%100 regain: ~%9; kilo-vermeye-devam: ~%4) | Results-metni + eFig 2 atfı |
| Kilo % değişim 36→88 | +3,2 (+1,8/+4,6) | +11,7 (+10,5/+12,9) | +18,5 (+17,1/+19,9) | +22,9 (+20,9/+24,9) | p<,001 | Tab 2 + Fig 1 |
| BKİ değişim 36→88 | +0,9 (+0,5/+1,3) | +3,3 (+2,9/+3,7) | +5,1 (+4,7/+5,5) | +6,9 (+6,3/+7,5) | p<,001 | Tab 2 + Fig 1 |
| Bel-çevresi 36→88 (cm) | +0,8 (−1,0/+2,6) [36. hfaya göre n.s.] | +5,4 (+4,0/+6,8) | +10,1 (+8,9/+11,3) | +14,7 (+12,7/+16,7) | p<,001 | Tab 2 + Fig 1 |
| Sistolik KB 36→88 (mmHg) | +6,8 (+3,9/+9,7) | +7,3 (+4,8/+9,8) | +9,6 (+7,1/+12,1) | +10,4 (+8,0/+12,8) | p=,002 | Tab 2 + Fig 2 |
| Diyastolik KB 36→88 (mmHg) | +2,8 (+0,6/+5,0) | +1,6 (−0,2/+3,4) | +3,9 (+2,1/+5,7) | +4,3 (+2,5/+6,1) | p<,001 | Tab 2 + Fig 2 |
| non-HDL % değişim 36→88 | −0,4 (−7,3/+6,5) [n.s.] | +1,6 (−2,3/+5,5) | +8,4 (+3,9/+12,9) | +10,8 (+5,3/+16,3) | — (kategoriler-arası test yok) | Tab 2 |
| Trigliserit % değişim 36→88 | +5,5 (−6,7/+17,7) [n.s.] | +5,3 (−2,7/+13,3) | +29,6 (+20,2/+39,0) | +18,9 (+8,7/+29,1) | — | Tab 2 |
| HDL % değişim 36→88 | +19,7 (+13,8/+25,6) | +16,7 (+12,6/+20,8) | +13,6 (+9,7/+17,5) | +13,4 (+9,3/+17,5) | — (tümü 36. hfaya göre anlamlı ↑) | Tab 2 |
| HbA1c değişim 36→88 (puan) | +0,14 (+0,06/+0,22) | +0,15 (+0,09/+0,21) | +0,27 (+0,21/+0,33) | +0,35 (+0,29/+0,41) | p<,001 | Tab 2 + Fig 3 |
| Açlık-glukoz 36→88 (mg/dL) | +3,8 (+1,6/+6,0) | +6,9 (+5,1/+8,7) | +9,2 (+7,0/+11,4) | +9,0 (+7,0/+11,0) | p<,001 | Tab 2 + Fig 3 |
| Açlık-insülin % değişim 36→88 | −4,0 (−20,7/+12,7) [n.s.] | +15,4 (+2,3/+28,5) | +46,2 (+29,5/+62,9) | +26,3 (+9,6/+43,0) | — | Tab 2 + Fig 3 |
| Lead-in kaybı 0→36 (% değişim) | −23,6 ± 7,2 | −23,4 ± 6,3 | −22,6 ± 6,1 | −18,3 ± 5,7 | p<,001 (daha-az-başlangıç-kaybı → daha-fazla-regain) | Tab 2 |
| 88. hfda bazale-dönüş | bazal-altı korundu (bel/SBP/lipit/HbA1c/insülin) | bazal-altı korundu | kısmi dönüş | ≥%75 grubunda kardiyometabolik bazal-değerlere döndü | — | Results-metni + eFig 3–6 atfı |

- **Dağılım ölçüsü:** Tab 2 = LS-mean (%95 CI); Tab 1 bazal = ort. (SD); lipit/insülin/HOMA log-dönüşümlü % değişim
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 0. hf 106,7 ± 23,1 kg; 36. hf 83,6 ± 20,4 kg (kategori: 85,1 / 82,7 / 80,2 / 88,1 kg)
- **Doz–yanıt (K4):** doz basamağı yok (tek MTD havuzu; regain-kategorisi doz DEĞİL)
- **Zaman seyri:** Fig 1–3 tabakalı zaman-eğrileri (0→36 düşüş, 36→88 yükseliş); hız-sabiti RAPORLANMADI
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** 266/308 (%86,4) 88. hf gözlenen kilo; kayıp 88. hf kilosu MMRM-tahmini (ülke/cinsiyet/MTD/0.+36. hf düzeltmeli); ITT/per-protocol belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** eFigure 2 waterfall (bireysel-%-regain) + eFig 3–6 tüm-dönem (0→88) eğrileri AÇILMADI — Fig-borcu (hücre-değerleri okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) Withdrawal-sonrası regain-derecesi kardiyometabolik geri-dönüşü dozlar: <%25 grubunda bel/trigliserit/non-HDL/insülin 36. hfa göre ANLAMLI DEĞİŞMEDİ; ≥%25'te geri-dönüş başlar, ≥%75'te bazal-değerlere dönülür. (ii) Başlangıç-kaybı-az olan daha çok geri-alıyor (−18,3 vs −23,6 puan, p<,001) — bitis-fenotipi öngörülebilirliği ipucu. (iii) HDL TÜM kategorilerde 36. hfaya göre YÜKSEK kaldı (kilo-regain'den bağımsız HDL-kalıcılığı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Regain-kategorisi randomize DEĞİL — "regain kardiyometabolik bozulmaya NEDEN OLDU" okunamaz (eş-zamanlı korelasyon + başlangıç-kaybı karıştırıcısı). (ii) eFig-waterfall hücreleri açılmadan bireysel bitis-nedeni dağılımı KURULAMAZ. (iii) Alım-vs-EE ayrımı YOK.
- **Plato-mekaniği değerlendirmesi (VA-197):** TAŞIMIYOR — Fig 1–3'te DÖRT tabaka da 36→88 penceresinde monoton yükselir (<%25 tabakası bile kilo +%3,2'de ve anlamlı >0); hiçbir tabakada yataylaşma/plato-kırılımı yoktur. Gözlenen, MAGNİTÜD heterojenitesidir (<%25 ≈ korunmuş, ≥%75 ≈ bazale-dönmüş), ŞEKİL heterojenitesi (plato-kuran vs kurmayan fenotip) DEĞİLDİR. HDL-kalıcılığı plato-mekaniği sayılmaz (lipit-spesifik ayrışma, kilo-eğrisi monoton).
- **Nedensellik etiketi (K6):** KORELE (gözlemsel tabaka, keşifsel; çoklu-karşılaştırma kontrolsüz) · **Gerekçe:** zaman-sırası var ama tabaka randomize değil, başlangıç-kaybı karıştırıcısı mevcut
- **Ters nedensellik kontrolü (K7):** uygulanabilir ama yapılmamış; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** doğrudan insan RCT-alt-kümesi; mesafe SEÇİLİMDE (≥%10 kaybedenler, %71 kadın, %82 Beyaz)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "≥%25 regain most participants within 1 year; greater reversal of cardiometabolic improvements vs maintainers; underscores importance of continued treatment."
- **Veriyle uyumlu mu:** evet (kısmi) · **Fark nerede:** "%25 eşiği klinik-anlamlılık" cümlesi dış-referanslıdır (bu çalışmanın ölçümü değil); devam-tedavisi önerisi bu post-hoc'un randomize-karşılaştırması DEĞİLDİR (devam-kolu analize alınmadı)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** post-hoc + tabaka randomize değil; tek-kol (plasebo) analizi — devam-koluyla KARŞILAŞTIRMA YOK; alım/EE/vücut-kompozisyonu YOK; supplement-eFig'ler açılmadı
- **İstatistik sorunları:** keşifsel, çoklu-sonlanım düzeltmesiz; lipit/insülin kategoriler-arası testi YOK; MMRM-imputasyon varsayımlı (kayıp-rastgele)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Eli Lilly sponsor (tasarım/analiz/yazım/onay + veto-hakkı-yok beyanı); 6 yazar Lilly çalışanı/hissedarı
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok (bu dosyada); MAINTAIN plasebo-kolu dolaylı zemin olabilir (ayrı kayıt)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satırı Stage-3'te — bu dosya iddia YAZMAZ)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Bırakma-sonrası 1 yılda yeni kilo-platosu kurulur" (dört tabakada da monoton yükseliş); "<%25 regain kardiyometabolik-nötrdür" İDDİA EDİLEMEZ AMA bel/lipit/insülin-nötrlüğü not edildi (SBP/HbA1c/FSG'de geri-dönüş <%25'te bile var)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Supplement 2 eFigure 2 (waterfall-hücreleri) + eFig 3–6 (0→88 eğrileri) — Fig-borcu kapatılınca
- **Açtığı veri açığı:** başlangıç-kaybı-azlığına göre tabakalı öngörücü-model + alım/EE ayrışımı

---

# KAYIT 3 — SURMOUNT-MAINTAIN, Horn 2026 (PMID 42119587) [TASLAK — tam-metin yok, Fig-borcu]

## KÜNYE
- **Başlık:** Tirzepatide for maintenance of bodyweight reduction in people with obesity in the USA (SURMOUNT-MAINTAIN): a multicentre, double-blind, randomised, placebo-controlled trial
- **Yazarlar / yıl / dergi:** Horn DB, Aronne LJ, Wharton S, Bays HE, le Roux CW, Srinath R, Gomez-Valderas E, Arad AD, Das S, Dunn JP, Ribeiro A, Glass LC, Lee CJ / 2026 / Lancet
- **DOI / PMID:** 10.1016/s0140-6736(26)00656-2 / PMID 42119587 (registry: NCT06047548)
- **Tam metne erişildi mi:** hayır (paywalled; inPMC=N, isOpenAccess=N → yalnızca abstract + registry-özeti okundu → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #21; "SURMOUNT-MAINTAIN" başlıkta SURMOUNT-ailesi terimiyle eşleşti).

## SINIFLANDIRMA
- **D kodu:** D1 (insan, çift-kör randomize idame RKÇ — abstract-beyanı; Fig-doğrulaması YOK)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = tirzepatid MTD (10/15 mg) devam vs 5 mg-düşürme vs plasebo ; insanda ölçülen aralık = aynı ; oran = 1 kat (abstract-beyanı)
- **İlgili katman(lar):** L2
- **İlgili hipotez kartı/kartları:** VA-197
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Tasarım notu:** Faz-3b, 112-hf (60-hf açık-etiket kilo-verme + 52-hf çift-kör idame), 3:3:2 randomizasyon (MTD-devam / 5 mg-düşürme / plasebo); 84. hftan itibaren >%50-regain'de kurtarma-tirzepatidi (abstract-beyanı)
- **Model sistemi:** insan; ABD 20 merkez; BKİ ≥30 veya ≥27 + komorbidite; başarısız-diyet öyküsü; yaş 46,6 ± 13,0; %65 kadın; bazal 113,8 ± 27,0 kg, BKİ 40,1 ± 8,1 (abstract-beyanı)
- **n:** toplam 441 lead-in'e giren ; randomize 378 (MTD 140 / 5 mg 144 / plasebo 94) ; idame-dönemi doz-alan 372 ; tamamlayan 345 (%91)
- **Süre:** 60 hf lead-in + 52 hf idame (toplam 112 hf); kayıt Eyl-2023–Oca-2026
- **Maruziyet / müdahale:** tirzepatid MTD-devam vs 5 mg-düşürme vs plasebo (abstract-beyanı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo-kolu (abstract-beyanı)
- **Randomizasyon:** var (3:3:2) · **Körleme:** çift-kör (abstract-beyanı)
- **Birincil sonlanım (önceden belirlenmiş):** bazalden 112. hfaya % kilo değişimi (modified treatment-regimen estimand; kurtarma-tirzepatidi "yarar-görmedi" varsayımı — abstract-beyanı)
- **Ölçüm yöntemi:** tartı (abstract-beyanı); alım/EE ölçümü abstract'ta BELİRTİLMEDİ — Fig-borcu
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT06047548; protokol/SAP uyumu değerlendirilemedi (tam-metin yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (tam-metin yok — tablo boş; sayılar UYDURULMADI) | — | — | — | — | — | Fig-borcu |

- **Dağılım ölçüsü:** belirtilmemiş (tam-metin yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) abstract-beyanı: 113,8 ± 27,0 kg (tam-metin doğrulanmadı)
- **Doz–yanıt (K4):** 3 kol (MTD / 5 mg / plasebo) — Fig-doğrulaması YOK
- **Zaman seyri:** raporlanmadı (tam-metin yok)
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** 345/378 (%91) tamamladı (abstract-beyanı); kayıp-veri yöntemi bilinmiyor
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** TÜM Fig/Tab — Fig-borcu
- **ABSTRACT-SEVİYESİ ON-NOT (veri değil, iddia üretmez):** bazal→112. hf model-tahmini: MTD −%21,9 (%95 CI −23,5/−20,3; ETD −%12,0); 5 mg −%16,6 (ETD −%6,6); plasebo −%9,9; p<,0001 tüm karşılaştırmalar. ≥%50-regain'de kurtarma-alan: MTD 11/138 (%8), 5 mg 35/142 (%25), plasebo 60/90 (%67). GI yan-etkiler (hafif-orta, eskalasyon-dönemi).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** TAM-METİN YOK — hüküm kurulamaz (TASLAK).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Abstract-yüzdeleri VERİ sayılmaz; kurtarma-tirzepatidi (%67 plasebo-kolunda) plasebo-eğrisini YUKARI-yanlı konfunde eder — "plasebo −%9,9'da plato kurdu" OKUNAMAZ.
- **Plato-mekaniği değerlendirmesi (VA-197):** DEĞERLENDİRİLEMEDİ (Fig-borcu) — ancak tasarım plato-sorusuna ELVERİŞLİDİR: 5 mg-düşürme kolu (−%16,6) MTD (−%21,9) ile plasebo (−%9,9) arasında doz-sıralı idame gösterirse, bu "doz-bağımlı idame" paternidir, "bırakma-sonrası plato" kanıtı DEĞİLDİR. Tam-metin eğri-şekli (monoton mu / yaylanan mı) + kurtarma-sansürlü duyarlılık + bireysel-dağılım açılmadan VA-197 hükmü VERİLEMEZ.
- **Nedensellik etiketi (K6):** VERİLEMEZ (TASLAK) · **Gerekçe:** tam-metin + Fig yok
- **Ters nedensellik kontrolü (K7):** uygulanabilirliği bilinmiyor
- **İnsana çeviri mesafesi:** insan RKÇ (ABD); genelleme tam-metinle değerlendirilir

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Continuing MTD maintained reduction; reducing to 5 mg might provide valuable alternative to discontinuation; ongoing therapy important for long-term management."
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** tam-metin + eğri + kurtarma-duyarlılığı görülmeden uyum-hükmü YOK

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** bu turda değerlendirilemedi (tam-metin yok); kurtarma-tasarımı (%67 plasebo-kurtarma) birincil-estimand varsayımlı — duyarlılık Fig-borcu
- **İstatistik sorunları:** modified treatment-regimen estimand varsayımı ("kurtarma-yarar-görmedi") + efficacy-estimand destekleyici — tam-metinle doğrulanmalı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Eli Lilly fonlu (abstract-beyanı)
- **Tekrarlanabilirlik (K10):** SURMOUNT-4'ün molekül-içi tasarım-tekrarı sayılabilir (60-hf lead-in + 52-hf idame) — tam-metinle doğrulanmalı

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — TASLAK iddia taşımaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin (Fig: 0→112 eğrileri MTD/5 mg/plasebo ± kurtarma-işaretli; Tab: kardiyometabolik + PRO; Supplement: kurtarma-duyarlılık + bireysel-dağılım)
- **Açtığı veri açığı:** doz-düşürme idame eğri-şekli + kurtarma-sansürlü regain-hızı + alım/EE

---

# KAYIT 4 — Marchetti 2026 sistematik derleme (PMID 42941232) [TASLAK — tam-metin açılmadı, Fig-borcu]

## KÜNYE
- **Başlık:** Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 Receptor Agonists: A Systematic Review
- **Yazarlar / yıl / dergi:** Marchetti M, Campisano G, Paragliola RM, Francomano D, Cipolloni V, Conforti A / 2026 / Metabolites
- **DOI / PMID:** 10.3390/metabo16100757 / PMID 42941232 (PMCID PMC13707256, OA)
- **Tam metne erişildi mi:** hayır (OA olmasına rağmen bu turda tam-metin AÇILMADI → yalnızca Europe PMC abstract okundu → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #1).

## SINIFLANDIRMA
- **D kodu:** D0 (sistematik derleme — birincil kanıt değil; anlatısal sentez, havuz-tahmini YOK — abstract-beyanı)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = derleme (ilaç-karışık havuz; doz kavramı uygulanamaz)
- **İlgili katman(lar):** L2
- **İlgili hipotez kartı/kartları:** VA-197
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Tasarım notu:** PRISMA-2020 sistematik derleme; PubMed/MEDLINE + Europe PMC + ClinicalTrials.gov (başlangıç→Eyl-2026) + sitasyon-taraması; dahil: bırakma-sonrası ≥12-hf kilo/kardiyometabolik ölçen birincil çalışmalar VEYA idame-stratejisi test edenler; RoB 2 / ROBINS-I (abstract-beyanı); uyumsuz-estimand nedeniyle HAVUZ-TAHMİNİ YOK (anlatısal sentez)
- **Model sistemi:** insan; fazla-kilolu/obez yetişkinler (±T2DM); 18 rapor / 16 çalışma-ailesi (abstract-beyanı)
- **n:** toplam belirtilmemiş (abstract'ta yok — Fig-borcu)
- **Süre:** ≥12-hf bırakma-sonrası izlem (değişken; abstract-beyanı)
- **Maruziyet / müdahale:** heterojen (semaglutid/tirzepatid/liraglutid/dulaglutid kesintileri + idame-stratejileri; abstract-beyanı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** çalışma-içi (abstract-beyanı)
- **Randomizasyon:** karışık (RKÇ + non-RKÇ havuzu) · **Körleme:** __ (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** bırakma-sonrası kilo/kardiyometabolik (abstract-beyanı)
- **Ölçüm yöntemi:** birincil çalışmalara bağlı (bu turda doğrulanmadı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) değerlendirilemedi

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (tam-metin açılmadı — tablo boş; sayılar UYDURULMADI) | — | — | — | — | — | Fig-borcu |

- **Dağılım ölçüsü:** bilinmiyor
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bilinmiyor
- **Doz–yanıt (K4):** değerlendirilemedi (ilaç-karışık havuz)
- **Zaman seyri:** değerlendirilemedi (tam-metin yok)
- **Etki büyüklüğü (standardize):** havuz-tahmini YOK (abstract-beyanı)
- **Dropout / kayıp veri:** değerlendirilemedi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** TÜM Fig/Tab — Fig-borcu
- **ABSTRACT-SEVİYESİ ON-NOT (veri değil, iddia üretmez):** STEP-4'te plaseboya-geçişte 48 hfda +%6,9; SURMOUNT-4'te 52 hfda +%14,0; STEP-1 extension'da 1 yılda 11,6 puan (önceki kaybın ~2/3'ü) + kardiyometabolik bazale-dönüş; gerçek-dünya tahminleri daha-küçük/değişken (reçete-türetilmiş kesinti, kayıp-kilo, yeniden-başlama karıştırıcıları); idame-kanıtı seyrek (1 RKÇ egzersiz + liraglutid: +5,1 kg-fark; 1 küçük pilot sitagliptin+metformin).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** TAM-METİN AÇILMADAN hüküm YOK (TASLAK).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Abstract-yüzdeleri VERİ sayılmaz; ilaç-karışık havuz molekül-özgü (K12e-benzeri) plato-hükmü ÜRETEMEZ.
- **Plato-mekaniği değerlendirmesi (VA-197):** DEĞERLENDİRİLEMEDİ (Fig-borcu) — abstract-ön-notu düzeyinde: anlatılan patern "bırakınca monoton geri-alım + kardiyometabolik geri-dönüş"tür; hiçbir çalışmada bırakma-sonrası YENİ PLATO kurulduğu raporlanmıyor (tam-metinle doğrulanmalı). İdame-stratejisi kanıtı (egzersiz-RKÇ) VA-197'nin değil, ayrı idame-sorusunun konusudur.
- **Nedensellik etiketi (K6):** VERİLEMEZ (TASLAK)
- **Ters nedensellik kontrolü (K7):** bilinmiyor
- **İnsana çeviri mesafesi:** insan derlemesi; heterojenite yüksek (ilaç/süre/estimand uyumsuzluğu — abstract-beyanı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Weight regain is frequent after stopping GLP-1-based therapy, magnitude varies by drug/design; maintenance strategies incompletely characterized." (kırpılmış abstract-sonu)
- **Veriyle uyumlu mu:** değerlendirilemedi (tam-metin yok)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** bu turda değerlendirilemedi; ilaç-karışık havuz (abstract-beyanı) molekül-özgü hükmü engeller
- **İstatistik sorunları:** havuz-tahmini YOK (uygun — heterojenite beyanı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bilinmiyor (tam-metin yok)
- **Tekrarlanabilirlik (K10):** değerlendirilemedi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — TASLAK)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin (Tab: 18 rapor × kesinti-tasarım/regain-hızı; Fig: varsa trajektori-panelleri; RoB-tabloları)
- **Açtığı veri açığı:** SURMOUNT-4/STEP-4'e özgü bireysel-eğri hız-sabitleri (derlemede yok)

---

# KAYIT 5 — Gibble 2025 SURMOUNT-4 HRQoL (PMID 40903801) [TASLAK — tam-metin açılmadı, Fig-borcu]

## KÜNYE
- **Başlık:** Tirzepatide Associated With Improved Health-Related Quality of Life in Adults With Obesity or Overweight in SURMOUNT-4
- **Yazarlar / yıl / dergi:** Gibble TH, Cao D, Murphy M, Jouravskaya I, Liao B, Bays HE / 2025 / Obesity
- **DOI / PMID:** 10.1002/oby.70011 / PMID 40903801 (PMCID PMC12559773, OA)
- **Tam metne erişildi mi:** hayır (bu turda AÇILMADI → yalnızca abstract → **TASLAK**)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #5).

## SINIFLANDIRMA
- **D kodu:** D2 (SURMOUNT-4 post-hoc PRO analizi — abstract-beyanı; Fig-doğrulaması YOK)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = tirzepatid MTD (abstract-beyanı) ; oran = 1 kat
- **İlgili katman(lar):** L2 (PRO-seyri; kilo-mekaniği DEĞİL)
- **İlgili hipotez kartı/kartları:** VA-197 (yan-sonlanım)
- **Rakip model bağlantısı:** — (PRO, mekanizma-ekseni taşımaz)

## TASARIM
- **Model sistemi:** insan; SURMOUNT-4 MTD-ulaşanlar (N=670) → 1:1 devam/plasebo → 88. hf; PRO: SF-36v2 + IWQOL-Lite-CT + EQ-5D-5L (abstract-beyanı)
- **n:** toplam 670 (abstract-beyanı) ; grup başına 335/335 (ana çalışma)
- **Süre:** 36 hf lead-in + 52 hf idame/withdrawal (abstract-beyanı)
- **Maruziyet / müdahale:** devam-tirzepatid vs plasebo (abstract-beyanı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo-kolu
- **Randomizasyon:** var (ana çalışma) · **Körleme:** __ (PRO-toplamada körlük tam-metinle doğrulanmalı)
- **Birincil sonlanım (önceden belirlenmiş):** PRO-değişimleri (post-hoc; abstract-beyanı)
- **Ölçüm yöntemi:** SF-36v2 / IWQOL-Lite-CT / EQ-5D-5L (abstract-beyanı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT04660643 (ana çalışma); post-hoc ön-kayıtsız görünüyor — tam-metinle doğrulanmalı

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (tam-metin açılmadı — tablo boş; sayılar UYDURULMADI) | — | — | — | — | — | Fig-borcu |

- **Dağılım ölçüsü:** bilinmiyor
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bilinmiyor
- **Doz–yanıt (K4):** değerlendirilemedi
- **Zaman seyri:** değerlendirilemedi
- **Etki büyüklüğü (standardize):** bilinmiyor
- **Dropout / kayıp veri:** bilinmiyor
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** TÜM Fig/Tab (PRO-eğrileri + regain-kategorili PRO) — Fig-borcu
- **ABSTRACT-SEVİYESİ ON-NOT (veri değil):** lead-in'de PRO-iyileşmesi; devam-kolunda korundu, plasebo-kolunda kötüleşti; daha-fazla-kilo-veren ve bazal-fiziksel-kısıtlıda sayısal-daha-iyi PRO; plaseboda daha-fazla-regain ↔ daha-kötü PRO.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** TASLAK — hüküm yok.
- **Ne göstermiyor:** PRO-seyri kilo-mekaniği (alım/EE) kanıtı DEĞİLDİR; regain-kategorili PRO korelasyonu nedensellik taşımaz.
- **Plato-mekaniği değerlendirmesi (VA-197):** DEĞERLENDİRİLEMEDİ (Fig-borcu) — PRO-kötüleşmesinin regain-magnitüdünü izlemesi beklenir; eğri-ŞEKLİ (plato) sorusunu yanıtlamaz. VA-197'ye katkısı yalnızca "regain klinik-anlamlıdır" zeminidir.
- **Nedensellik etiketi (K6):** VERİLEMEZ (TASLAK)
- **Ters nedensellik kontrolü (K7):** bilinmiyor
- **İnsana çeviri mesafesi:** insan; PRO-kültür/dil uyarlaması tam-metinle değerlendirilir

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Continued tirzepatide maintained HRQoL improvement; withdrawal worsened PROs."
- **Veriyle uyumlu mu:** değerlendirilemedi (tam-metin yok)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** post-hoc PRO; çoklu-PRO çoklu-karşılaştırma tam-metinle doğrulanmalı
- **İstatistik sorunları:** bilinmiyor (tam-metin yok)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yazarlarda Lilly-çalışanı var (Murphy M) — tam-metin COI ile doğrulanmalı
- **Tekrarlanabilirlik (K10):** değerlendirilemedi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — TASLAK)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin (Fig: PRO-zaman-eğrileri; Tab: regain-kategorili PRO-değişimleri ± dağılım)
- **Açtığı veri açığı:** PRO-regain eş-zamanlılığı (mekanizma DEĞİL)

---

# KAYIT 6 — Quimbayo-Cifuentes 2026 editoryal (PMID 41909366) [TASLAK — birincil veri yok]

## KÜNYE
- **Başlık:** Weight Regain After GLP-1-Based Therapy Discontinuation: Failure, Physiology, or Follow-Up Gap
- **Yazarlar / yıl / dergi:** Quimbayo-Cifuentes AF / 2026 / Cureus
- **DOI / PMID:** 10.7759/cureus.104259 / PMID 41909366 (PMCID PMC13031337, OA)
- **Tam metne erişildi mi:** kısmen (Europe PMC abstract okundu; tam-metin bu turda AÇILMADI → birincil-veri taraması YOK → **TASLAK**)
- **Supplement okundu mu:** hayır (yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #2).

## SINIFLANDIRMA
- **D kodu:** D0 — **TAVAN.** Gerekçe: görüş/editoryal; birincil ölçüm YOK
- **E kodu:** E4 · **Gerekçe:** doz kavramı uygulanamaz
- **İlgili katman(lar):** L2 (yorum), L4 (set-point hipotezi — ölçülmedi)
- **İlgili hipotez kartı/kartları:** VA-197 (hipotez-kaynağı olarak)
- **Rakip model bağlantısı:** M-EBM (homeostatik-savunma çerçevesi — ölçülmedi)

## TASARIM
- **Model sistemi:** yok (birincil-deney yok; STEP-4 + SURMOUNT-4'e atıf)
- **n:** yok
- **Süre:** yok ("tipik olarak 1 yılda hızlı regain" — abstract-cümlesi, veri DEĞİL)
- **Maruziyet / müdahale:** yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** yok · **Körleme:** __
- **Birincil sonlanım (önceden belirlenmiş):** yok
- **Ölçüm yöntemi:** yok (sarkopenik-obezite / yağsız-kütle iddiası için vücut-kompozisyonu VERİSİ YOK)
- **Kayıt (registry) no ve protokol uyumu:** (K9) uygulanamaz

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz (birincil-veri yok).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (birincil veri yok — tablo boş) | — | — | — | — | — | — |

- **ABSTRACT-SEVİYESİ ON-NOT (veri değil):** "STEP-4 ve SURMOUNT-4'te kesinti sonrası tutarlı hızlı regain + kardiyometabolik-gerileme; hastalık-nüksü olarak okunmalı; homeostatik savunma tedavi-öncesi set-point'e dönüşü destekler; yağsız-kütleye-göre yağ-gelirimi (sarkopenik-obezite riski); direnç-egzersizi + kademeli-azaltma önerileri."

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** HİÇBİR ŞEY (birincil veri yok) — yalnızca hipotez-çerçevesi (set-point'e-dönüş, yağ-vs-yağsız geri-alım asimetrisi, taper-hipotezi).
- **Ne göstermiyor:** Sarkopenik-obezite iddiası atıflı çalışmalarda vücut-kompozisyonu ÖLÇÜLMEDİĞİ için (SURMOUNT-4/STEP-4'te DXA YOK) bu yazıda da KANITLANAMAZ.
- **Plato-mekaniği değerlendirmesi (VA-197):** HİPOTEZ DÜZEYİNDE ANTI-PLATO — yazarın çerçevesi "set-point'e-dönüş"tür (yeni plato YOK, bazale monoton dönüş). Ancak bu bir VERİ-sonucu değil, yorumdur; taper-önerisi (kademeli-azaltma plato-kurabilir mi?) test-edilmemiş-hipotez olarak VA-197 veri-açığına yazılır.
- **Nedensellik etiketi (K6):** VERİLEMEZ (birincil veri yok)
- **Ters nedensellik kontrolü (K7):** uygulanamaz
- **İnsana çeviri mesafesi:** uygulanamaz (görüş yazısı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Regain tedavi-başarısızlığı değil hastalık-nüksüdür; uzun-dönem idame-odaklı bakım etik-zorunluluktur."
- **Veriyle uyumlu mu:** değerlendirilemez (bu yazıda veri YOK; atıflı RCT'lerin verisi ayrı kayıtlarda)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** birincil veri yok; atıf-seçimi yanlılığı değerlendirilemedi (tam-metin açılmadı)
- **İstatistik sorunları:** uygulanamaz
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bilinmiyor
- **Tekrarlanabilirlik (K10):** uygulanamaz

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — TASLAK)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** taper-RKÇ var mı (yoksa VA — kademeli-azaltma plato-kurabilir mi?)
- **Açtığı veri açığı:** kademeli-azaltma (tapering) kesinti-eğrisi — hiçbir adayda test edilmedi → `veri-aciklari.md` satırı Stage-3'e borç

---

# KAYIT 7 — Shah 2026 narrative review (PMID 41889156) [TASLAK — tam-metin yok, Fig-borcu]

## KÜNYE
- **Başlık:** Clinical Management of Weight Regain and Cardiometabolic Consequences After Discontinuation of GLP-1 Receptor Agonists
- **Yazarlar / yıl / dergi:** Shah E, AlShiab R, Abdo A, Ozbek L, Covic A, Kanbay M / 2026 / Diabetes Obes Metab
- **DOI / PMID:** 10.1111/dom.70713 / PMID 41889156 (paywalled; inPMC=N → **TASLAK**)
- **Tam metne erişildi mi:** hayır (yalnızca abstract → iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #4).

## SINIFLANDIRMA
- **D kodu:** D0 (narrative review; 289.000+ hasta havuzu abstract-beyanı — Fig-doğrulaması YOK)
- **E kodu:** E4 · **Gerekçe:** ilaç-karışık havuz
- **İlgili katman(lar):** L2
- **İlgili hipotez kartı/kartları:** VA-197
- **Rakip model bağlantısı:** M-EBM (oreksijenik-yolak + adaptif-termogenez — ölçülmedi, model-atfı)

## TASARIM
- **Tasarım notu:** narrative review (STEP-1-ext + STEP-4 + SURMOUNT-4 + sistematik-derlemeler/meta-analizler + gerçek-dünya kohortları; abstract-beyanı)
- **Model sistemi:** insan (karışık)
- **n:** 289.000+ (abstract-beyanı — doğrulanmadı)
- **Süre:** değişken
- **Maruziyet / müdahale:** kesinti-sonrası seyir + geçiş-yönetimi çerçevesi (abstract-beyanı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** çalışma-içi
- **Randomizasyon:** karışık · **Körleme:** __
- **Birincil sonlanım (önceden belirlenmiş):** kesinti-sonrası metabolik-trajektori + nüks-öngördürücüleri (abstract-beyanı)
- **Ölçüm yöntemi:** birincil çalışmalara bağlı (doğrulanmadı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) değerlendirilemedi

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (tam-metin yok — tablo boş; sayılar UYDURULMADI) | — | — | — | — | — | Fig-borcu |

- **ABSTRACT-SEVİYESİ ON-NOT (veri değil):** "1 yılda %60–90 regain + kardiyometabolik-geri-dönüş; modelleme: glisemik/KB/lipit ~12 ayda bazale, HbA1c 12–18 ayda normalize; <1-yıl erken-kesinti ↔ KAH/kalp-yetersizliği-riski artışı (devam-tedavisine göre)."

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** TASLAK — hüküm yok.
- **Ne göstermiyor:** "Modelleme ~12-ayda bazale-dönüş" cümlesi ÖLÇÜLMÜŞ eğri DEĞİLDİR (model-atfı); erken-kesinti↔olay-riski gözlemsel-konfunde olabilir.
- **Plato-mekaniği değerlendirmesi (VA-197):** DEĞERLENDİRİLEMEDİ (Fig-borcu) — abstract-ön-notu ANTI-PLATO yöndedir (bazale-dönüş iddiası). Ancak mekanizma-atfı (oreksijenik-reaktivasyon + adaptif-termogenez) bu derlemenin ÖLÇÜMÜ değildir; VA-197'ye taşınamaz.
- **Nedensellik etiketi (K6):** VERİLEMEZ (TASLAK)
- **Ters nedensellik kontrolü (K7):** bilinmiyor
- **İnsana çeviri mesafesi:** değerlendirilemedi

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Discontinuation is high-risk transition, not endpoint; structured multidisciplinary follow-up essential."
- **Veriyle uyumlu mu:** değerlendirilemedi (tam-metin yok)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** narrative (sistematik-arama protokolü abstract'ta belirtilmedi); ilaç-karışık havuz
- **İstatistik sorunları:** model-atıflarının varsayımları bilinmiyor
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bilinmiyor
- **Tekrarlanabilirlik (K10):** değerlendirilemedi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — TASLAK)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin (Tab: kesinti-hızı havuzu; Fig: varsa trajektori; model-ekleri)
- **Açtığı veri açığı:** erken-kesinti↔olay-riski (gözlemsel) — VA-197 dışı

---

# KAYIT 8 — Khanna 2026 STEP 1–5 derlemesi (PMID 42060800) [TASLAK — tam-metin açılmadı, Fig-borcu]

## KÜNYE
- **Başlık:** Semaglutide in obesity and type 2 diabetes: A review of clinical trial evidence from 1 to 5 semaglutide treatment effect in people with obesity program
- **Yazarlar / yıl / dergi:** Khanna A, Kumar V, Gola S / 2026 / Indian J Pharmacol
- **DOI / PMID:** 10.4103/ijp.ijp_686_25 / PMID 42060800 (PMCID PMC13258287, OA)
- **Tam metne erişildi mi:** hayır (bu turda AÇILMADI → yalnızca abstract → **TASLAK**)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.16-T298-L2, VA-197)
- **Arama kapsamı (VA-197):** TEK-dize ızgarasında ilk-25 dilimde yakalandı (hit #6).

## SINIFLANDIRMA
- **D kodu:** D0 (narrative review, STEP-programı; STEP-4/STEP-5'e dair birincil-eğri YOK bu turda)
- **E kodu:** E1 (atıflı doz: semaglutid 2,4 mg QW — abstract-beyanı; bu kaydın ölçümü DEĞİL)
- **İlgili katman(lar):** L2 (STEP-4 withdrawal + STEP-5 2-yıllık idame bağlamı)
- **İlgili hipotez kartı/kartları:** VA-197 (STEP-kolu zemini; K12e: semaglutid tirzepatid-yerine konmaz)
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Tasarım notu:** STEP 1–5 anlatısal derlemesi (non-diyabetik STEP-1/3/4: −%10–17; T2DM STEP-2: ~−%10; STEP-3 yoğun-davranışsal; STEP-5 2-yıllık idame ~−%15 — abstract-beyanları)
- **Model sistemi:** insan (STEP-programı popülasyonları)
- **n:** program-bazlı (bu turda doğrulanmadı)
- **Süre:** STEP-4 68 hf; STEP-5 104 hf (abstract-beyanı)
- **Maruziyet / müdahale:** semaglutid 2,4 mg QW ± davranışsal (abstract-beyanı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** program-içi plasebo-kolları
- **Randomizasyon:** program-içi (bu kaydın randomizasyonu YOK) · **Körleme:** __
- **Birincil sonlanım (önceden belirlenmiş):** yok (derleme)
- **Ölçüm yöntemi:** atıflı (doğrulanmadı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) değerlendirilemedi

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (tam-metin açılmadı — tablo boş; sayılar UYDURULMADI) | — | — | — | — | — | Fig-borcu |

- **ABSTRACT-SEVİYESİ ON-NOT (veri değil):** STEP-4 withdrawal-sonrası "notable regain" (sayısız); STEP-5 2-yılda ~−%15 idame + metabolik-iyileşme; GI yan-etkiler yönetilebilir.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** TASLAK — hüküm yok. STEP-5 2-yıllık SÜREKLİ-tedavi idamesi VA-197'nin (bırakma-sonrası) doğrudan konusu DEĞİL, tavan-karşılaştırması zeminidir.
- **Ne göstermiyor:** STEP-4/STEEP-5 eğri-şekilleri bu turda GÖRÜLMEDİ (STEP-4 eğrisi için repo detay kaydına bakılır).
- **Plato-mekaniği değerlendirmesi (VA-197):** DEĞERLENDİRİLEMEDİ (Fig-borcu) — beklenen köprü: STEP-4 detay kaydında sema-devam-kolu ~60–68. hflarda PLATO kurarken plasebo-kolu monoton geri-kazanır (`2021-step4-kesinti-mekanizma.md`); yani semaglutid-kolunda DEVAM-platosu vardır ama bu BIRAKMA-sonrası plato DEĞİLDİR. K12e/molekül-ikamesi yasağı gereği STEP-4 eğrisiyle SURMOUNT-4 derecelendirilemez.
- **Nedensellik etiketi (K6):** VERİLEMEZ (TASLAK)
- **Ters nedensellik kontrolü (K7):** bilinmiyor
- **İnsana çeviri mesafesi:** insan derlemesi; T2DM-alt-grup (STEP-2) VA-197 popülasyonundan ayrı tutulur

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Semaglutide 2.4 mg effective and sustainable; combine with lifestyle; obesity is long-term condition requiring continuous treatment."
- **Veriyle uyumlu mu:** değerlendirilemedi (tam-metin yok)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** narrative; STEP-kolu karışık (T2DM/non-T2DM, davranışsal-yoğunluk farkları)
- **İstatistik sorunları:** bilinmiyor
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bilinmiyor
- **Tekrarlanabilirlik (K10):** değerlendirilemedi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — TASLAK)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — TASLAK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin (STEP-4/STEP-5 eğri-panelleri); STEP-4 detay kaydı zaten mevcut
- **Açtığı veri açığı:** yok (zemin kaydı)

---

## FIG-BORCU LİSTESİ (bu turda açılmayanlar — sayı YOK)

| Borç | Kayıt | Açılacak Fig/Tab |
|---|---|---|
| B1 | KAYIT 2 suppl. | Horn post-hoc Suppl 2: eFig 1 (akış) + eFig 2 (waterfall-hücreleri) + eFig 3–6 (0→88 eğrileri) + eTab 1–2 |
| B2 | KAYIT 3 tümü | MAINTAIN tam-metin: Fig (0→112 MTD/5 mg/plasebo ± kurtarma-işaretli) + Tab (kardiyometabolik + PRO) + kurtarma-duyarlılık + bireysel-dağılım |
| B3 | KAYIT 4 tümü | Marchetti tam-metin: 18-rapor Tab + trajektori-panelleri + RoB-tabloları (PMCID PMC13707256 OA — açılabilir) |
| B4 | KAYIT 5 tümü | Gibble tam-metin: PRO-zaman-eğrileri + regain-kategorili PRO-değişimleri ± dağılım (PMCID PMC12559773 OA — açılabilir) |
| B5 | KAYIT 8 tümü | Khanna tam-metin: STEP-4/STEP-5 eğri-panelleri (PMCID PMC13258287 OA — açılabilir) |
| B6 | Grid-dışı | STEP-1 extension (Wilding 2022) Fig 1–2 + supplement (kapsama-boşluğu; ayrı turda) |

## SONUÇ (arama-seviyesi, iddia değil)
- VA-197 TEK-dizesi (`SURMOUNT-4 OR STEP-4` + `withdrawal OR regain OR re-randomization`, 2021–2026) **101** kayıt döndürdü; ilk-25 taramasında **8** S01.16-relevans aday ayrıştı (1 çekirdek-RCT köprüsü + 1 Fig-doğrulamalı post-hoc + 6 TASLAK). 17 kayıt jenerik "step/withdrawal" gürültüsüdür.
- **Plato-mekaniği (her-adayda-ayrı hüküm):** Fig-doğrulamalı iki kaynakta (KAYIT 1 çekirdek + KAYIT 2 post-hoc) bırakma-sonrası eğri **52-hf penceresinde plato TAŞIMIYOR** — monoton bazale-dönüş + magnitüd-heterojenitesi (<%25 korunmuş ↔ ≥%75 bazale-dönmüş) + şekil-heterojenitesi YOK. TASLAK 6 kayıtta plato-hükmü VERİLEMEDİ (Fig-borcu); abstract-ön-notları anti-plato yöndedir (Marchetti/Shah/Quimbayo: monoton geri-alım + bazale-dönüş anlatısı).
- **Mekanizma ayrımı (alım-rebound vs EE) hiçbir adayda YAPILAMADI.** SURMOUNT-4 ailesinde alım/EE/vücut-kompozisyonu ölçümü YOKTUR (KAYIT 1–2 Fig-taramasında alım/EE Fig-Tab'ı bulunamadı). Quimbayo'nun sarkopeni-iddiası ölçüsüz-hipotezdir.
- **Bireysel bitis-nedeni dağılımı KISMEN açıldı:** KAYIT 2'de ≥%10-kaybedenlerin %17,5'i <%25-regain'de kaldı, ~%9'u >%100-regain yaşadı, ~%4'ü kaybetmeye-devam etti; daha-az-başlangıç-kaybı → daha-fazla-regain (Tab 2, p<,001). Waterfall-hücreleri (eFig 2) açılmadan bireysel-hüküm KURULAMAZ — B1 borcu.
- **En güçlü VA-197-sonraki-adım:** B1 (waterfall + 0→88 eğrileri) ve B2 (MAINTAIN 5 mg-düşürme eğri-şekli + kurtarma-duyarlılığı) kapatılmadan plato-hükmü GENELLENEMEZ. Taper-RKÇ (kademeli-azaltma) hiçbir adayda YOK — ayrı veri-açığı.
- Sonraki adım: B1–B2 Fig-doğrulamaya al; STEP-1-ext grid-dışı Fig-borcunu (B6) ayrı turda kapat; K5/K5b'ye lehte-kapanış YOK.

## TEKRAR-ÜRETİM
```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(SURMOUNT-4 OR STEP-4)
         AND TITLE_ABS:(withdrawal OR regain OR re-randomization)
         AND FIRST_PDATE:[2021-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core
# hitCount=101 (2026-11-04); ilk-25 relevance-dilim tarandı; 26-101 bu turda taranmadı.
```
