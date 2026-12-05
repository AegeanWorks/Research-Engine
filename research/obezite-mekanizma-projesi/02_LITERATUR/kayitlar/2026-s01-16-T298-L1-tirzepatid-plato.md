# ÇALIŞMA KAYDI — Horn 2025, SURMOUNT-1/4 tirzepatid plato-zamanı TTWP (lehte) (VA-197 T298-L1)

> Kaynak: `99_SABLONLAR/calisma-kaydi.md` formatında. K1: VERİ sayılarla dolu.
> Tur: VA-197 (tirzepatid plato / kesinti taraması) · Soru S01-16 T298-L1 · Tek arama-dizesi taraması.
> Kural: figürler + tablolar kanıt, abstract okuması hüküm değil; tam-metnine ulaşılamayan aday Fig-borcu yazılır, sayı uydurulmaz. **Lehte-aleyhte ayrımı bu kayıtta ayrı başlıklarda tutulur:** lehte sayılar (plato-zamanı) aşağıdaki VERİ'dedir; aleyhte sayılar (BMI/bel null'ları) bu kaydın VERİ'sine girmez — bkz. `2026-s01-06-T296-K5b-plato-null.md`; kesinti-regain sayıları (Kow 2026) yalnızca ayrı ALEYHTE başlığındadır, VERİ'ye karıştırılmadı.

---

## ARAMA KÜNYESİ (VA-197 T298-L1, 2026-11-04)

- **Tam sorgu dizesi (tek, değiştirilmeden — görev dizesi):**
  `TITLE_ABS:(tirzepatide) AND TITLE_ABS:(plateau OR "weight plateau" OR discontinuation)`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2022-01-01 TO 2026-12-31]` (2022–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=<yukarıdaki>&format=json&pageSize=25&resultType=core`
- **hitCount:** **197** (filtreli sorgunun gerçek sayısı; `resultType=core`, 2026-11-04; `TITLE_ABS` başlık+özet taradığı için semaglutid-başlıklı kayıtlar da döner — özetleri tirzepatid geçtiği için)
- **Tarama:** ilk 25 kayıt tarandı (relevance-sıralı, `cursorMark=*` ilk dilim); aşağıda S01.16-relevansa göre lehte/aleyhte ayrı listelendi
- **Tekrar-üretim URL'si (GET):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28tirzepatide%29%20AND%20TITLE_ABS%3A%28plateau%20OR%20%22weight%20plateau%22%20OR%20discontinuation%29%20AND%20FIRST_PDATE%3A%5B2022-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core`
  (`hitCount=197`, 2026-11-04, `resultType=core`)
- **Bu kaydın seçimi:** Dizgeye tam uyan, OA-tam-metni açık, Fig/Tab-seviyesi plato-zamanı taşıyan en güçlü lehte aday **Horn vd. 2025 (PMID 39800653, PMCID PMC12096058)** — aşağıdaki detay kayıt bu makalenin LEHTE yüzüdür (plato-zamanı, doz/yaş/cinsiyet gecikmesi, %90 plato-oranları). Aynı makalenin ALEYHTE yüzü (BMI/bel/süre null'ları) `2026-s01-06-T296-K5b-plato-null.md` kaydındadır, buraya sayı olarak girmedi.

---

## LEHTE ADAYLAR (plato-oluşumu / geç-plato / plato-sonrası-seyir — ayrı başlık)

| # | Kayıt | Tasarım | Neden lehte adayı / Fig-borcu |
|---|---|---|---|
| L1 ★ | Horn 2025, Clin Obes (PMID 39800653 / PMCID PMC12096058, OA) | SURMOUNT-1 (72 hf) + SURMOUNT-4 (88 hf) post-hoc, TZP-kolları | **Birincil kayıt (aşağıda).** Fig 1 (BMI-seyri) + Fig 2A/B (12-hf % değişim + plato-oranları) + Fig 3 (model-gecikmeler) + Tablo 2 (TTWP-kategorileri) tam-metin XML'den okundu. |
| L2 | ATTAIN-MAINTAIN 2026, Nat Med (PMID 42120723 / PMCID PMC13375559, OA) | Çift-kör RKÇ: SURMOUNT-5'te plato-yapanlar → orforglipron vs plasebo, 52 hf | Plato-SONRASI koruma lehte-arka-planı; kohort-1 (TZP-öncüllü) MBE %74,7 vs %49,2. **Fig-borcu** (bu turda tam-metin çekilmedi, sayı YOK). |
| L3 | Yunanistan 12-ay gerçek-yaşam 2026, Obes Pillars (PMID 42908672 / PMCID PMC13683030, OA) | Multisentrik retrospektif gözlemsel, n=249, bireyselleşmiş doz | 6→12. ay ek-kayıp vs regain ayrımı (plato/devam fenotipi). **Fig-borcu** (tam-metin bu turda çekilmedi, sayı YOK). |
| L4 | Weight-Reduced TZP 2026, Obesity (PMID 41902614, kapalı) | Retrospektif kohort, n=293; semaglutid-plato-switch alt-grubu n=28 | Switch-plato tanımı (≥%5 kayıp + stabilizasyon) + switch-sonrası kayıp. **Fig-borcu** (kapalı-erişim, sayı YOK). |
| L5 | Düşük-orta-doz Yunanistan 2026, Diabetes Obes Metab (PMID 42037110, kapalı) | Multisentrik gözlemsel, n=260 (208 tamamlayan) | 6-ay persistans + titrasyon-fazı bırakma. **Fig-borcu** (kapalı-erişim, sayı YOK). |

## ALEYHTE ADAYLAR (kesinti-regain / plato-yok / erken-plato / persistans-düşüşü — ayrı başlık, VERİ'ye girmez)

| # | Kayıt | Tasarım | Neden aleyhte adayı / Fig-borcu |
|---|---|---|---|
| A1 | Kow 2026 meta, Endocrinol Diabetes Metab (PMID 42673571 / PMCID PMC13529306, OA) | 6 çalışma, 10 kol, n=1776; Bayes hiyerarşik yeniden-analiz | Kesinti-sonrası regain hızı (plato-çözülmesi). Tam-metin XML bu turda okundu — sayılar aşağıdaki ALEYHTE-ÖZET'te, Fig/Tab kaynaklı; **pooled sayı TZP'ye atfedilmez** (ilaç-karışımı, K12e). |
| A2 | Ohio/Florida kesinti-sonrası 2026, Diabetes Obes Metab (PMID 41816857 / PMCID PMC13146129, OA) | Retrospektif EHR, n=7938 (3–12 ayda kesenler) | Gerçek-yaşam kesinti-sonrası seyir + tedavi-değişimi. **Fig-borcu** (bu turda tam-metin çekilmedi, sayı YOK). |
| A3 | Winter 2026 persistans, Diabetes Obes Metab (PMID 42957437, kapalı) | Popülasyon kohortu, n=34.309 (Wegovy-başlayanlar) | Persistans-düşüşü (kesinti-fenotipi). Abstract-seviyesi ON-NOT; **Fig-borcu** (kapalı-erişim, sayı YOK). |
| A4 | Interpreting Post-Discontinuation 2026 (PMID 41873004, özet yok) | Yorum/editöryal (kayıt-tipi) | Mekanizma-yorumu; birincil veri YOK → **Fig-borcu**, hüküm üretmez. |
| A5 | Polonya persistans 2026, Adv Med Sci (PMID 42854961, kapalı) | Retrospektif EHR, n=3030 (cebinden-ödemeli) | Doz-persistans ilişkisi. **Fig-borcu** (kapalı-erişim, sayı YOK). |

> Hariç (mekanizma-dışı, kayıt açılmadı): olgu sunumları (levosulpirid-plato PMID 42502530; gastrik-rezidü PMID 42329593; pnömatozis; panik-atak; hordeola; ketoasidoz), insülin de-eskalasyon preprinti, maliyet-etkinlik modeli (PMID 42894545), HFpEF-beslenme derlemesi (PMID 42666197), GDM-rebound kohortu (PMID 42098901). Molekül ikamesi yasağı (K12e): semaglutid-kesinti verisiyle tirzepatid-plato derecelendirilmedi.

### ALEYHTE-ÖZET (A1 — Kow 2026, tam-metin XML'den, Fig/Tab kaynaklı; bu kaydın VERİ'si değildir)

- **Tasarım:** 6 çalışma / 10 kol / n=1776 (TZP 7 kol n=1142; semaglutid 3 kol n=634); gözlenen izlem 4–52 hf; 53 zaman-noktası; Tablo 1 (kol-özellikleri) + Tablo 2 (model) + Fig (seyir-eğrileri).
- **Sayılar (Tablo 2, ortanca + %95 CrI):** kesinti-anı kaybı **15,35 kg (11,18–19,60)**; aylık regain **1,04 kg/ay (0,80–1,29)**; %50-geri-dönüş **7,50 ay (5,05–10,57)**; bazale-dönüş **15,00 ay (10,10–21,13)** — 52 hf-ötesi **doğrusal-ekstrapolasyon** (yazar beyanı). TZP-alt-grup: 15,59 kg + 1,10 kg/ay + %50 7,24 ay + bazal 14,48 ay; semaglutid: 14,80 kg + 0,89 kg/ay + %50 8,65 ay + bazal 17,30 ay. Meta-regresyon: TZP-vs-sema **−0,04 (−0,46 ila 0,44)**, hızlı-regain olasılığı %40,2 → **ilaç-farkı yok**; +5 kg-başlangıç-kaybı +0,20 (−0,10 ila 0,44) (%92,1 hızlı-yön); davranışsal-destek −0,19 (−0,57 ila 0,17) (%87,2 yavaş-yön).
- **S01.16 okuması (ön, kayıtsız):** Kesinti plato-yu çözer (regain hızlı + klinik-anlamlı); ama **agrega-ortalama bireysel-bitiş-nedeni değildir** (IPD/waterfall yok); TZP'ye özgü hız farkı ayarlamada sönüyor. VA-197'ye kalır.

---

## KÜNYE

- **Başlık:** Time to weight plateau with tirzepatide treatment in the SURMOUNT-1 and SURMOUNT-4 clinical trials
- **Yazarlar / yıl / dergi:** Horn DB, Kahan S, Batterham RL, Cao D, Lee CJ, Murphy M, Gonsahn-Bollie S, Chigutsa F, Stefanski A, Dunn JP / 2025 / Clinical Obesity 15(3):e12734
- **DOI / PMID:** 10.1111/cob.12734 / PMID 39800653 · PMCID PMC12096058 (açık erişim, CC BY-NC-ND)
- **Tam metne erişildi mi:** evet (`PMC12096058/fullTextXML` tam-metin + Tablo 1–2 + Fig 1–3 metin-içi okundu; 2026-11-04)
- **Supplement okundu mu:** kısmen — Tablo S1'e metin-içi atıf okundu (multivaryat model spesifikasyonu Tablo 1'de), ancak S1'in beta/CI/p hücreleri bu tura çekilmedi → **Fig-borcu** (Fig 3 metin-sayıları alındı, S1-hücreleri borç)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-197 turu (T298-L1)

## SINIFLANDIRMA

- **D kodu:** D2 (insan, randomize-plasebo-kontrollü kaynak denemelerin post-hoc analizi; serbest-yaşam + yaşam-tarzı danışmanlığı; kilo klinik tartıyla objektif)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = tirzepatid 5 / 10 / 15 mg QW SC (SURMOUNT-1 kolları) ; insanda ölçülen aralık = aynı (onaylı terapötik doz) ; oran = 1 kat
- **İlgili katman(lar):** L1 (organizma enerji akışı — kilo/plato fenotipi)
- **İlgili hipotez kartı/kartları:** S01.16 (döngü-bitişi: plato-vs-bırakma; bu kayıt LEHTE/plato-kanadı)
- **Rakip model bağlantısı:** nötr — TTWP yordayıcı-taraması; hiçbir rakip modeli (M-EBM / M-CIM / M-PLV / M-UPF / M-LA / M-OBS / M-DEV / M-CIRC / M-MB / M-NEAT) tek-başına ayırt etmez

## TASARIM

- **Model sistemi:** insan yetişkin (obezite veya fazla kilo + ≥1 adipozite-ilişkili komplikasyon, diyabetsiz); SURMOUNT-1 (72 hafta) + SURMOUNT-4 (36 hafta lead-in + 52 hafta randomize-geri-çekme) post-hoc birleştirmesi; bu kaydın VERİ'si SURMOUNT-1 TTWP-zamanlamasıdır (lehte yüz)
- **n:** toplam Tablo 2 analiz seti **1.438** (TTWP sınıflanabilen) ; grup başına 24. haftada plato (erken) **702** / 36–60. hafta (orta) **567** / çalışma-sonuna kadar plato yok **169** ; **biyolojik replikat** 1.438 katılımcı / teknik replikat yok ; SURMOUNT-4 doğrulama seti 259 (VERİ'ye sayı olarak girmedi)
- **Süre:** SURMOUNT-1 72 hafta çift-kör (2,5 mg başlangıç, 4 haftada +2,5 mg titrasyon); TTWP pencereleri 12-haftalık aralıklarla (24, 36, 52, 64, 76/88. haftalar; SURMOUNT-4'te bir 16-hf aralık dahil)
- **Maruziyet / müdahale:** tirzepatid 5 / 10 / 15 mg QW SC + yaşam-tarzı danışmanlığı (≥%75 doz-uyumu + birincil-sonlanımda ≥%5 kayıp koşullu analiz-seti)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kaynak denemede plasebo QW SC + aynı danışmanlık vardı; ancak TTWP-analizi **yalnızca tirzepatid-kollarında** yapıldı (plasebo TTWP'ye alınmadı)
- **Randomizasyon:** var (kaynak denemeler 1:1:1:1, bilgisayar + IWRS) · **Körleme:** katılımcı var (çift-kör) / uygulayıcı var / analiz var (post-hoc analiz kör-kırımı sonrası)
- **Birincil sonlanım (önceden belirlenmiş):** YOK (bu analiz için) — TTWP post-hoc tanımlı sonlanımdır: **12-haftalık aralıkta <%5 kilo değişimi ve sonraki tüm 12-haftalık aralıklarda <%5**; ilk böyle aralığın başlangıcı = plato-zamanı. Kaynak denemelerin birincil sonlanımı (72. hafta % kilo değişimi) bu analize taşınmaz. **(K9: post-hoc, önceden belirlenmemiş — sonlanım-kayması riski)**
- **Ölçüm yöntemi:** kilo = klinik tartı (vizitler); boy/bel = standart antropometri; TTWP kategorisi tartı-serisinden türetildi; BMI-seyri Fig 1'de ortanca-eğriler
- **Kayıt (registry) no ve protokol uyumu:** NCT04184622 (SURMOUNT-1), NCT04660643 (SURMOUNT-4); TTWP sonlanımı protokollerde önceden kayıtlı DEĞİL → K9 post-hoc bayrağı (yazar "exploratory / post hoc" beyanlı)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):

- uygulanamaz (insan RKÇ post-hoc)

Hücre çalışması ise (§3.4):

- uygulanamaz (insan RKÇ post-hoc)

_(Bu kayıt insan post-hoc plato-zamanlama analizidir; yukarıdaki iki blok uygulanamaz — boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok* (yalnız LEHTE/plato-zamanı; BMI/bel-null satırları bilerek YOK — bkz. T296-K5b)

| Sonlanım | Fazla-kilo (≥27–<30) | Obezite Sınıf I (≥30–<35) | Obezite Sınıf II (≥35–<40) | Obezite Sınıf III (≥40) | p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal BMI (kg/m², ort) | 28,7 | 32,7 | 37,4 | 46,1 | — | Results-metin (Tablo S1-atıflı) |
| 72. hf BMI (kg/m², ort) | 23,7 | 26,0 | 29,3 | 36,2 | — | Results-metin + Fig 1 |
| Bazal→24. hf % kilo değişimi (ort) | −%13,4 | −%14,5 | −%14,3 | −%13,3 | benzer (fark NS-anlatımı) | Results-metin |
| 24→72. hf ek % kilo değişimi (ort) | −%4,6 | −%7,0 | −%8,8 | −%9,7 | <0,05 (her sınıf vs fazla-kilo) | Results-metin + Fig 2A |
| Medyan TTWP (hafta) | 24,3 | 26,0 | 36,1 | 36,1 | <0,05 (Sınıf II ve III vs fazla-kilo) | Results-metin + Fig 2A-anlatımı |
| 72. hf'ye kadar plato-ulaşan (%) | %90,2 | %88,9 | %87,6 | %87,8 | — | Results-metin + Fig 2B |

| TTWP-kategorisi | Erken plato (24. hf, N=702) | Orta plato (36–60. hf, N=567) | Plato yok (N=169) | p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| Yaş (yıl, ort ± SD) | 46,4 ± 12,2 | 44,6 ± 12,0 | 43,0 ± 12,5 | <0,001 | Tablo 2 |
| Kadın, n (%) | 414 (%59,0) | 433 (%76,4) | 120 (%71,0) | <0,001 | Tablo 2 |
| Beyaz ırk, n (%) | 469 (%66,8) | 421 (%74,3) | 125 (%74,0) | <0,05 (blok) | Tablo 2 |
| Asya ırkı, n (%) | 100 (%14,2) | 49 (%8,6) | 13 (%7,7) | <0,05 (blok-içi) | Tablo 2 |
| TZP 5 mg, n (%) | 311 (%44,3) | 140 (%24,7) | 46 (%27,2) | <0,05 | Tablo 2 |
| TZP 15 mg, n (%) | 169 (%24,1) | 231 (%40,7) | 68 (%40,2) | NS (blok-içi; metin-hükmü lehte) | Tablo 2 |
| Plato-anında % kilo değişimi (ort ± SD) | −%12,1 ± 5,1 | −%24,3 ± 8,0 | — | <0,05 | Tablo 2 |
| 72. hf % kilo değişimi (ort ± SD) | −%15,4 ± 6,9 | −%26,3 ± 8,4 | −%25,9 ± 12,4 | <0,05 | Tablo 2 |
| Model-gecikme: TZP 10 vs 5 mg | +4,4 hafta | — | — | <0,05 | Results-metin + Fig 3 |
| Model-gecikme: TZP 15 vs 5 mg | +6,7 hafta | — | — | <0,001 | Results-metin + Fig 3 |
| Model-gecikme: her 10-yıl-gençlik | +0,9 hafta | — | — | <0,05 | Results-metin + Fig 3 |
| Model-gecikme: kadın vs erkek | +4,2 hafta | — | — | <0,05 | Results-metin + Fig 3 |
| Model-gecikme: Beyaz vs Asya | ≈+2,6 hafta (Model 2/3) | — | — | anlamlı (Model 2/3) | Results-metin |

- **Dağılım ölçüsü:** Tablo 2 sürekli-değişkenler ort ± SD; kategorikler n (%); p-değerleri iki-yönlü (eşik <0,05); model-gecikme beta/CI/p S1-hücreleri **borç** (Fig 3 metin-sayıları alındı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** analiz-seti bazal ort. ~105,0 kg, BMI ~38,1 kg/m² (Results-metin); 24. hf-öncesi kayıp tüm BMI-kategorilerinde benzer (~%13–15), 24. hf-sonrası ayrışma ~%4,6 vs ~%7–10 (mutlak-fark ~%2,4–5,1)
- **Doz–yanıt (K4):** 3 doz seviyesi (5/10/15 mg); monotonik-gecikme (5 < 10 < 15 mg; +4,4 → +6,7 hf); şekil doğrusal-yakın (S1-eğrisi borç)
- **Zaman seyri:** TTWP medyanı fazla-kilo/Sınıf-I'de ~24–26 hf, Sınıf-II/III'te ~36 hf; erken-plato % kayıp ~%12, orta-plato ~%24 (plato-derinliği zamanla büyür)
- **Etki büyüklüğü (standardize):** hesaplanmadı (post-hoc grup-ortalamaları; S1-beta'sız standardize yapılamaz — borç)
- **Dropout / kayıp veri:** analiz-seti TZP-kollarının %75,8'i (1.438); eksik-tartı / ITT-per-protocol ayrımı bu post-hoc analizde raporlanmadı — kayıp-veri ele alımı belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (BMI-seyir eğrileri, kategori-ara p<0,05 işaretleri) + Fig 2A (12-hf-dilim % değişim barları) + Fig 2B (kümülatif plato-oran eğrileri) + Fig 3 (gecikme-forest) — oran/zaman sayıları Results-metinle tutarlı alındı; Tablo S1 (multivaryat beta/CI/p) + Tablo 1'in tam katsayı-hücreleri **borç**; SURMOUNT-4 (n=259) doğrulama-sayıları bu VERİ'ye girmedi (ayrı tur borcu)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor (lehte):** Tirzepatidde plato İSTİSNA değil KURALDIR (72. hf'ye kadar ~%88–90 plato-ulaşma, tüm BMI-kategorilerinde); plato-zamanı BMI-sınıfıyla TABAKALANIR (fazla-kilo ~24 hf vs Sınıf-II/III ~36 hf, p<0,05); yüksek-doz + gençlik + kadın-cinsiyet plato-yu GECİKTİRİR (+4,4/+6,7/+0,9/+4,2 hf); geç-plato daha-DERİN kayıpla biter (−%12 vs −%24 plato-anı, −%15 vs −%26 72. hf). VA-197 açısından: **tirzepatid-platosu ölçülebilir, zamanlanabilir, doz-demografiyle ötelenebilir bir L1-fenotipidir.**
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Plotonun MEKANİZMASI (alım-baskısı mı EE-düşüşü mü) göstermez — alım-kcal + EE/DLW bu makalede YOK; bireysel TTWP-dağılımı (SD/range/waterfall) YOK (yalnız medyan + kategori-%); <%5/12-hf eşiği keyfi (duyarlılık analizi yok); SURMOUNT-4 sayıları bu VERİ'de yok. Grup-medyan bireysel-bitiş-nedeni kanıtı değildir (T281 dersi).
- **Nedensellik etiketi (K6):** KATKILI (doz için; kaynak-RKÇ randomizasyonu taşır ama TTWP post-hoc koşullu-settedir) / KORELE (yaş/cinsiyet/ırk için; gözlemsel-yordayıcı) · **Gerekçe:** yüksek-doz→geç-plato ilişkisi randomize-doz-kollarında korunur ama analiz-seti koşullu (≥%75 uyum + ≥%5 kayıp); demografikler randomize-değil
- **Ters nedensellik kontrolü (K7):** uygulanabilir (bazal doz/demografi → sonraki plato; zaman-önceliği doğru) ; ayrıştırıcı veri var mı — kısmen (doz-kolu ayrıştırır, demografikler ayrıştırmaz)
- **İnsana çeviri mesafesi:** doğrudan insan, terapötik doz (E1); ancak tirzepatid-bağlamına özgü (doz-eskalasyonlu farmakolojik kayıp); yaşam-tarzı-platosuna veya cerrahi-platosuna genellenemez; diyabetli popülasyon dışlandı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Katılımcıların çoğunluğu 72. hf'ye kadar plato-ya ulaştı; yüksek-doz (10/15 mg), genç-yaş ve kadın-cinsiyet daha-uzun TTWP ile ilişkili; BMI ve bel çevresi ilişkisiz; ırk-sinyali (Beyaz-vs-Asya +2,6 hf) + komorbidite-erken-plato (prediyabet/hipertansiyon/displidemi) tartışılıyor; visseral-ölçüm ihtiyacı vurgulanıyor.
- **Veriyle uyumlu mu:** evet (lehte-kısmı) · **Fark nerede:** BMI/bel-null cümleleri bu kaydın VERİ'sinde YOK (K5b-kuralıyla `2026-s01-06-T296-K5b-plato-null.md` kaydında); yaş/ırk/komorbidite sayıları Tablo 2'de VAR ama nedensel-dil yazarın (bu kayıt KORELE/KATKILI tavanında tutar). Bu kayıt yazarın plato-zamanlama hükmünü devralır, mekanizma-hükmünü devralmaz.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Post-hoc, önceden-kayıtsız TTWP tanımı (K9); <%5/12-hf eşiği keyfi (duyarlılık analizi yok); analiz yalnızca ≥%75-uyumlu + ≥%5-kayıplılarda (seçim-yanlılığı: erken-bırakanlar/yanıtsızlar YOK); yalnızca TZP-kolları (plasebo-karşılaştırması yok); SURMOUNT-4'te multivaryat yok (MTD %93'te 15 mg — doz-varyansı yok); yaşam-tarzı uyumu ölçülmedi; bel çevresi visseral-yağın zayıf vekili (yazarın kendi uyarısı); DXA/MRI kompozisyonu yok; alım-kcal + EE yok (mekanizma-körü)
- **İstatistik sorunları:** Tablo 2'de çoklu-karşılaştırma düzeltmesi belirtilmedi (~20+ test); S1 model-seçimi detayı (değişken-eleme, çoklu-doğrusallık BMI↔bel) bu tura çekilmedi — borç; kategorik TTWP (erken/orta/yok) güç kaybı (sürekli TTWP yerine gruplama); bireysel-dağılım (SD/range) raporlanmadı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Eli Lilly-sponsorlu SURMOUNT programı; yazarlardan Lilly-çalışanları/hissedarları mevcut (Cao, Lee, Murphy, Gonsahn-Bollie, Chigutsa, Stefanski); hakemli dergi + OA-veri şeffaflığı var, sayılar geçersiz kılınmaz
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı — bu TTWP-tanımıyla YOK (tek post-hoc); SURMOUNT-3/MAINTAIN 2-yıllık uzatımı yazarlarca gelecek-tekrar olarak işaretlendi, sonuç yok; Kow-meta (A1) kesinti-kanadı bağımsız-yakınsama sayılmaz (farklı soru)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** S01.16-lehte: "tirzepatidde kilo-platosu 72. hf'ye kadar olguların ~%90'ında gözlenir ve TTWP doz-demografiyle ötelenebilir" (iddia-no Stage-3 defterde); "geç-plato daha-derin kayıpla biter" (Tablo 2 plato-anı/72. hf % değişimleri)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (bu kayıt lehte-kanattır; zayıflatma-hükmü bu dosyada verilmez — aleyhte için bkz. T296-K5b [BMI/bel-null] + A1 Kow-özeti [kesinti-regain])
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Horn Supplement Table S1 (multivaryat beta/CI/p borcu — Stage-3); SURMOUNT-4 S2-tablosu (259-kohort doğrulama — borç); ATTAIN-MAINTAIN tam-metin (L2 Fig-borcu); Yunanistan-12ay tam-metin (L3 Fig-borcu); Ohio/Florida kesinti tam-metin (A2 Fig-borcu); Arroyo-2024 + Look-AHEAD-sekonder (S01.16 R1-köprüsü, repo-doğrulanmış)
- **Açtığı veri açığı:** VA-197 (bireysel TTWP-dağılımı + alım-sabit plato belgesi [tartı + alım-kaydı] + DLW/EE-paneli + DXA-visseral öncül-testi + <%5-eşik duyarlılığı — bu kayıt kapatmadı, borcu teyit etti)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(tirzepatide)
         AND TITLE_ABS:(plateau OR "weight plateau" OR discontinuation)
         AND FIRST_PDATE:[2022-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core
# hitCount=197 (2026-11-04, resultType=core)
# ilk 25 tarandi: lehte L1-L5 + aleyhte A1-A5 yukarida; geri kalan preprint/olgu/maliyet/GDM/HFpEF mekanizma-disi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12096058/fullTextXML
# Horn DB et al., Clin Obes 2025;15(3):e12734 · PMID 39800653 · PMCID PMC12096058
# Fig 1 (BMI-seyri) + Fig 2A/B (12-hf % degisim + plato-oranlari) + Fig 3 (gecikme-forest)
#   + Tablo 1 (model spesifikasyonu) + Tablo 2 (TTWP-kategorileri) bu kayda alindi (LEHTE)
# Tablo S1 (multivaryat beta/CI/p) BORC — sayi uydurulmadi
# Tablo 2 NS-hucreleri (BMI/bel/kilo/sure null'lari) bu kayda ALINMADI (K5b kurali, bkz. T296-K5b)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13529306/fullTextXML
# Kow CS et al., Endocrinol Diabetes Metab 2026;9(5):e70325 · PMID 42673571 · PMCID PMC13529306
# Tablo 1 (kol-ozellikleri) + Tablo 2 (Bayes model + meta-regresyon) ALEYHTE-OZET'e alindi
# 52-hf-otesi dogrusal-ekstrapolasyon; pooled-sayi TZP'ye atfedilmedi (K12e)
```
