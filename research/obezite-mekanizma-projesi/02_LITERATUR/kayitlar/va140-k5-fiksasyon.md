# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Effects of Chemical Fixation on Stimulated Raman Scattering Microscopy
- **Yazarlar / yıl / dergi:** Ceconello C, Han W, Manifold B, Polli D, Streets A / 2026 / Anal Chem 98(39):28666–28677 (bioRxiv 2025.11.11.687741 v1 ön-baskısından dergi sürümü)
- **DOI / PMID:** 10.1021/acs.analchem.6c01478 / PMID 42915705 / PMCID PMC13647981 (ön-baskı PMID 41292953 / PMCID PMC12642476)
- **Tam metne erişildi mi:** evet (PMC tam-metin + Fig 1–6 + Methods okundu; abstract VERİ olarak KULLANILMADI → kayıt **taslak değildir**)
- **Supplement okundu mu:** evet (SI PDF: Fig S1 fiksatif-karışımlarının Raman spektrumu + Fig S2 PCA + Fig S3 background-noise zoom + Fig S4–S7 cross-talk/ZNCC + Fig S8–S13 dağılım/tekrar + Table S1 hücre/replikat sayımı + Table S2 2920 cm⁻¹ % değişim + Table S4 hücre-alanı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T450 VA-140-K5 (ALEHTE)

## SINIFLANDIRMA
- **D kodu:** D0 (insan/obezite modeli değil; HeLa metodoloji çalışması — GUIDELINE §3.1)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = fiksatif konsantrasyonu (4% PFA / 10% NBF / 1.5% GA / 10% MeOH / 70% EtOH, dakika-mertebesi) ; insanda ölçülen aralık = yok (doku Raman-siyanür insan ölçümü YOK) ; oran = hesaplanamaz (maruziyet-dozu kavramı uygulanamaz)
- **İlgili katman(lar):** L1 (moleküler-görüntüleme / Raman-spektral yöntem tavanı)
- **İlgili hipotez kartı/kartları:** VA-140 K5 (fikse-dokuda 2130/2080 cm⁻¹ "siyanür" ataması)
- **Rakip model bağlantısı:** M-EBM toksisite koluna KARŞI-not (fikse-tek-başına 2130/2080 bandı endojen-siyanür delili olarak kullanılamaz)

## TASARIM
- **Model sistemi:** hücre hattı; HeLa (UC Berkeley Tissue Culture Facility), DMEM + 10% FBS + 1% PenStrep, 37 °C / 5% CO₂; 20–30% konfluens ekim, ~50% konfluens deney. İnsan popülasyonu YOK
- **n:** toplam 2325 hücre ; grup başına 308–604 hücre/koşul (6 koşul: live + 5 fiksatif, her koşulda n>376; koşul başına 6–10 biyolojik replikat, koşul başına 5–6 bağımsız deney) ; **biyolojik replikat** 6–10/koşul (Table S1) / teknik replikat hiperspektral voksel (alan-başına 512×512 piksel, 212×212 µm² FoV başına 4–6 FoV/lam)
- **Süre:** fiksasyon: cross-linkerlar (PFA/NBF/GA) oda sıcaklığında 15 dk; alkoller (MeOH/EtOH) −20 °C'de 10 dk; canlı görüntüleme medyadan çıkarıp PBS-sandviçte 30–40 dk içinde
- **Maruziyet / müdahale:** (1) 4% PFA (PBS, pH-dengeli, hazır); (2) 10% NBF (PBS); (3) 1.5% GA (PBS); (4) 10% MeOH (moleküler-su, −20 °C); (5) 70% EtOH (moleküler-su, −20 °C); TEK konsantrasyon + TEK süre/fiksatif (doz-yanıt YOK)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** canlı (unfixed) HeLa + PBS-sandviç; ek olarak fiksatif-karışımlarının kendisinin Raman spektrumu (Fig S1) ve %25 DMSO kalibrasyon-solüsyonu ile alan-düzeltmesi; çözücü-kontrolü uygulanabilir-değil (fiksatif = müdahale)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz — (Cellpose-SAM otomatik segmentasyon; körleme raporlanmadı)
- **Birincil sonlanım (önceden belirlenmiş):** YOK (kayıt/protokol yok; keşifsel metodoloji: SRS şiddet + spektral-şekil + morfoloji karşılaştırması)
- **Ölçüm yöntemi:** SRS mikroskopi (Insight DS+ 80 MHz; Stokes 1040 nm + pump 799 nm; CH-gerilme 2820–3012 cm⁻¹, 16 spektral nokta, 12.62 cm⁻¹ adım; 20/25 mW Pump/Stokes; 60× NA 1.2 su-immersiyon + NA 1.4 yağ-kondanser; lock-in SRL; DMSO-kalibrasyon + alan-düzeltmesi; Cellpose-SAM maske + N-FINDR n=3 unmixing + NNLS; ANOVA + Tukey HSD; bootstrap %95 CI)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) yok (hücre-metodoloji, ön-kayıt yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **uygulanamaz (hücre)**
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — **uygulanamaz**
- [ ] Sükroz/nişasta eşlenmiş — **uygulanamaz**
- [ ] Termonötralite belirtilmiş (___ °C) — **uygulanamaz (37 °C inkübatör)**
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — **uygulanamaz**
- [ ] Barındırma (tekli/çoklu) belirtilmiş — **uygulanamaz**
- [ ] Her iki cinsiyet — **uygulanamaz (HeLa; donör-cinsiyet raporlanmadı)**

Hücre çalışması ise (§3.4):
- [x] Besiyeri glukozu ___ mM · insülin ___ nM — **glukoz/insülin mM/nM raporlanmadı (DMEM + 10% FBS + 1% PenStrep yalnızca)**
- [x] Serum tipi/konsantrasyonu FBS %10
- [ ] O₂ gerilimi ___ % — **raporlanmadı (%5 CO₂ yalnızca)**
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — **uygulanamaz (yağ-asidi yüklemesi yok)**
- [ ] Hücre hattı + pasaj no HeLa (UCB-TCF) + pasaj no **raporlanmadı**
- [x] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — **evet (hiperspektral SRS + N-FINDR lipid/protein ayrıştırması, yalnızca boyama değil)**

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 2920 cm⁻¹ tek-hücre ortalama SRL şiddeti (alan-normalize) | live = referans (0) | GA +%16 artış | +0.16×live | +%16 | bootstrap %95 CI (Fig 2g hata-barları); ANOVA+Tukey **** | Fig 2a–g + Table S2 |
| 2920 cm⁻¹ tek-hücre ortalama SRL şiddeti | live = referans | PFA −%18 azalış | −0.18×live | −%18 | bootstrap %95 CI; Tukey anlamlı | Fig 2g + Table S2 |
| 2920 cm⁻¹ tek-hücre ortalama SRL şiddeti | live = referans | NBF (formalin) −%16 azalış | −0.16×live | −%16 | bootstrap %95 CI; Tukey anlamlı | Fig 2g + Table S2 |
| 2920 cm⁻¹ tek-hücre ortalama SRL şiddeti | live = referans | EtOH −%16 azalış | −0.16×live | −%16 | bootstrap %95 CI; Tukey anlamlı | Fig 2g + Table S2 |
| 2920 cm⁻¹ tek-hücre ortalama SRL şiddeti | live = referans | MeOH −%24 azalış | −0.24×live | −%24 | bootstrap %95 CI; Tukey anlamlı | Fig 2g + Table S2 |
| Spektral-şekil benzerliği S=−log(1−r), live'a karşı | live-live = tavan | PFA S=5.3 (en yüksek) | — | — | 200 hücre×100 bootstrap Pearson r | Fig 3a |
| Spektral-şekil benzerliği S | live = referans | GA S=5.2; NBF S=4.5; EtOH S=3.8; MeOH S=3.3 | — | — | aynı bootstrap | Fig 3a |
| Hücre alanı (ortalama) | live 488 µm² | GA hafif azalış (bioRxiv Tab S6 −%3.7); PFA hafif şişme (+%6.9); NBF şişme; EtOH hafif büzüşme; MeOH belirgin büzüşme | — | GA ~−%4; PFA ~+%7 mertebesi | Tukey HSD (GA ve EtOH dağılım-farkı anlamsız ama EtOH bimodal-geniş) | Fig 5a–b + Table S4 / Tab S6 |
| Lipid-kanalı (2850 cm⁻¹) anlamlılık | live referans | PFA en küçük değişim (Welch p>0.01); GA/NBF/EtOH/MeOH p<0.0001 mertebesi | — | — | Welch t + Tukey HSD; Glass's delta Fig 4g–h | Fig 4a–h + Fig S9–S10 |
| Fiksatif-karışımının kendi Raman spektrumu | — | 5 karışımın spektrumu ayrı ölçüldü (blank-kontrol) | — | — | — | Fig S1 (SI) |
| N-FINDR endmember sayısı / varyans | — | n=3 (lipid + protein + gürültü/background); PCA ilk anlamlı 2 bileşen %90.6 açıklanan varyans | — | — | — | Fig 3b–c + Fig S2–S3 |
| Hücre/replikat sayımı | — | toplam 2325 hücre; 308–604/koşul; 6–10 biyolojik replikat/koşul; 5–6 bağımsız deney | — | — | — | Table S1 |

- **Dağılım ölçüsü:** Fig 2g = bootstrap %95 CI (1000 resample, koşul-ortalaması); Fig 4g–h, Fig 5a = strip-plot (elmas=mean, kalın çizgi=medyan, kutu=0.25/0.75, bıyık=1.5×IQR) + Tukey HSD *,**,***,****; SEM/SD çevrimi YOK (ham rapor aynen korundu)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) live-hücre SRS şiddeti bazal-ölçek; mutlak konsantrasyon (mM) YOK — SRL lineer-konsantrasyon orantısına dayanır ama kalibrasyon-eğrisi/iç-standart ile µM ölçeği verilmedi; 2130/2080 cm⁻¹ sessiz-bölge bazal-konsantrasyonu BU çalışmada ÖLÇÜLMEDİ
- **Doz–yanıt (K4):** kaç doz seviyesi 1/fiksatif (tek konsantrasyon×tek süre) ; monotonik mi ölçülmedi ; eğrinin şekli YOK
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü YOK (akut 10–15 dk fiksasyon, tek zaman noktası; kronik maruziyet YOK)
- **Etki büyüklüğü (standardize):** Fig 4–5'te Glass's delta (Δ) raporlandı (sayı SI-figürde; bu kayda sayısal Δ TAŞINMADI — yön + anlamlılık korundu: GA-artış, PFA/NBF/alkol-azalış, Tukey anlamlı)
- **Dropout / kayıp veri:** hücre-düzeyi kayıp % raporlanmadı; FoV başına 4–6 alan, 2–6 FoV/lam tarandı; seçim-kriteri belirtilmedi (ITT / per-protocol uygulanamaz)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** (i) % değişimler Table S2'den (±%16–24 bandı); (ii) S-skorları Fig 3a ısı-haritadan (5.3/5.2/4.5/3.8/3.3); (iii) 488 µm² live-alan Fig 5 + metinden; (iv) fiksatif-spektrumları yalnızca Fig S1'de (sayı-tablosu YOK)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - Fiksasyon Raman sinyalini KANTİTATİF olarak değiştirir: en "iyi" PFA bile live'a göre 2920 cm⁻¹'de −%18 kaydırır (Fig 2g/Table S2), GA +%16 artırır; yani fikse-tek-başına şiddet farkı BİYOLOJİ olarak okunamaz — live-kontrol şarttır.
  - Fiksatifin KENDİ Raman spektrumu vardır (Fig S1): blank-fiksatif kontrolü olmadan sessiz-bölge dahil herhangi bir bandın endojen sayılması kontaminasyon-şüphesi taşır; yazarlar N-FINDR'ı özellikle "fiksasyon artefaktını spektral-özelliklere KATmamak için" yalnızca unfixed-piksel alt-kümesinde çalıştırdı (Fig 3b yöntemi) — fiksasyonun artefakt-üretici olduğu yazar-yöntemince de kabul edildi.
  - Spektral-ŞEKİL bile en iyi koşulda bozulur: PFA S=5.3 ve GA S=5.2 finite (sonsuz-değil), NBF S=4.5, alkoller S=3.3–3.8 (Fig 3a); formalin şiddetçe PFA'ya yakın (−%16) ama şekilce daha bozuk; yani "PFA zararsız" okuması YANLIŞTIR.
  - Background/off-cell ayrı bir endmember olarak izole edildi (Fig 3b endmember-3 + Fig S3 zoom): floresans/background-düzeltmesi yapılmadan bant-yüksekliği okumak artefakt üretir — Jastrzebska-2003-tip GA-floresans-zemini sorunu bu çalışmanın alan-düzeltme + DMSO-kalibrasyon zorunluluğunda da görünür.
  - **Bu yüzden ALEHTE:** fikse-kesitte tek-başına görülen 2130/2080 cm⁻¹ bandını "endojen siyanür/SCN⁻ artışı" sayan K5 yorumu, live-kontrol + fiksatif-only-spektrum + background-kontrolü olmadan GEÇERSİZDİR; en azından PFA/GA mertebesinde (%16–18) sistematik kayma payı düşülmeden k claims üretilemez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Bu çalışma SESSİZ-BÖLGEYİ (2130/2080 cm⁻¹) DOĞRUDAN ÖLÇMEDİ — ölçüm penceresi 2820–3012 cm⁻¹ CH-gerilme (16 nokta); 2130/2080'e dair pik-konumu/şiddet/p-değeri BU kayıtta YOKTUR; aleyhte çıkarım İLKE-düzeyindedir (fiksasyon-artefakt ilkesi + fiksatif-kendi-spektrumu), doğrudan 2130-kantifikasyonu DEĞİLDİR.
  - PFA'nın "minimal" olması "sıfır-artefakt" DEĞİLDİR (−%18 + S=5.3 finite + nükleer-yeniden-düzenlenme Fig S8c–d); GA'daki +%16 "sinyal-artışı" daha-iyi-biyoloji DEĞİLDİR (yazarlar aksini vurgular: çapraz-bağ-rijidite/kimyasal-yeniden-düzenlenme).
  - HeLa → hipotalamik-doku / obezite-dokusu GENELLEMESİ YOKTUR; alkol-koşullarındaki lipid-yıkanması beyin-dokusuna birebir TAŞINAMAZ.
- **Nedensellik etiketi (K6):** KATKILI (fiksasyon → Raman-sinyal değişimi yönünde) · **Gerekçe:** live-kontrollü, 5-kollu, n=2325, tekrarlı-gün/deney tasarımı; ancak K5'e etkisi İZİN-VERİCİ/ZAYFLATICI: fikse-tek-başına siyanür-atamasının alternatif-açıklamasını (fiksatif-kontaminasyonu + background + çapraz-bağ-kayması) dışlamadan nedensel zincir kurulamaz
- **Ters nedensellik kontrolü (K7):** uygulanabilir ve KISMEN uygulandı (live vs fikse + fiksatif-only Fig S1 + background-endmember); K5'e özel ayrıştırıcı veri (fikse/fiksesiz AYNI-dokuda 2130/2080 karşılaştırması) BU çalışmada YOK
- **İnsana çeviri mesafesi:** büyük — HeLa → insan hipotalamusu; akut in-vitro fiksasyon (%4 PFA 15 dk) → insan doku-fiksasyonu; CH-bölgesi ilkesi → sessiz-bölge kimliği; obezite-maruziyeti YOK

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - "PFA imposes minimal disruption to cellular and molecular states compared to the other fixatives tested" + "suggest GA as a suitable alternative for SRS imaging" + alkollerin lipid-kaybı/hücre-büzüşmesi yaptığı, formaldehit-bazlıların CH-bölgesinde SRS için en az-bozucu seçim olduğu (abstract + Discussion — VERİ değildir).
  - "This study provides insights for the choice of the optimal sample preparation, enabling more reliable SRS-based studies" (genelleme-cümlesi).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** (a) "minimal" VERİDE −%18 + nükleer-reorganizasyon ile birlikte okunmalı — sıfır-etki DEĞİL; (b) GA "suitable alternative" VERİDE +%16 artış + S=5.2 ile birlikte okunmalı — Enhancement = daha-gerçek DEĞİL; (c) sessiz-bölgeye (2130) genişletme BU çalışmanın VERİSİNDEN DEĞİL, yazarların "future directions / exogenous Raman labels to access the silent region" cümlesinden taşınırsa spekülasyondur.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Tek hücre-hattı (HeLa), doku/obezite-modeli YOK; CH-bölgesi-dışı (fingerprint/sessiz-bölge) ölçülmedi — 2130/2080'e doğrudan uygulanamaz, ilke-düzeyinde kalır.
  - Tek konsantrasyon×tek süre/fiksatif (doz-yanıt YOK); varyasyon (konsantrasyon/süre/sıcaklık) modüle ederse %16–24 bandı değişir (yazarlar da uyarır).
  - Randomizasyon/körleme raporlanmadı; pasaj-no/glukoz-mM/O₂-% raporlanmadı; N-FINDR başlatmaya-duyarsız-değil (yazarlar "prone to noise and unstable" yazar).
  - Ön-baskı→dergi sürümünde sayı-dili güncellendi (bioRxiv Tab S6 −%3.7/+%6.9 vs dergi Table S4); bu kayda ham % taşınırken sürüm-farkı not edildi.
- **İstatistik sorunları:** 2130/2080 için test/p/CI YOK (ölçülmedi); CH-bölgesi p'leri Tukey HSD ile çoklu-karşılaştırmalı (olumlu) ama hücre-içi piksel-korelasyonu + FoV-içi kümeleme düzeltilmedi; Glass's delta sayıları SI-figürde, tablo-sayısı taşınmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Anal Chem CC-BY 4.0; yazar-çıkarı makalede bildirilmedi; sayı-hükmünü etkilemez.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar BU kayıtta YOK (TEK-çalışma tavanı; 5–6 bağımsız deney + 6–10 replikat İÇ-tekrar); 2325-hücre bulgusu dış-laboratuvar tekrarı ile doğrulanmadı; etki-büyüklüğü tekrarda — (ölçülmedi)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (YAZILMADI; K5 ALEHTE kaydı iddia-defterine lehte satır yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** K5 — fikse-tek-başına 2130/2080 cm⁻¹ "endojen-siyanür" yorumu (live + fiksatif-only + background kontrolleri olmadan kullanılamaz; %16–18 mertebesinde sistematik fiksasyon-payını dışlamaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Bik E et al. Spectrochim Acta A 2020;240:118460, PMID 32526395 — GA-fiksasyonun karakteristik-bantlarla Raman'a yansıması (canlı-vs-fikse, 488/532 nm; Fig-borcu bu dosyada AÇILMADI).
  - Mastrangelo R et al. PNAS 2023;120(51):e2308088120, PMID 38091295 — PFA-fikse MNT-1'de SE-ADM+Raman artefaktı (protein-sekonder-yapı kaybı; Fig-borcu AÇILMADI).
  - Beier BD et al. Analyst 2009;134:1198–1202 — bilinen-kontaminantlı Raman background-çıkarımı (kontaminant-band yöntemi; Fig-borcu AÇILMADI).
- **Açtığı veri açığı:** (i) AYNI-dokuda fikse/fiksesiz 2100–2140 cm⁻¹ karşılaştırması (live + 4% PFA + fiksatif-only + background, sayı ± SD, p); (ii) 2130/2080 ataması için ortogonal SCN⁻/HCN doğrulaması (LC-MS/MS veya HCN-probu); (iii) PFA-konsantrasyon/süre doz-yanıtı sessiz-bölgede.

(End of file — T450 VA-140-K5 ALEHTE; TEK-aleyhte-birincil-kaynak tavanı; aranan dizge: Raman cyanide band artifact contamination (2130 OR 2080) tissue (fixation OR PFA OR background fluorescence) 2018–2026; sayı Fig/Tab/SI-Yöntemden, abstract'tan sayı ALINMADI; sayı UYDURULMADI.)
