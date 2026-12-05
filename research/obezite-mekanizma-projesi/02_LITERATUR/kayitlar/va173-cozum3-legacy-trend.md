# VA-173 cozum3 legacy-POP-trendi — T400 (tek görev: legacy-POP-trendi avı)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md`
> T400 tek-görev kaydı: Europe PMC + web, 2026-11-06 damgalı, atanmış sorgu verbatim. He-tereyağı-1944-87 Fig-düzeyi + Chen-projeksiyonu (kapalı → TASLAK/K12f) + Li-NHANES serum Fig-düzeyi + Zhang-obezite karşı-ekseni (düşüş-makası). ledger/Z/sentez/INDEX/chunk/peer/trap'a dokunulmadı.

---

## KÜNYE
- **Başlık:** VA-173 cozum3 legacy-POP-trendi — DDT/DDE/PCB/organochlorine serum + tereyağı + NHANES-projeksiyon + obezite-makas kaydı
- **Yazarlar / yıl / dergi:**
  - H1: He C ve ark. / 2025 / ACS Omega 10(45):54022–54029
  - H2: Chen Y ve ark. / 2026 / Environ Sci Technol 60(31):21440–21452
  - H3: Li M ve ark. / 2022 / Int J Environ Res Public Health 19(7):3862
  - H4: Zhang Z ve ark. / 2026 / J Prev Med Public Health 59(3):219–224 (makas karşı-ekseni)
- **DOI / PMID:**
  - H1: DOI 10.1021/acsomega.5c05330 / **PMID 41280837** / PMCID PMC12631671
  - H2: DOI 10.1021/acs.est.6c00498 / **PMID 42579101** (kapalı; PMCID yok)
  - H3: DOI 10.3390/ijerph19073862 / **PMID 35409545** / PMCID PMC8997618
  - H4: DOI 10.3961/jpmph.25.973 / **PMID 41927053** / PMCID PMC13254468
- **Tam metne erişildi mi:** H1 evet (PMC12631671 açık, Fig1–Fig4 + metin okundu); H3 evet (PMC8997618 açık, Table2/Fig1 web-önbellek + REST-özet ile doğrulandı); H4 evet (PMC13254468 açık, Results/Fig1 okundu); H2 hayır (kapalı; Europe PMC `inEPMC:N/inPMC:N`; yalnızca REST-özet/abstract → ilgili bölüm **TASLAK + K12f**, iddia üretmez)
- **Supplement okundu mu:** H1 kısmen (Table S1 atıf düzeyi; ham-tabla indirilmedi → Sayılar metin+Fig'den, ham-teyit yok); H3 hayır (Table S2–S6 açılmadı); H4 uygulanamaz (mini-review); H2 hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T400 legacy-trend avı
- **Atanmış sorgu (verbatim, tek dize):** `TITLE_ABS:(DDT OR DDE OR PCB OR organochlorine) AND TITLE_ABS:(trend OR "serum concentrations" OR NHANES)`

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/kayıt; bu dosya etki tahmini üretmez; trend sayıları Fig/Tab alıntısıdır, joint-model yoktur)
- **E kodu:** E4 (insan-serumu + gıda-matrisinde ≥2-noktalı POP serisi VAR — He 1944–1987/1999 + Li 2005–2016 NHANES; ancak aynı-popülasyonda POP×adipozite joint-trendi YOK) · **Gerekçe:** kullanılan doz = arka-plan çevresel (tereyağı ng/g lw; serum ng/g lipid); insanda ölçülen aralık = Li LSGM bandı + He tereyağı bandı (aşağıda); oran = kurulamadı (trend kaydı, doz-oran hesabı yok)
- **İlgili katman(lar):** L2 (maruziyet-trendi / biyomonitoring) + L4 (tarihsel seri)
- **İlgili hipotez kartı/kartları:** H14 (POP/pestisit; omurga yeniden okunmadı, yeni iddia yazılmadı)
- **Rakip model bağlantısı:** yok (maruziyet-trend kaydı; model testi değil)
- **K1:** Bu kayıt atanmış tek dizenin ürünüdür + H1–H4 hedef-doğrulamasıdır; dış zincir genişletilmedi. Abstract-cümle VERİ'ye girmedi.

## TASARIM
- **Model sistemi:** Literatür taraması; (a) legacy-OCP/PCB serum-trendi (NHANES-tipi), (b) tarihsel gıda-matris serisi (Avustralya tereyağı 1944–1987 + 1999 referans), (c) NHANES POP-karışım projeksiyonu (model), (d) aynı-dönem ABD erişkin-obezite prevalans serisi (makas karşı-ekseni).
- **n:** Tarama n = atanmış dize **1513 isabet** (Europe PMC REST `resultType=core`, 2026-11-06) / ilk-pencere 25 başlık tarandı (aşağıda); Fig/Tab düzeyine inen seri = H1 (5 zaman-noktası, her nokta 1 konserve-küme; 1944 n=1 kutu, 1958/1969/1987 müze+Antarktik serisi, 1999 referans) + H3 (NHANES 6 cycle, cycle-n 1973/2070/2322/1910/2157/1989, toplam **n=12.421**) + H4 (NHANES 1988–2023 derlemesi, Fig1)
- **Süre / dönem:** H1: 1944 → 1958 → 1969 → 1987 (+1999 ref); H3: 2005–2006 → 2015–2016 (6×2-yıllık cycle); H2: NHANES yeniden-kurgu + 2030–2040 projeksiyonu (model); H4: 1976–1980 → 2017–2018 → 2021–2023
- **Maruziyet / müdahale:** yok (gözlemsel tarama)
- **Kontrol grubu / çözücü kontrolü:** yok
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** Legacy-POP Fig-trendi (düşüş-% + dönem + n + mutlak baz) + NHANES-projeksiyon var mı? + EKLEMLİ-analiz (aynı-popülasyonda POP-trendi × adipozite joint-modeli) var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + ilk-25 başlık taraması; H1–H4 PMID `EXT_ID` tekil-doğrulama + retraction (`PUB_TYPE:"Retraction"`) taraması; H1 Fig1/Fig2 + Results-metni; H3 Table2/Fig1; H4 Results/Fig1; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü (H2'de yapılamadı → TASLAK)
- **Kayıt (registry) no ve protokol uyumu:** VA-173 cozum3; **OMURGA KİLİDİ: H-kartı/iddia-defteri yeniden okunmadı, ledger/Z/sentez/INDEX'e dokunulmadı.**
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan POP-düşüşü + ayrı-yayınlanan obezite-artışının yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu.

### ARAMA KAYDI (2026-11-06 damgalı — dosyada)
- **Atanmış dize (verbatim):** `TITLE_ABS:(DDT OR DDE OR PCB OR organochlorine) AND TITLE_ABS:(trend OR "serum concentrations" OR NHANES)`
- **Kanal:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), `resultType=core`, `pageSize=25`, 2026-11-06 + web tamamlayıcı (PMC açık-metni)
- **REST URL (tekrar-üretim):** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(DDT%20OR%20DDE%20OR%20PCB%20OR%20organochlorine)%20AND%20TITLE_ABS:(trend%20OR%20%22serum%20concentrations%22%20OR%20NHANES)&format=json&pageSize=25&resultType=core`
- **Dönen / isabit:** **hitCount=1513** (tam dize, 2026-11-06); `n_results=25` ilk-pencere tarandı
- **İlk-25 ekran (REST başlık; Fig-hükmü YOK):** 01 PMID42956633 Rhea-Kreta longitudinal OCP/PCB; 02 PMID42906240 midye OCP; 03 PMID42810169 Meksika DDE-lösemi; 04 PMID42056463 penguen legacy-POP; 05 PMID40245560 NHANES OCP-bilirubin; 06 PMID40550615 Pekin serum-OCP 2017; 07/12 PPR/PMID40783014 ex-vivo DDE-makrofaj; 08 PMID40578741 kord-steroid; 09 PMID41969795 Meksika-çocuk OCP-haritası; 10/13 Mohawk PCB/OCP-kognisyon; 11 PMID42338522 POP-PCOS; 14 PMID42234376 Mussel-Watch 1989–2025; 15 PMID41605319 emzirme-OCP; 16 PMID41833871 Finlandiya maternal-POP-lösemi; 17 PMID42786398 Brezilya legacy-POP; 18 permafrost-OCP; 19 PMID42526344 İspanya PCDD/F-PCB serum; 20 PMID42424956 yunus 2002–2023 POP; 21 PMID41621302 CYP2A6-OH-PCB; 22 PMID41213209 DDT-metabolit-dislipidemi; 23 veteriner-nutrasötik (gürültü); 24 PMID39978232 ABD-askeri POP; 25 PMID40157488 penguen-yumurtası POP/PFAS. Özet: ilk-25'te Fig-düzeyine inen **atanmış-dize-içi serum-trend Fig'i YOK** (Li-2022 bu 25'likte dönmedi; hedef-doğrulamayla ayrı çekildi — kapsam-dışı değil, iz-açıklığı).
- **Hedef-doğrulama (EXT_ID tekil, `resultType=core`, 2026-11-06):** PMID41280837 hitCount=1 (inEPMC=Y/inPMC=Y); PMID42579101 hitCount=1 (inEPMC=N/inPMC=N, kapalı); PMID41927053 hitCount=1 (inEPMC=Y/inPMC=Y); PMID35409545 çekildi (Li-2022). Retraction taraması `EXT_ID:<pmid> AND PUB_TYPE:"Retraction"` → 41280837:0 / 42579101:0 / 41927053:0 / 35409545:0 (geri-çekme yok).
- **Tarih filtresi:** atanmış dizede yok; H1–H4 dönemleri yukarıda.

## VERİ  ⟵ *yalnızca Fig/Tab sayıları; abstract sayıları tabloya girmez (K1)*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| H1 ΣDDT tereyağı (ng/g lw) 1944→1958→1969→1987→1999 | 250 (1944 baz) | 3400 (1958) → 4700 (1969 zirve) → 22 (1987) → 8.0 (1999) | 1969→1987: −4678 | 1969→1987 >200-kat düşüş; 1980'lere kadar **>−%95** | CI yok (n=1 küme/nokta; yazar yarılanma-ömrü 9.0 y, 1969–1987) | He 2025 Results §3.1 + **Fig1 sağ-panel** (tam metin okundu) |
| H1 ΣHCH tereyağı (ng/g lw) 1944→1958→1969→1987→1999 | 74 (1944) | 580 (1958 zirve) → 190 (1969) → 2.0 (1987) → <0.30 (1999) | 1958→1987: −578 | ~−%99.7 (uç-uca ~−%99.9) | yarılanma 8.2 y (50s–60s), 9.1 y (60s–80s) | He 2025 §3.1 + **Fig1 sol-panel** |
| H1 PCB tereyağı (trend + TEQ) | 1944 düşük (non-DL düşük; DL ölçülmedi) | 1958+1969 zirve → 1987'ye **~−%70** düşüş (DDT ~−%99, HCH ~−%90'a karşı daha sığ); WHO-TEQ ~1.0 (1958,1969) → 0.28 pg-TEQ/g (1987) | TEQ −0.72 | TEQ ~−%72 | yarılanma 13 y (1969–1987); 1987 ΣPCB 0.95 ng/g lw (Avrupa'nın ~1/10'u) | He 2025 §3.2 + **Fig2A/Fig2B** |
| H1 PCDD/F tereyağı Σ (pg/g lw) + TEQ | 33 (1944) | 18 (1958) → 24 (1969) → 2.6 (1987) → 2.3 (1999/2000); TEQ 0.53–0.54 (1944,1958) → 0.95 (1969 tepe) → 0.19 (1999/2000) | 1944→1987 Σ −30.4 | Σ ~−%92 | OCDD 26 (1944)/14 (1958)/17 (1969) pg/g lw; yarılanma 10 y | He 2025 §3.3 + **Fig3A/Fig3B** |
| H1 PCA ΣC10–21 (ng/g lw) | 0.78 (1944) | 1.8 (1958 tepe) → 1.1 (1969) → 0.79 (1987) | +0.01 (1944→1987) | ~düz (~+%1; **1980'ler > 1940'lar — tek grup**) | yarılanma 14 y (50s–60s) → 32 y (60s–80s); MCCP dominant | He 2025 §3.5 + **Fig4** |
| H1 PBDE Σ8 tereyağı | <LOD | tüm tarihsel örneklerde **<0.05 ng/g lw, saptanmadı** | — | — | LOD Tablo S1 | He 2025 §3.4 (negatif-seri; Fig yok, metin-bulgusu) |
| H3 NHANES serum OCP LSGM (ng/g lipid) 2005–2006 → 2015–2016 | 2005–2006 baz (aşağıda) | 2015–2016 (aşağıda); 6-cycle seri Table2/Fig1 | uç-uca (hesap, yorum değil): DDE −245.56; DDT −3.40; HCB −0.74; β-HCH −4.08; trans-nonachlor −5.01 | cycle-eğim (yazar): DDE **−%14.85**, DDT **−%14.17**, β-HCH **−%14.87**, trans-nonachlor **−%8.74**, HCB **−%1.57**; uç-uca DDE ~−%55.2, DDT ~−%53.5, HCB ~−%7.7 | tüm 5 OCP'de anlamlı düşüş (survey-ağırlıklı çoklu-lineer-regresyon); cinsiyet-etkileşimi yalnız p,p'-DDT'de (p=0.034): kadın −%15.17 / erkek −%13.07 per-cycle | Li 2022 **Table2 + Fig1/FigS1** (tam metin açık; REST-özet + web-önbellek ile doğrulandı) |
| H3 LSGM seri detayı (ng/g lipid, 6 cycle sırasıyla) | p,p'-DDE 444.53 (05–06); p,p'-DDT 6.36; HCB 9.62; β-HCH 7.37; trans-nonachlor 13.65 | p,p'-DDE 378.51→322.3→274.43→233.68→**198.97** (15–16); p,p'-DDT →**2.96**; HCB →**8.88**; β-HCH →**3.29**; trans-nonachlor →**8.64** | yukarıda | yukarıda | cycle-n: 1973/2070/2322/1910/2157/1989 (toplam 12.421) | Li 2022 **Table2** |
| H4 ABD erişkin-obezite prevalansı (NHANES, yaş-düzeltilmiş) | ~%15 (1976–1980; CDC) → %34 (2007–2008) | **%42.4 (2017–2018, tarihi zirve; %9.2 şiddetli)** → **%40.3 (2021–2023)**; ilk ardışık düşüş (~30 yılda ilk) | 1976–80→2017–18: +27.4 pp; 2017–18→2021–23: −2.1 pp | +%183 (uzun-makas) / son-dönem −%5.0 göreli | Fig1 (1988–1994→2021–2023) + Fig2–Fig5 alt-grup; 40–59 yaş en yüksek, NH-Black-kadın en yüksek | Zhang 2026 **Results + Fig1** (tam metin okundu) |
| EKLEMLİ-satır (ayrı tutulur) | — | Aynı-popülasyonda POP-trendi × adipozite joint-modeli (aynı kohort/Fig/Tab): **0 — bulunamadı** (bu kayıtta) | — | — | eklemli≠ayrı kuralı | bu tarama |

- **Dağılım ölçüsü:** H1: QA/QC iç-std geri-kazanım %76–108, spike-doğruluk %81–87, replikat fark <%20 (ortalama kullanıldı); LOD 0.0020–0.28 ng/g lw, blank-düzeltmeli; SD/SEM verilmedi (n=1 küme/nokta). H3: LSGM %95 GA (Table2; örn β-HCH 7.37 [6.88–7.89] → 3.29 [3.1–3.5]); SEM→SD çevrimi yapılmadı (survey-ağırlıklı model). H4: prevalans % (NCHS Data Brief; CI bu kayda taşınmadı).
- **Baz değer (baseline) ve mutlak ölçek (K8):** Verildi — H1 1944 baz + zirve + 1987/1999 mutlakları yukarıda; H3 2005–2006 LSGM bazları yukarıda; H4 %15 baz + %42.4 zirve + %40.3 son. Chen projeksiyonunda mutlak baz Fig'den alınamadığı için K8 kurulamadı → TASLAK.
- **Doz–yanıt (K4):** uygulanamaz (trend kaydı; doz-seviyesi yok). H1'de zaman-yanıt monoton-değil (zirve 1958/1969 → düşüş); H3'te 6-cycle monoton-düşüş (HCB sığ).
- **Zaman seyri:** H1 etki 1975 Pesticides Act + 1975 PCB-ban + 1987 DDT-ban sonrası 1969→1987 penceresinde görüldü; H3 etki 2005–2016'da her cycle'da görüldü (en yavaş HCB, en hızlı β-HCH/DDE/DDT).
- **Etki büyüklüğü (standardize):** hesaplanmadı (trend kaydı; standardize-etki yok).
- **Dropout / kayıp veri:** H1: 1944 n=1 kutu + bölge-kayması (NSW→Queensland) + saklama-farkı (oda-sıcaklığı vs dondurulmuş) → kayıp-değil ama temsil-kırığı (aşağıda). H3: havuzlanmış-serum (birey-düzeyi kovaryat kaybı) + tekrarlı-kesitsel (birey-içi izlem yok). H4: mini-review (ham-N yok).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** H1 α-HCH/γ-HCH 0.44 (1944) → 2.7 (1958) → 4.6 (1969); 1944'te β-HCH ΣHCH'nin %98'i; 1958/69'da α-HCH dominant; p,p'-DDT 1958/69'da dominant → 1987/99'da p,p'-DDE dominant (yaşlı-kalıntı); PCB-101 1944'te +60%, PCB-138/153 −40% (Aroclor-1254 öncesi patern).
- **H2 (Chen) VERİ-dışı notu (K1 gereği tablo-dışı):** Kapalı-metinde Fig açılmadığı için hiçbir Chen sayısı yukarıdaki tabloya girmedi. Abstract-iz (YAZAR İDDİASI'na taşındı, VERİ değil): 91 POP-karışımı, NHANES yeniden-kurgu, low-rank matrix completion + multitask temporal forecasting, R²=0.93; DIOXIN/OCP/PFAS/PBDE/PCB; 2030–2040'a >%80–95 projeksiyonlu düşüş. Fig-doğrulaması YOK → **TASLAK + K12f**.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (düşüş-makası, Fig-düzeyi):** Üç bağımsız Fig-ekseni aynı yöne bakar: (i) H1 tereyağı 1944–1987: ΣDDT 4700 (1969) → 22 (1987) → 8.0 (1999) (>200-kat / >%95 düşüş); ΣHCH 580 (1958) → 2.0 (1987) → <0.30 (1999); PCB ~−%70 + TEQ 1.0 → 0.28; PCDD/F Σ −%92. (ii) H3 NHANES serumu 2005–2016 (n=12.421): DDE 444.53 → 198.97 (cycle −%14.85, uç-uca ~−%55), DDT 6.36 → 2.96 (cycle −%14.17, uç-uca ~−%53), β-HCH −%14.87/cycle, trans-nonachlor −%8.74/cycle. (iii) H4 obezite karşı-ekseni ters-yönlüdür: ~%15 (1976–80) → %42.4 (2017–18). Makas açıktır: POP-serumu/gıda-yükü düşerken obezite-prevalansı ~2.8-kat arttı. Bu, VA-173'ün Z1-kapısındaki (zaman-uyumsuzluk) ham-makasını Fig-sayılarıyla kurar; etki-kanıtı değildir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Aynı-popülasyonda POP×adipozite **eklemli-trend YOK** (joint-count=0); makas ekolojik-korelasyondur, nedensellik kurmaz. (ii) Düşüş tek-hız değildir (HCB cycle −%1.57 / uç-uca ~−%8; PCB −%70 vs DDT −%99; PCA düz) → "tüm-POP bitti" okuması YASAK. (iii) Tereyağı-serum ikamesi YASAK (matriks + ülke + dönem farklı: Avustralya-gıda 1944–87 vs ABD-serum 2005–16). (iv) Chen >%80–95 projeksiyonu VERİ değildir (kapalı + model; YAZAR İDDİASI'nda tutuldu). (v) H4'teki son-dönem %42.4 → %40.3 düşüşü makası kapatmaz ama **makasın son-5-yılda daraldığını** gösterir (aleyhte-not).
- **Nedensellik etiketi (K6):** Trend için `tanımlayıcı-seri`; adipozite-etkisi için `hüküm yok` (joint-analiz yokluğunda K6 işletilemez).
- **Ters nedensellik kontrolü (K7):** Trend kaydında uygulanamaz; ancak H3 tekrarlı-kesitsel + havuzlanmış-serum birey-içi değişimi vermez; yaş/etnisite-altgrup farkları (60+ ve 40–59'da daha-yavaş düşüş; Meksika-kökenli yüksek-baz) maruziyet-kohort etkisini dışlamaz. H1'de lipid-dinamikleri/emzirme-transferi ölçülmedi. Yazarların hiçbiri nedensellik kurmaz.
- **K7 hesabı (yazar-eğiminden türetilmiş, yorum değil):** Li uç-uca DDE ~−%55.2, DDT ~−%53.5, HCB ~−%7.7 (2005–06 → 2015–16). He uç-uca DDT 1969→1999 ~−%99.8, HCH 1958→1999 ~−%99.9 (yaklaşık; n=1-küme tavanıyla).
- **İnsana çeviri mesafesi:** H1 gıda-matrisi Avustralya'ya özgüdür (düşük-PCB ülkesi; 1987 ΣPCB 0.95 ng/g lw Avrupa'nın ~1/10'u); ABD-serumuna taşınamaz. H3 yazarları havuzlama-nedeniyle birey-düzeyi kovaryat (meslek/konut/genetik) kaybını ve kesitsellik-sınırını açıkça yazar. H2 projeksiyonu model-ekstrapolasyondur (R²=0.93 iç-geçerlik, dış-geçerlik Fig'siz kurulamaz).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **H1 (He 2025):** Mühürlü-tarihsel tereyağı POP-kronolojisini doldurur; OCP'ler 1950–60'larda zirve → 1980'ler-banları sonrası keskin-düşüş; PCB'ler benzer ama daha-sığ (~−%70); düzenleme işe-yaradı; devamlı-ikincil-emisyon (PCB) + zayıf-denetim (PCA) kalıcılığı vurgular; 1944-yüksek-OCDD kaynağı bilinmiyor.
- **H3 (Li 2022):** Yasaklardan ~30 yıl sonra OCP'ler hâlâ saptanabilir ama 2005–2016'da tüm serilerde anlamlı-düşüş var; düzenleme işledi; 60+, Meksika-kökenli, kadın (β-HCH/DDE/DDT) / erkek (HCB/trans-nonachlor) izlenmelidir.
- **H2 (Chen 2026) [TASLAK + K12f — abstract-iddia, VERİ değil]:** 91-POP NHANES-yeniden-kurgusu (R²=0.93) + 2030–2040'a >%80–95 projeksiyonlu-düşüş; erken-dönem (2004–2009) NDD-ilgisi PFAS-ağırlıklı (>%50) → 2025'e PBDE/PCB-göreli-artışı; Stockholm-sonrası odağın yeni-kirleticilere kayması gerektiği iddiası. Yön/büyüklük Fig-doğrulanmadan etki-kanıtı sayılmaz.
- **H4 (Zhang 2026):** ~%15 → %42.4 artış + 2017–18'de kırılma → %40.3'e (2021–23) ilk-ardışık-düşüş; ilaç/davranış/pandemi-demografi katkısı olabilir; hedefli-eşitlikçi müdahale gerekir (yazar-yorumu, VERİ değil).
- **Veriyle uyumlu mu:** H1 yönü (zirve→düşüş + Fig1/Fig2) ve H3 yönü (negatif-cycle-eğimleri + LSGM-serisi) Fig-düzeyinde uyumlu; H2 yönü REST-özet düzeyinde uyumlu ama Fig-görsel-doğrulaması TASLAK bırakıldı; H4 yönü Results/Fig1 düzeyinde uyumlu.
- **Fark nerede:** Yazarların "düzenleme-işledi" cümlesi politika-yorumu olup Fig-verisi değildir; sayı-hükmü yalnızca yukarıdaki VERİ-tablosundandır. Chen-sayıları bu kayıtta hükme girmez.

## ZAYIFLIKLAR VE UYARILAR
- **Aleyhte-veri (dolu — makası zayıflatan / düşüşü yavaşlatan her satır):**
  1. HCB yavaş-düşüşü: cycle −%1.57, uç-uca ~−%8 (ölçüm-gürültüsüne duyarlı; "tüm-OCP-bitti"yi bozar).
  2. PCB sığ-düşüşü: ~−%70 (DDT ~−%99 / HCH ~−%90'a karşı); ikincil-emisyon-sızıntısı yazar-itaflı → kalıcılık-tavanı.
  3. PCA düzenleme-boşluğu: ΣC10–21 0.78 (1944) → 0.79 (1987) — **1980'ler > 1940'lar olan tek grup**; SCCP/LCCP parça-LOD'lu; 2020'ye kadar Avustralya-kısıtı yok.
  4. PBDE-null: Σ8 <0.05 ng/g lw, tüm-tarihsel-örneklerde <LOD → "ikame-artışı" bu matriks/dönemde GÖRÜLMEDİ (alehte-ikame).
  5. PCDD/F-1944 anomalisi: Σ-en-yüksek 1944'te (33 pg/g lw; OCDD ~26) + kaynak-bilinmiyor → tek-kaynak-düşüş-anlatısını zayıflatır.
  6. H1 temsil-kırığı: her-yıl 1-küme (n=1/kutu), bölge-kayması (1944 NSW vs 1958+ Queensland), saklama-farkı (oda vs dondurulmuş), DL-PCB 1944'te ölçülmedi.
  7. H3 yavaş-altgruplar: 40–59 ve 60+ daha-yavaş-düşüş; HCB/trans-nonachlor cinsiyet-tersi; Meksika-kökenli yüksek-baz (kohort-etkisi açık).
  8. H3 tasarım-tavanı: tekrarlı-kesitsel + havuzlanmış-serum → birey-içi-trend ve nedensellik YOK; aritmetik-havuz geometrik-ortalamadan yüksektir (CDC havuz-uyarısı).
  9. H2 model-tavanı: kapalı + projeksiyon (R² iç-geçerlik); 2030–2040 >%80–95 sayısı Fig'siz VERİ sayılmaz; NDD-ağırlık-kayması (PFAS→PBDE/PCB) bu VA sorusunun dışıdır.
  10. H4 son-dönem-daralma: %42.4 (2017–18) → %40.3 (2021–23) ilk-ardışık-düşüş + 40–59-yaş-hâlâ-yükselişte + NH-Black-kadın ~%60'a-yönelik → makasın "obezite-sürekli-artıyor" ayağı son-5-yılda ZAYIFLADI (makas-alehte).
  11. Atanmış-dize gürültüsü: `hitCount=1513` kanıt-sayısı DEĞİLDİR; ilk-25'in çoğu serum-trend-dışı (midye/penguen/yunus/bitki-toprak/kognisyon/PCOS/lösemi-haritası); `TITLE_ABS` tam-metindeki serileri kaçırır; ilk-25-dışı 1488 kayıt açılmadı (kapsam-dışı, TASLAK değil).
- **Metodolojik:** H1'de farklı-laboratuvar birleştirme (ERGO + Antwerp + QAEHS); konjener-kapsamı yıllar-arası-tam-eşlenmedi (1999'da DL-PCB/PCA yok); PCA Cl1–2 nicelenemedi (hafif-alt-tahmin).
- **İstatistik:** `hitCount` sorgu-anlık izdir; LSGM'ler survey-ağırlıklı model-çıktısıdır; yarılanma-ömerleri iki-nokta (1969 vs 1987) kabulleridir, CI'sizdir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** H1: FWO-desteği (A.C.) + ERGO/QAEHS; beyanlı-ticari-çıkar YOK (makalede "no competing financial interest"). H2–H4 taranmadı (tek-arama kaydı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** Atanmış-dize + tarih (2026-11-06) + `hitCount=1513` + REST-URL + PMID `EXT_ID` tekil-doğrulamalar + retraction-`hitCount=0` (4 PMID) verildi; H1 PMC12631671 + H3 PMC8997618 + H4 PMC13254468 ile Fig-tekrarlanabilir; H2 kapalı → tekrar-Fig'i TASLAK.
- **Omurga kilidi:** H-kartı/iddia-defteri yeniden okunmadı; sentez/defter/ledger/Z-skoru/INDEX'e dokunulmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (tarama + Fig-alıntı kaydı; trend-alıntısı iddia üretmez; VA-173 hükmü sentezde verilir)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** He 2025 Table S1 (ham LOD/QC + Fig S1/S2 konjener-profili) + 1999-Avustralya-karşılaştırma seti; Li 2022 Table2/Fig1/FigS1 + Table S3–S6 (yaş/cinsiyet/etnisite-tabakalı LSGM'ler, K12f kalkınca Fig-görsel-doğrula); CDC Fourth Report Updated Tables Mar-2021 Vol.3 (NHANES 2005–2016 havuz-serum ham-tabloları, H3'ün kaynak-havuzu); Chen 2026 tam-metni (kapalı; Fig/Tab + model-kodu + 91-karışım listesi; erişimde Fig-doğrula); Zhang 2026 Fig1–Fig5 ham-NHANES sayıları.
- **Açtığı veri açığı:** VA-173 falsifikatörüne not — düşüş-makası: legacy-düşüş VAR (H1: DDT >200-kat/>%95 1969→1987, HCH ~%99; H3: DDE cycle ~−%15 / uç-uca ~−%55, DDT cycle ~−%14 / uç-uca ~−%53, toplam n=12.421, 2005–2016; H2 projeksiyon >%80–95 2030–2040 [TASLAK]) vs obezite-artışı VAR (H4: ~%15 → %42.4, 2017–18 zirve; son-dönem %40.3'e daralma aleyhte-not). Aynı-popülasyonda POP×adipozite **eklemli-trend YOK** (sorgu-izi: 1513 isabet / ilk-25 tarandı + 4 PMID hedef-doğrulama → bulunamadı). H-omurgasına dokunulmadı.

---
- **Birim:** tarama + Fig-alıntı kaydı (H1/H3/H4 Fig-doğrulandı; H2 TASLAK) · **Evren:** Europe PMC atanmış-dize 1513 + 4 PMID hedef-doğrulama · **Dönüm:** düşüş-makası VAR (POP-düşüş × obezite-artış) + eklemli YOK
- **Arama damgası:** TEK atanmış-sorgu (yukarıda verbatim) + 4 EXT_ID-doğrulama + 4 retraction-iz (`hitCount=0`), 2026-11-06
