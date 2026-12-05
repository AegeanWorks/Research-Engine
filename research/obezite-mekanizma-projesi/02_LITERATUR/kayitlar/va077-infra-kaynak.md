# T404 VA-77-infra — vagal/NTS/arşiv-kaynak-avı (2026-11-06 damgalı, Fig düzeyinde 2 kayıt)

**Görev:** T404 VA-77-infra. Tek görev: vagal/NTS/arşiv-kaynak-avı — Europe PMC + web, 2026-11-06 damgalı, Figür düzeyinde en güçlü 1-2 kayıt.
**Sorgu (tek dize, aynen):**
```
TITLE_ABS:(vagal OR vagus OR "nucleus tractus solitarius") AND TITLE_ABS:(feeding OR satiation OR "food intake")
```
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-06). VERİ ilkesi uygulandı: sayı yalnızca tam-metnin Results/Fig lejantından alınır; abstracttan alınan sayı VERİ tablosuna girmez, ayrıca etiketlenir. Abstract-only kayıt TASLAK sayılır, iddia üretmez (D4/E3 tavanı). Bu dosyadaki K1/K2 tam-metin Fig düzeyindedir (D5/E4).
**Kural uyumu:** ledger / Z / sentez YOK (bu dosya tarama + 2 Fig kaydıdır, sentez değildir; T402 va086 kayıtlarıyla hüküm birleştirilmedi, yalnızca yan-yana okuma notu). chunk / INDEX / peer / trap dosyasına DOKUNULMADI. İddia-defterine satır YAZILMADI. `00_ARSIV/`e YAZMA-YOK (bu turda dosya-düzeyi arşiv taraması yapılmadı, yazma yapılmadı).

---

## 1. ARAMA KAYDI (dosyada)

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(vagal%20OR%20vagus%20OR%20%22nucleus%20tractus%20solitarius%22)%20AND%20TITLE_ABS:(feeding%20OR%20satiation%20OR%20%22food%20intake%22)&format=json&pageSize=20&resultType=core`
- **Tarih:** 2026-11-06 (damga). Çağrı bu turda koşuldu; sonuç bu dosyaya 2026-11-06 damgasıyla yazıldı.
- **resultType:** core · **pageSize:** 20 · **hitCount:** **2211** (sorgu geniş; ilk 20 triyajlandı, tamamı açılmadı — kapsam sınırı olarak kayda geçti).
- **Tam-metin erişimi:** ilk 20 içinde OA + inPMC olanlardan 2'si seçilip PMC tam-metni açıldı: PMC13015735 (Jiang 2026, Mol Metab) ve PMC13722397 (Yacawych 2026, JCI). İkisi de CC-BY açık erişim; Methods + Results + Fig 1–6 lejantları okundu; abstract VERİ sayılmadı.
- **Web tamamlayıcı:** denendi (vagal afferent NTS food intake figure 2024–2026). Sonuçlar §5c aleyhte/yön notlarında kullanıldı; webden sayı/hüküm VERİ'ye taşınmadı. Birincil kanıt yükü Europe PMC + PMC tam-metindir.
- **Öncelik ilkesi:** NTS/PPG ve DVC-Glp1r devrelerine doğrudanlık + Fig-düzeyinde n/p/istatistik varlığı + obez-fenotip kolu üstte; derleme/görüş/preprint/konu-dışı alta. T402 K1 (Marongiu 2025) ve K2 (Ritchey 2026) bu turda TEKRAR seçilmedi (aynı havuzda yer alıyorlar; Fig-borcu T402'de durur; bu tur yeni Fig-kanıtı ekler, mükerrerlik yaratmaz).

## 2. İLK 20 HİT — Fig/Tab DÜZEYİNDE ELEME (özet)

| # | PMID / PMCID | Yıl — Dergi | Başlık (kısaltılmış) | Eleme kararı |
|---|---|---|---|---|
| 1 | 42811901 / — | 2026 — J Integr Neurosci | PVH-GLP-1R propofol tokluğu | KONU-DIŞI (anestezi; vagal/NTS birincil değil). Fig açılmadı. |
| 2 | 41811137 / PMC13050050 | 2026 — (rev) | Vagal GABAerjik kardiyometabolik kontrol | D0-yakın (derleme-ağırlık). Seçilmedi. |
| 3 | 41392163 / PMC12804985 | 2025 — Sci Rep | Marongiu mide-duvarı retrograd AAV hM3Dq | T402-K1 (taslak). Bu turda tekrar seçilmedi. |
| 4 | — / — | 2026 — preprint | Zıt-yönlü GIPR beyin-sapı devreleri | Preprint; GIPR-birincil; seçilmedi. |
| 5 | 42155998 / — | 2026 — Br J Pharmacol | Periferik CB1 blokajı vagal-bağımsız | ALEYHTE-KAYIT (§5b-1). |
| 6 | — / — | 2026 — preprint | AP GLP-1R→NTS semaglutid ayrışması | Preprint; seçilmedi (K2'nin hakemli karşılığı varken). |
| 7 | 41786245 / PMC13015735 | 2026 — Mol Metab | Brainstem PPG satiation + obezde sürdürülebilir kayıp | SEÇİLDİ — K1 (§3). PPG-NTS+IRT, ablasyon + kronik aktivasyon, lean/obez. |
| 8 | — / — | 2025 — (ön-baskı kaydı) | Brainstem PPG (7'nin erken kaydı) | Mükerrer; elendi (hakemli K1 varken). |
| 9 | 42742987 / PMC13722397 | 2026 — J Clin Invest | Tek DVC devresi: GLP1RA aversion + anoreksi | SEÇİLDİ — K2 (§4). NTS-vs-AP Glp1r ayrışımı, Lira/Sema/TZP. |
| 10 | 42189938 / — | 2026 — Sci Signal | Obezde vagal aktivasyon insülini BASKILAR | ALEYHTE-KAYIT (§5b-2). |
| 11 | 41508004 / PMC12781781 | 2026 — Chin Med | Akupunktur vagal–GLP-1–ARC | ZAYIF-NEDENSELLİK (EA konfounderı). Seçilmedi. |
| 12 | — / — | 2026 — preprint | İntestinal fruktoz vagal-sensoryal baskı | Preprint; Fig-borcu; seçilmedi. |
| 13 | 41638200 / — | 2026 — (davranış) | Motivasyonel etkileşim | KONU-DIŞI. |
| 14 | — / — | 2026 — preprint | NE NTS-katekolamin afferent inhibisyonu | ALEYHTE-YÖN (§5b-3; preprint). |
| 15 | 41173116 / — | 2026 — | hCG lokomosyon (AP-dışı) | KONU-DIŞI. |
| 16 | 41661036 / PMC12958471 | 2026 — AJP-Cell | Sol/sağ nodoz CCK | T402-K2 (taslak). Bu turda tekrar seçilmedi. |
| 17 | 40467923 / PMC12967307 | 2025 — (GLP-1 santral) | State-dependent GLP-1 | Konu-kıyı; K1/K2'nin gerisinde. |
| 18 | 40401525 / PMC12128958 | 2025 — | Vagal OxtR özofagus | KONU-DIŞI (motilite). |
| 19 | 40742020 / PMC12382367 | 2025 — AJP-Reg | CCK reseptör gün-içi sabitliği | ALEYHTE-KAYIT (§5b-4; null). Fig açılmadı, hüküm yok. |
| 20 | — / — | 2026 — preprint | Semaglutid beyin-sapı-hipotalamus | Preprint; K2 hakemli varken seçilmedi. |

**Sıralama ilkesi:** vagal-afferent→NTS nedenselliği ve DVC/PPG devre-keskinliği + Fig-düzeyi n/p varlığı + obez-kolu üstte; T402 kayıtları mükerrerlikten alta. İlk-20 dışı 2191 hit AÇILMADI (kapsam sınırı).

---

## 3. KAYIT K1 — Jiang vd. 2026 (PPG-NTS + PPG-IRT; satiation + obezde sürdürülebilir kayıp; Fig düzeyi)

### KÜNYE
- **Başlık:** Brainstem GLP-1 neurons modulate physiological satiation and drive sustained weight loss in obese mice.
- **Yazarlar / yıl / dergi:** Jiang W, Skoug C, Rodrigues I, Ciabatti E, Gribble FM, Reimann F, Brierley DI, Holt MK, Trapp S / 2026 / Mol Metab 107:102347.
- **DOI / PMID / PMCID:** 10.1016/j.molmet.2026.102347 / PMID 41786245 / PMC13015735 (Europe PMC ile doğrulandı).
- **Tam metne erişildi mi:** evet (PMC tam-metin: Methods + Results Fig 1–6 lejantları + Discussion; abstract VERİ sayılmadı).
- **Supplement okundu mu:** hayır (Suppl Fig 1–6 atıfları metinde var; sayısal hücre taşınmadı).
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T404 VA-77-infra taraması.

### SINIFLANDIRMA
- **D kodu:** **D5** (in vivo fare, AAV-hedefli DTA-ablasyon + hM3Dq-kronik-aktivasyon + rabies-tracing + site-kontrolleri; ablasyon kolu her iki cinsiyet, aktivasyon + naive-kohort karışık; akut + 14-gün kronik + 6-ay ablasyon izlemi).
- **E kodu:** **E4** · **Gerekçe:** kullanılan doz = CNO 2 mg/kg/gün i.p. (kemogenetik; 14 gün) + AAV-DTA ablasyon; insanda ölçülen aralık = insan BOS/serebral PPG-ligand ve NTS-doku maruziyeti bilinmiyor, CNO insan karşılığı yok; oran = hesaplanamaz.
- **İlgili katman(lar):** L2 (NTS/IRT → PVN/ARC/DMH/PBN; vagal-afferent→PPG-NTS girişi dahil) + L4 (GLP-1/PPG) + L7 (mide-germe/duodenal-nutrient satiation bağlamı).
- **İlgili hipotez kartı/kartları:** yok (bu dosya hipotez kartına bağlanmaz; tarama kaydı).
- **Rakip model bağlantısı:** yok (sentez yasak; rakip-model hükmü YOK).

### TASARIM
- **Model sistemi:** fare, erişkin transgenik C57BL/6NJ PPG-Cre / PPG-YFP / PPG-Cre-YFP; 8–34 hafta, her iki cinsiyet (ablasyon kolu her iki cinsiyet; aktivasyon lean/obez Promethion; naive-kohort n=23 karışık).
- **n:** tracing NTS n=2 / IRT n=3; ablasyon PPGDTA n=8 / PPGControl n=8; kronik aktivasyon lean PPGGq n=8 / Control n=8; obez PPGGq n=8 / Control n=8; GLP-1 doku lean n=5 / obez n=6; IPGTT akut n=7 (within) / kronik 8 vs 7. **Biyolojik replikat** hayvan-başına; teknik replikat IHC-kesit.
- **Süre:** ablasyon 6-ay izlem (chow ad lib); kronik aktivasyon 14 gün günlük CNO (karanlık-başlangıcından 30 dk önce) + 6 hafta HFD-obezite indüksiyonu öncesi (45% HFD D12451i, 4.73 kcal/g).
- **Maruziyet / müdahale:** bilateral NTS (obex +0.1/±0.5/−0.35) + IRT (−0.5/±1.1/−1.4) AAV: DTA-ablasyon veya hM3Dq (AAV8/2-hSyn1-DIO-hM3Dq 4.5e12) + CNO 2 mg/kg i.p.; kontrol AAV-tdTomato/mCherry. Diyet: chow 3.1 kcal/g veya 45% HFD.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** PPGControl (aynı AAV-iskele, DTA/Gq-yok) + aynı-diyet; CNO-tüm-gruplara; histoloji (YFP/tdTomato/mCherry + cFos) + PVN-akson-kaybı doğrulaması; hM3Dq-öncesi virus×diet etkileşimi ns (Suppl Fig 5c-d).
- **Randomizasyon:** beyan-yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (üçünde de belirtilmemiş — açık).
- **Birincil sonlanım (önceden belirlenmiş):** beyan-yok (prospektif primer-kayıt yok; K9 belirsiz). Fiili: kümülatif alım (g/kcal) + vücut-ağırlığı (%) + öğün-örüntüsü (boyut/süre/sayı/aralık) + c-Fos + doku GLP-1 + IPGTT-AUC.
- **Ölçüm yöntemi:** Promethion sürekli alım/su/EE/RER + tartı; IHC (cFos, YFP/dsRed/GFP) + rabies-mCherry + aktif-GLP-1 doku-içeriği + IPGTT (1 g/kg i.p., 0/15/30/60/90/120 dk).
- **Kayıt (registry) no ve protokol uyumu:** yok (hayvan çalışması; ön-kayıt bilgisi yok).

### Tasarım kontrol listesi (hayvan)
- [x] Kontrol diyeti eşleştirilmiş sentetik mi — HAYIR (chow 2018C + D12451i HFD; sentetik-eşleştirme yok — kusur olarak işaretli)
- [x] Yağ kaynağı/kompozisyonu belirtilmiş — EVET (D12451i %45 yağ/%35 CHO/%17 sükroz; chow 3.1 kcal/g)
- [x] Sükroz/nişasta eşlenmiş — HAYIR (HFD-vs-chow makro-farklı — diyet-karışımı tavanı)
- [x] Termonötralite belirtilmiş — HAYIR (20–24 °C, %45–65 nem; 12h/12h ışık-kapanış 14:00 — soğuk-stresi tavanı)
- [x] Işık döngüsü / besleme zamanı belirtilmiş — EVET (12h/12h; karanlık-başlangıcı testleri)
- [x] Barındırma (tekli/çoklu) belirtilmiş — KISMEN (Promethion-tekli varsayılan; açık beyan yok — borç)
- [x] Her iki cinsiyet — KISMEN (ablasyon her iki cinsiyet + naive-kohort karışık; aktivasyon kolları dağılımı tam raporlu değil — cinsiyet tavanı)

### VERİ ⟵ *sayılar Fig lejant + Results-metninden; yorum yok*

| Sonlanım | Kontrol (ort ± SEM) | Müdahale (ort ± SEM) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Haritalama: PPG-IRT oranı + hedefleme | toplam PPG (YFP baz) | IRT %31 ± %4; NTS-hedefleme %84 ± %5, IRT-hedefleme %69 ± %7 (n=3/grup) | — | — | — (anatomik sayım) | Fig 1A-B + Results |
| Rabies: vagal-girdi (nodoz ganglion) | — | PPG-NTS: sol+sağ NG'de girdi VAR; PPG-IRT: NG-girdisi YOK (NTS n=2, IRT n=3) | nitel-tracing | — | — | Fig 2D/I + Results |
| Ablasyon Fig 3E: 6-ay ağırlık (chow ad lib) | PPGControl baz (n=8) | PPGDTA ağır (n=8) | — | — | Time×Virus F(1,14)=14.77 p=0.002; post-hoc p=0.012 | Fig 3E |
| Ablasyon Fig 3F: karanlık-fazı alım (6-gün ort) | Control baz | DTA ARTTI; aydınlık-faz ns | — | — | nested t p=0.03 (karanlık); aydınlık ns | Fig 3F |
| Ablasyon Fig 3G: öğün-örüntüsü | Control baz | öğün-boyutu ARTTI + süre UZADI; sayı/aralık ns (satiation-bozukluğu, satiety-korunmuş) | — | — | boyut p=0.004; süre p=0.01; sayı/aralık ns | Fig 3G |
| Ablasyon Fig 3H: nöron-sayısı korelasyonu | — | %kilo-kazanım eğim −0.063±0.013, R2=0.64; öğün-boyutu −0.0072±0.0021, R2=0.53; karanlık-alım −0.050±0.021, R2=0.36; aydınlık ns | — | — | p=0.0004 / 0.005 / 0.03; aydınlık ns | Fig 3H |
| Lean kronik Fig 4: 1. gün | Control (n=8) | 24-sa alım AZALDI; ağırlık −%2.8±%0.8 (gün-1) | — | −%2.8 | 4-sa alım Gün1 p<0.0001; su Gün1 p=0.001; EE Gün1 p=0.005 | Fig 4B-C/E-G + Results |
| Lean kronik Fig 4D: 14-gün kümülatif | Control (n=8) | kümülatif-alım ns; ağırlık ns (etki gün-4 sonrası söndü) | — | — | Virus F(1,14)=2.40 p=0.144 ns; Time×Virus F(13,182)=0.75 p=0.71 ns | Fig 4D-E |
| Obez kronik Fig 5C-D: 14-gün (HFD 6-hf sonrası) | Ob-Control (n=8) | kümülatif-alım AZALDI (gün-11'den itibaren); ağırlık AZALDI (sürdürülebilir) | — | — | alım Time×Virus F(14,168)=3.62 p<0.0001; 4-sa alım Virus F(1,14)=25.03 p=0.0002; ağırlık Virus F(1,14)=11.77 p=0.004 | Fig 5C-D + Results |
| Obez Fig 6C-D: doku GLP-1 + cFos-korelat | lean (n=5) | obez (n=6) hipotalamus aktif-GLP-1 YÜKSEK; beyin-sapı/spinal trend | — | — | hipotalamus p=0.017; naive-kohort (n=23) cFos-% vs ağırlık R2=0.41 p=0.001, yağ-kütlesi R2=0.46 p=0.0005 | Fig 6C-D |
| Obez Fig 6E-F: IPGTT (akut + kronik) | Control AUC baz | PPGGq AUC FARK YOK (açlık-glukozu dahil) | — | — | ns (her iki test) | Fig 6E-F |

- **Dağılım ölçüsü:** tüm hücreler ort ± SEM (SD değil; SEM→SD çevrimi yapılmadı).
- **Baz değer (baseline) ve mutlak ölçek (K8):** KISMEN — ablasyon öncesi ağırlıklar farksız (metin); aktivasyon kolları gün-−1'e normalize (%); Fig bar-yüksekliklerinin mutlak g/kcal hücreleri görüntüde kaldı, sayısal-hücre taşınmadı (uydurma yasak). Yön + F/p tam, mutlak-hücre eksik.
- **Doz–yanıt (K4):** YOK (tek-CNO-dozu 2 mg/kg; doz-eğrisi yok; AAV-titr tek-seviye).
- **Zaman seyri:** etki 3–4 sa içinde başlar (CNO farmakokinetiği); lean sönüm gün-4 sonrası; obez sürdürüm 14 gün; ablasyon etkisi aylar-ölçeğinde (6-ay).
- **Etki büyüklüğü (standardize):** hesaplanmadı (ham-Δ + F/p VERİ'de; havuzlanmış-SD ve d yok; Fig-görüntü hücreleri olmadan standartlaştırma uydurma olur).
- **Dropout / kayıp veri:** kanül/viral-hedef-dışı bırakma sayısı raporlanmamış; ITT/per-protocol beyanı YOK.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1E-F yakın-apozisyon mikrografları + Fig 2E/J şematik girdi-haritası + Fig 4H/5G RER-barları + Suppl Fig 4-6 zaman-serileri — sayısal-hücre olarak alınmadı (görüntü-okuma uydurması yasak).

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) PPG-NTS vagal-afferent girdisi alır, PPG-IRT almaz (rabies Fig 2D/I) ama efferent projeksiyonlar örtüşür (Fig 1C-D) ve NTS→IRT fonksiyonel-sürücü yok (cFos Fig 1G) — paralel-yakınsak devre. (ii) İkili-ablasyon fizyolojik satiation'ı bozar (boyut+süre artar, sayı/aralık korunur) ve 6-ayda ağırlığı artırır; etki nöron-sayısıyla korele (Fig 3E-H). (iii) Günlük kemogenetik sürüş lean'de geçici (gün-1 sonra söner, 14-gün ns), obezde sürdürülebilir hipofaji + kilo-kaybı üretir (Fig 4D vs 5C).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Kronik-kilo veya insan-obezite-sürücülüğü GÖSTERMİYOR — sonlanımlar fare-öğün/ağırlık, 14-gün; diyet-karışımı (chow-vs-HFD) alternatif-açıklama dışlanmadı (yazar-uyarısı). CCK/leptin-bağı GÖSTERMİYOR (bu makalede test edilmedi). DMV-seçici hüküm GÖSTERMİYOR (DVC-paketi; DMV-manipülasyonu yok). Glukoz-homeostaz-faydası GÖSTERMİYOR (akut+kronik IPGTT null, Fig 6E-F).
- **Nedensellik etiketi (K6):** **KATKILI** (gerekçe: iki-yönlü manipülasyon — kayıp-fonksiyon + kazanç-fonksiyon — + site-doğrulamalı histoloji + obez-tekrarı var; ama randomizasyon/körlük yok, doz-eğrisi yok, diyet-karışımı var, kronik-ağırlık 14-günle sınırlı → YETERLİ/GEREKLİ verilmez).
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET (obezite→PPG-cFos/GLP-1 artışı alternatif, Fig 6C-D); ayrıştırıcı veri KISMEN (ablasyon-ağırlık yönü var ama longitudinal-MR ayrışımı yok).
- **İnsana çeviri mesafesi:** ÇOK BÜYÜK — fare-beyin-sapı AAV + günlük-CNO; insan karşılığı yok; 45% HFD + 20–24 °C + Promethion-tekli insan-öğünü değil; kadın/yaşlı/obez-fenotip-kronik-maruziyet bu kayıtta sınırlı → E4 sabit.

### YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "PPG-NTS/IRT öğün-boyutunu belirler, sayısı kilo-kazanımıyla ters-korelidir; obezde günlük aktivasyon sağlam hipofaji + kilo-kaybı sürer, advers-etkisiz; obezite-farmakoterapisi hedefi olabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yön-uyumu VAR (ablasyon + obez-sürdürüm), ama "advers-etkisiz" cümlesi bu makalede sistematik-tolerabilite Fig'iyle desteklenmez (CTA/bulantı-sonlanımı yok — K2'nin alanı); "sayı-korelasyonu" büyük-ölçüde kontrol-fare varyansıyla sürüklenir (yazar-notu); lean-sönüm yazar-çerçevesinde ikincil kalır ama translasyon-sınırlayıcıdır.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (i) Sentetik-diyet-eşleşmesi YOK (chow-vs-HFD makro-farklı; lean-vs-obez farkı diyete de atfedilebilir — yazar-uyarılı). (ii) Termonötralite YOK (20–24 °C). (iii) Randomizasyon/körlük beyanı YOK. (iv) Tracing n=2–3 (haritalama-gücü tavanlı). (v) Mutlak Fig-hücreleri görüntüde kaldı (yön + F/p tam, mutlak-hücre eksik).
- **İstatistik sorunlar:** küçük-n (5–8/grup); çoklu-gün LSD (aile-bazlı-alfa YOK, eşik p<0.01 notu var); tekrarlı-ANOVA küresellik varsayımı raporlanmamış; korelasyonlar nedensel okunamaz (R2 0.36–0.64).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bu turda çekilmedi (borç; MRC/UCL fon notu Fig-dışı).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu turda aranmadı (borç; PPG-NTS-tekli literatürüyle kısmi-örtüşme var ama ikili-hedef tekrarı bu kayıtta YOK).

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (Fig-taraması; iddia-defterine satır yazılmaz — kural gereği boş).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (aynı gerekçe; lean-sönüm ve glukoz-null VERİ-bölümünde tavanlandı, ledger-hükmü üretilmedi).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** T402 va086-infra-nts-dmv.md (Hayes 2009 / Ruiter 2010 / Kinzig 2002 — hindbrain-GLP-1/leptin devre-altlığı, hüküm-birleştirilmedi); T402 va086-infra-kaynak-tarama.md (Marongiu 2025 / Ritchey 2026 taslaklar — Fig-borcu sürer); Wang 2025 Nat Neurosci (cNTS-alt-tipleri, §5b-5) ile yan-yana okuma adayı.
- **Açtığı veri açığı:** (`veri-aciklari.md` dosyasına dokunulmadı; not olarak) dişi-fare NTS/IRT doz-eğrisi YOK; kronik-NTS-seçici (IRT-dışı) aktivasyonun obez-sürdürümü YOK; insan NTS/IRT-doku veya BOS-eşli öğün-yanıtı YOK; DMV-seçici manipülasyon YOK.

---

## 4. KAYIT K2 — Yacawych vd. 2026 (tek DVC devresi: GLP1RA aversion + anoreksi; NTS-vs-AP ayrışımı; Fig düzeyi)

### KÜNYE
- **Başlık:** A single dorsal vagal complex circuit mediates the aversive and anorectic responses to GLP1R agonists.
- **Yazarlar / yıl / dergi:** Yacawych WT, Wang Y, Zhou G, Hassan S, Bodur C, Walters E, Santinga JG, Sass F, deVaux M, Kernodle S, Wu I, Brown JM, Belmont-Rausch D, Rupp AC, Tomlinson AJ, Lin Z, VanTongeren E, Secher A, Raun K, Pers TH, Seeley RJ, Myers MG Jr, Qiu W / 2026 / J Clin Invest 136(21):e193743.
- **DOI / PMID / PMCID:** 10.1172/JCI193743 / PMID 42742987 / PMC13722397 (Europe PMC ile doğrulandı; Ocak-2025 bioRxiv ön-baskısının hakemli sürümü).
- **Tam metne erişildi mi:** evet (PMC tam-metin: Methods + Results Fig 1–5 + Suppl atıfları + Discussion; abstract VERİ sayılmadı).
- **Supplement okundu mu:** hayır (Suppl Fig 1–8 atıfları metinde var; sayısal hücre taşınmadı).
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T404 VA-77-infra taraması.

### SINIFLANDIRMA
- **D kodu:** **D5** (in vivo fare, Cre-bağımlı TetTox-susturma + Glp1rLoxTB-site-reaktivasyonu + hGLP1R-aşırı-ifade; Lira/Sema/TZP kronik-kolları; AP+NTS site-kontrolleri + ISH/IR-doğrulama + CTA/FOS-ayrışımı).
- **E kodu:** **E4** · **Gerekçe:** kullanılan doz = Lira 400 µg/kg i.p. (akut) + Lira/Sema/TZP günlük (5–7 gün, HFD-obez); NTS/AP-reaktivasyon insan-sistemik-GLP1RA farmakolojisine eşlenemez (site-restoresyon yapay-zemin); insanda ölçülen aralık = insan DVC-doku maruziyeti bilinmiyor; oran = hesaplanamaz.
- **İlgili katman(lar):** L2 (NTS/AP-DVC → PBN-CGRP; vagal-afferent→NTS girişi bağlamı) + L4 (GLP-1R) + L7 (HFD-obezite, gastrik-boşalma).
- **İlgili hipotez kartı/kartları:** yok (tarama kaydı; karta bağlanmaz).
- **Rakip model bağlantısı:** yok (sentez yasak).

### TASARIM
- **Model sistemi:** fare; Glp1rCre, Glp1rfl/fl, Glp1rLoxTB/LoxTB (null-zemin), PirtCre (AP-seçici), Rosa26-Sun1-sfGFP; ergen-erişkin, dişiler+erkekler karışık (AP-kolları 2E/2D dahil; NTS-kolu erkek-ağırlıklı + dişi-karışık reaktivasyon kolları).
- **n:** Fig1 AP-TT n=4 + Ctrl n=10 (chow6hf+HFD6hf); NTS-TT n=4 + Ctrl n=5 (chow5hf+HFD7hf); alım-alt-kolları n=5–8; Fig2 ISH n=3–4/genotip; akut-Lira n=5–10/genotip; Fig3-4 kronik n=5–10 (TZP WT n=23, AP-Re n=16–17); Fig5 OX n=7 vs 10, FOS n=4/grup. **Biyolojik replikat** hayvan; teknik replikat ISH/IHC-kesit.
- **Süre:** susturma-izlemi chow 5–6 hf + HFD 6–7 hf; kronik-GLP1RA vehicle-2gün + Lira/Sema/TZP 5–7 gün + vehicle 1–2 gün (HFD-obez zeminde; lean-Lira kolu ayrı).
- **Maruziyet / müdahale:** AP veya NTS AAV-DIO-TetTox-GFP (susturma); AP PirtCre-reaktivasyon veya NTS AAV-Cre-GFP-reaktivasyon (Glp1rLoxTB null-zeminde); NTS hGLP1R-aşırı-ifade (AAV-hSyn-DIO-hGLP1R) + hGLP1R-seçici AZD0186 (oral-gavaj). GLP1RA: Lira (akut 400 µg/kg i.p.; kronik günlük), Sema/TZP günlük.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** AAV-tdTomato/saline Ctrl + Glp1rWT + Glp1rKO (null) + vehicle-günleri (her-hayvan-bazlı); kanül-yeri ISH (Glp1r) + GLP1R-IR + Lira-uyarımlı PBN-FOS (%70-azalma AP-TT-doğrulaması) + inaktif-ligand ve LiCl-CTA-pozitif-kontrolleri (Suppl).
- **Randomizasyon:** beyan-yok (ağırlık-eşleme anlatılmış, rastgele-atama beyanı yok) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş — açık).
- **Birincil sonlanım (önceden belirlenmiş):** beyan-yok (K9 belirsiz). Fiili: günlük alım (baz-normalize) + ağırlık-değişimi (%) + 4-sa akut-alım + paracetamol-gastrik-boşalma + CTA-tercihi + PBN/NTS-FOS.
- **Ölçüm yöntemi:** tartılı-chow/HFD alımı + vücut-ağırlığı + ISH (Glp1r) + IR (GLP1R/hGLP1R/FOS/GFP) + iki-şişe CTA + paracetamol-kan-konsantrasyonu (15 dk).
- **Kayıt (registry) no ve protokol uyumu:** yok (dönem-öncesi değil ama prospektif-kayıt yok).

### Tasarım kontrol listesi (hayvan)
- [x] Kontrol diyeti eşleştirilmiş sentetik mi — HAYIR (chow + HFD; sentetik-eşleştirme yok)
- [x] Yağ kaynağı/kompozisyonu belirtilmiş — KISMEN (HFD beyanlı; formül-detayı Fig-dışı — borç)
- [x] Sükroz/nişasta eşlenmiş — HAYIR
- [x] Termonötralite belirtilmiş — HAYIR (oda-sıcaklığı varsayılan)
- [x] Işık döngüsü / besleme zamanı belirtilmiş — EVET (karanlık-başlangıcı enjeksiyonları)
- [x] Barındırma belirtilmiş — BORÇ (açık beyan Fig-dışı)
- [x] Her iki cinsiyet — KISMEN (AP-kolları karışık; NTS-TT erkek; TZP dişi-alt-grup raporlu — cinsiyet tavanı)

### VERİ ⟵ *sayılar Fig lejant + Results-metninden; yorum yok*

| Sonlanım | Kontrol (ort ± SEM) | Müdahale (ort ± SEM) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Fig1 C-F: susturma, chow→HFD | Ctrl baz (AP-Ctrl n=10; NTS-Ctrl n=5–6) | AP-TT: alım+ağırlık FARK YOK (chow+HFD); NTS-TT: chow ns, HFD ~%25 fazla-alım + ~2-kat fazla-kazanım | — | AP ns; NTS-HFD ~+%25 alım | Fig1E-F ANOVA-interaksiyon p<0.05 (NTS); Fig1C-D ns (AP) | Fig 1C-F + Results |
| AP-TT doğrulama: Lira-uyarımlı PBN-FOS | Ctrl PBN-FOS baz | AP-TT ~%70 AZALDI (GLP1R-IR hücre-sayısı korunmuş) | — | ~−%70 | Suppl Fig 2 (nitel-yüzde, metin) | Suppl Fig 2-3 + Results |
| Fig2 E-F: akut-Lira 4-sa (HFD) + mide-boşalma | WT ~%80 baskı (n=7); KO null (n=5) | NTS-Re ~%35 baskı (n=5); AP-Re ~%60 baskı (n=10); paracetamol: WT/NTS-Re/AP-Re baskılı, KO değil | — | WT −%80; AP −%60; NTS −%35 | 2-way ANOVA Tukey; paracetamol 1-way Tukey (p<0.05 eşiği) | Fig 2E-F + Results |
| Fig3 A-B: lean-Lira 7-gün | WT baz-normalize (n=6–7) | WT/AP-Re gün-1 ~−%40 sonra bazale-dönüş; NTS-Re/KO null | — | gün-1 ~−%40 | RM-ANOVA Tukey (harf-farkı p<0.05) | Fig 3A-B |
| Fig3 C-F: obez-Lira 5–7 gün | WT sürdürülebilir-baskı (n=6) | AP-Re WT-benzeri sürdürülebilir; NTS-Re/KO null | — | — | RM-ANOVA (C-E) + toplam-kayıp 1-way (F) p<0.01–0.0001 (WT/AP vs KO/NTS) | Fig 3C-F |
| Fig4: obez-Sema/TZP 7-gün | WT baz (Sema n=6; TZP n=23) | AP-Re WT-benzeri (Sema tam; TZP dişide ~%50-eksik); NTS-Re/KO null | — | TZP-dişi-AP ~−%50-eksik | RM-ANOVA + 1-way (D/H) p<0.05–0.0001 | Fig 4A-H + Suppl Fig 8 |
| Fig5: NTS-hGLP1R-OX + Sema/AZD0186 | WT (n=7) | OX (n=10): Sema-alım/ağırlık FARK YOK; AZD0186 7-gün FARK YOK (NTS-FOS ARTTI, n=4/grup) | — | — | alım/ağırlık ns; FOS 2-way Tukey p<0.01–0.0001 (akut-aktivasyon var, kronik-etki yok) | Fig 5C-O + Results |

- **Dağılım ölçüsü:** ort ± SEM (tümü); SEM→SD çevrimi yapılmadı.
- **Baz değer (baseline) ve mutlak ölçek (K8):** KISMEN — alım/ağırlık vehicle-bazına normalize (%); mutlak g/gün Fig-barlarında kaldı, sayısal-hücre taşınmadı (uydurma yasak). Akut-%baskılar metinde (~%80/%60/%35/~%25/~2-kat) yön + p tam.
- **Doz–yanıt (K4):** YOK (tek-Lira-akut-dozu 400 µg/kg; Sema/TZP tek-rejim; doz-eğrisi yok).
- **Zaman seyri:** akut 4-sa; kronik 5–7 gün (lean-sönüm gün-3 sonrası; obez-sürdürüm); susturma-aylar (5–7 hf HFD).
- **Etki büyüklüğü (standardize):** hesaplanmadı (normalize-% + F/p VERİ'de; SD/d yok).
- **Dropout / kayıp veri:** viral-hedef-dışı dışlamalar Suppl'da kısmi (AP-sızıntı notu var); ITT/per-protocol YOK; TZP-dişi-alt-grup küçük-n (n=4 NTS-Re).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2B-D ISH-haritaları + Suppl Fig 4 snRNA-Pirt + Suppl Fig 5 IR/CTA/FOS + Suppl Fig 7-8 ağırlık/kovaryat — sayısal-hücre alınmadı.

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) Fizyolojik-fren NTS-Glp1r'dedir (NTS-susturma HFD'de alım/ağırlık artırır; AP-susturma null, Fig 1). (ii) Farmakolojik-kayıp NTS-değil AP-aracılıdır (null-zeminde AP-reaktivasyon Lira/Sema/TZP-sürdürümünü kurtarır; NTS-reaktivasyon akut-kısmi dışında kurtarmaz, Fig 3-4). (iii) NTS-doz-artırımı bile kurtarmaz (hGLP1R-OX NTS-FOS üretir ama 7-gün alım/ağırlık null, Fig 5) — anatomi-seviyesinde ayrışmazlık.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** NTS-aktivasyonun etkisizliğini GÖSTERMİYOR (DREADD-aktivasyon alımı baskılar — Suppl Fig 1; başarısız olan GLP1RA-aracılı NTS-sürüşüdür). AP-hedefli bulantısız-kilo-kaybı GÖSTERMİYOR (AP hem aversion hem anoreksiyi taşır; ayrışma bu devrede YOK). İnsan-GLP1RA-bulantı ayrışabilirliği GÖSTERMİYOR (CTA kemirgen-vekil; insan-bulantı bu kayıtta YOK). DMV-seçici hüküm GÖSTERMİYOR (DVC-paketi).
- **Nedensellik etiketi (K6):** **KATKILI-AYRIŞTIRICI** (gerekçe: çift-dissosiyasyon — susturma + null-zemin-reaktivasyon + aşırı-ifade-kurtarmaması — + ISH/IR/PBN-FOS-doğrulamaları; ama randomizasyon/körlük yok, doz-eğrisi yok, AP-sızıntı kısmi, dişi-TZP-küçük-n → YETERLİ/GEREKLİ verilmez).
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET (Glp1r-yokluğu→HFD-kazanım artışı alternatif); ayrıştırıcı veri KISMEN (reaktivasyon-kurtarma yönü var ama gelişimsel-kompanzasyon dışlanmadı).
- **İnsana çeviri mesafesi:** ÇOK BÜYÜK — fare-DVC Cre/LoxTB + günlük-GLP1RA; insan-DVC maruziyeti ve bulantı-eşiği bu kayıtta YOK; HFD + oda-sıcaklığı + erkek-ağırlık insan-öğünü değil → E4 sabit.

### YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Aversif-olmayan NTS-Glp1r fizyolojik tokluğu frenler ama GLP1RA-kilo-kaybına aracılık etmez; AP-Glp1r hem kilo-kaybını hem aversiyonu taşır; mevcut GLP1RA'ların bulantı/iştah-baskısı nöroanatomik-düzeyde ayrışamaz."
- **Veriyle uyumlu mu:** evet (temkinli-çift-hüküm) · **Fark nerede:** "ayrışamaz" cümlesi bu DVC-çiftiyle sınırlıdır (hipotalamus/nodoz-dışı devreler dışlanmadı); TZP-dişi-eksiklik yazar-notunda PirtCre-mozaisizm spekülasyonudur (Fig-dışı).

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (i) AP↔NTS viral-sızıntı riski (NTS-Re'de az-sayıda AP-Glp1r + PVT-ektopik; AP-KO'da %60-IR-azalma — tam-değil). (ii) Randomizasyon/körlük YOK. (iii) Sentetik-diyet-eşleşmesi + termonötralite YOK. (iv) Mutlak g/gün hücreleri Fig-barlarında kaldı. (v) TZP-dişi-alt-grup küçük-n + AP-reaktivasyon-mozaisizmi (cinsiyet-tavanı).
- **İstatistik sorunlar:** küçük-n (4–10/grup; TZP-WT hariç); çoklu-gün Tukey (aile-alfa tartışmasız); küresellik varsayımı raporlanmamış; CTA-duyarlılığı protokole-bağımlı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Novo Nordisk-yazarları (Secher, Raun, Qiu-R&D) + Myers/Seeley akademik; tasarım-karşılaştırıcı denetiminde dikkat-sinyali, geçersiz-kılmaz. Bu turda fon-metin çekilmedi (borç).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu turda aranmadı (borç); bioRxiv→JCI aynı-ekip tekrarı bağımsız sayılmaz.

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (Fig-taraması; iddia-defterine satır yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (aynı gerekçe; NTS-ilaç-hedefi itirazı VERİ-bölümünde tavanlandı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** K1 (Jiang 2026) ile yan-yana okuma (PPG-aktivasyon obez-sürdürümü vs GLP1RA-NTS-yetmezliği — sentez YOK, yalnızca devre-karşılaştırması); T402 va086-infra-nts-dmv.md (Kinzig 2002 4V-anoreksi/CTA-ayrışımı — K2'in klasik-öncülü); AP-GLP1R→NTS preprinti (hakemli-dışı, Fig-borcu).
- **Açtığı veri açığı:** (deftere yazılmadı; yalnızca not) dişi-NTS-Re güçlendirilmiş-n TZP-tekrarı YOK; insan-DVC GLP1R-okupans + bulantı-eşli öğün-yanıtı YOK; DMV-seçici GLP1R-manipülasyonu YOK.

---

## 5. İNSAN-KAYDI YOKLUĞU + ALEYHTE-VERİ (dolu)

### 5a. İnsan-kaydı YOK (yokluk beyanı)
- İlk-20 hitte vagal-afferent/NTS/DVC ekseninde **birincil-sonlanımı insan beslenmesi/kilosu olan HİÇBİR Fig-kaydı YOKTUR.**
- K1/K2 insan-verisi içermez (fare-DVC/PPG; E4 sabit). En yakın insan-verisi adayı YOK: ilk-20'deki derleme/görüşler D0'dır — veri değil, yalnızca kaynak-madenciliği havuzudur.
- Leptin ekseni: insan LepR-vagal kaydı YOK (bu turda test edilmedi). DMV ekseni: DMV-özgül manipülasyon K1/K2'de YOK (DVC-paketi tavanı). NTS ekseni: insan-NTS kaydı YOK.
- Bu bir "etki yoktur" hükmü DEĞİLDİR; **kayıt-yokluğu** beyanıdır (ölçüm-tavanı değil, tarama-kapsam beyanı: ilk-20 + 2026-11-06 damgası).

### 5b. Aleyhte-veri (ilk-20 içinden + Fig-içi-null'lar; VERİ değil-yön değil, Fig-sayılı null'lar ayrıca işaretli)
1. **Onimus 2026 (#5, Br J Pharmacol, abstract-düzeyi):** periferik CB1 blokajı DIO-farede alımı baskılar + yağ-oksidasyonuna kaydırır; NTS/AP/PBN + ARC/PVH c-Fos artırır; **AMA** subdiyafragmatik vagotomi beyin-sapı aktivasyonunu silerken **hipotalamik katılımı ve anoreksijenik/metabolik faydayı SİLMEZ**; CCK/GLP-1 antagonistleri bloklamaz. YÖN: vagal-afferent bu bağlamda GEREKLİ DEĞİL (tavan D4/E3; Fig açılmadı).
2. **Hashiuchi 2026 (#10, Sci Signal, abstract-düzeyi):** obezde vagal aktivasyon beklenen erken-insülin artışını ÜRETMEZ; gecikmiş-insülin DÜŞÜŞÜ üretir (nNOS-bağımlı). YÖN: "vagus = anoreksijenik/metabolik-iyi" genellemesine ters-yön (tavan D4/E3).
3. **Fernandes 2026 preprint (#14, abstract-düzeyi):** norepinefrin NTS-katekolamin nöronlarında afferent-aktivasyonu inhibe eder. YÖN: vagal→NTS sürüşü kapılı/modüle (preprint + Fig-borcu → hükümsüz, yalnızca not).
4. **Zaman-sabitliği null'u (#19, AJP-Reg, abstract-düzeyi):** sıçan vagal-afferent CCK-reseptör ekspresyon/sinyali gün-içinde SABİT. YÖN: sirkadiyen-modülasyon iddiasına null (Fig açılmadı → tavan).
5. **Wang 2024/2025 Nat Neurosci (web-tamamlayıcı, abstract-düzeyi):** 18 cNTS-Cre taramasında Th+ cNTS özofageal-mekanik/vagal-hızlı-geribildirim; **Gcg+ cNTS intestinal-nutrient/kümülatif-kalori (uzun-süreli satiation) portal-ven–spinal-yolla taşınır, vagal-duyusal DEĞİL.** YÖN: "Gcg/PPG = vagal" genellemesine sınır (Fig açılmadı → tavan; K1-ile yan-yana okuma adayı, sentez YOK).
6. **K1-içi null (Fig-sayılı):** lean-14-gün kümülatif-alım/ağırlık ns (Virus p=0.144; Time×Virus p=0.71) + IPGTT akut/kronik AUC ns (Fig 4D, 6E-F). YÖN: PPG-sürüşün her-zeminde sürdürülebilir-fayda iddiasına iç-tavan.
7. **K2-içi null (Fig-sayılı):** NTS-Re Lira/Sema/TZP-sürdürümü null (Fig 3-4) + NTS-hGLP1R-OX 7-gün null (FOS-artışına rağmen, Fig 5). YÖN: "NTS-GLP1R = ilaç-hedefi" basit-okumasına iç-tavan; AP-ayrışmazlığı güçlendirir.

### 5c. Elenen-güçlü-aday notu (neden K1/K2 dışında kaldı)
- **Li 2026 EA/DVC-LepR (T402 #18):** tek-DMV/NTS-LepR kaydı ama EA-çok-bileşenli + nedensel-LepR-manipülasyonu YOK + n=10/grup IF + Çince-dergi + abstract-only → D4/E3 taslak; K1/K2 mekanik-keskinlikte geride. DMV-tek-kayıt olarak saklanır, hüküm vermez.
- **Acupuncture-vagal-GLP-1-ARC 2026 (#11, PMC12781781):** vagotomi/GVND-atenüasyon var ama EA-konfounderı ayrışmaz → destek-tavanlı, seçilmedi.
- **Marongiu 2025 / Ritchey 2026 (T402 K1/K2):** Fig-borcu T402'de durur; bu turda mükerrer-seçim yapılmadı (arşiv-bağlamı §6'da).

---

## 6. KAPANIŞ VE BORÇLAR

- **Kaynak-sayısı:** taranan 20 · kayda alınan 2 (K1 Jiang 2026, K2 Yacawych 2026; ikisi de Fig-düzeyi, D5/E4, iddia üretmez).
- **Arşiv-bağlamı (sentezsiz not):** dağınık-vagal kayıtlar (`va77-kayit-taramasi.md` 5+5 + `va77-k5b-emsal.md` düzeltmesi) + T402 `va086-infra-nts-dmv.md` (Hayes/Ruiter/Kinzig Fig-üçlüsü) + T402 `va086-infra-kaynak-tarama.md` (Marongiu/Ritchey taslak-ikilisi) ile bu dosya yan-yana okunur; hüküm-birleştirme YAPILMADI (sentez yasağı). Tek-arşiv-derleme bu turun kapsamı değildir; `00_ARSIV/`e yazılmadı.
- **Borçlar (bu dosyada, deftere yazılmadı):** K1 Suppl Fig-sayıları (tracing-hücre-sayıları, RER/EE-günlük-hücreleri, naive-kohort yaş-kovaryat Fig S6) + K2 Suppl Fig-sayıları (PBN-FOS-%70 ham-hücreleri, CTA-tercih-oranları, ISH/IR-hücre-sayıları, dişi-TZP-mozaisizm) + ilk-20 dışı 2191 hit açılmadı + web-koldan Fig-sayısı taşınmadı + fon/COI-metin borcu (K1) + bağımsız-tekrar araması borcu.
- **Yasaklara uyum beyanı:** abstracttan hüküm YOK; VERİ tabloları Fig-lejantlı, mutlak-hücre-eksikleri borç-etiketli, uydurma YOK; ledger/Z/sentez YOK; chunk/INDEX/peer/trap dosyasına dokunulmadı; iddia-defterine satır yazılmadı; yazar cümleleri YAZAR İDDİASI bölümünde izole edildi.
