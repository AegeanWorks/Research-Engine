# ÇALIŞMA KAYDI — VA-173 cozum3 mesleki-pozitif vs genel-pop-null ayrımı + MetS-totoloji notu (Fig-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md`
> Kural: Figür + Tablo + Supplement YALNIZCA; abstract kullanılmadı (abstract yasak). Ledger / Z / sentez YOK (yasak). Chunk / INDEX / peer / trap dokunulmadı.
> Kayıt tarihi / kaydeden: 2026-11-06 / T400 Stage-1 (VA-173 cozum3)

---

## KÜNYE
- **Başlık:** Mesleki-yakın-pozitif (CHAMACOS Salinas tarım-toplumu 7/9/12y) vs genel-pop-null (INUENDO 3-ülke 5-9y) ayrımı + MetS-totoloji notu (Lee-2007 kesitsel)
- **Yazarlar / yıl / dergi:**
  - Pozitif-kol: Warner M ve ark. / 2014 / Am J Epidemiol 179(11):1312-1322 + Warner M ve ark. / 2017 / Environ Res 159:606-612 (+ 7y ön-dalga Warner 2013 / Environ Health Perspect 121(5):631-636)
  - Null-kol: Høyer BB ve ark. / 2014 / Int J Obes 38(7):919-925 (INUENDO: Grönland / Polonya / Ukrayna)
  - Totoloji-notu: Lee DH ve ark. / 2007 / Diabetologia 50(9):1841-1851 (NHANES 1999-2002 kesitsel MetS) — ELENDİ-kesitsel, yalnızca totoloji-notu için Tab1-düzeyinde alındı
- **DOI / PMID:**
  - Warner-2014: 10.1093/aje/kwu046 / PMID 24722999 / PMCID PMC4036208
  - Warner-2017: 10.1016/j.envres.2017.08.050 / PMID 28917205 / PMCID PMC6380491
  - Warner-2013 (7y): 10.1289/ehp.1205656 / PMID 23512307 / PMCID PMC3673191
  - Høyer-2014: 10.1038/ijo.2014.58 / PMID 24718355
  - Lee-2007: 10.1007/s00125-007-0750-4 / PMID 17624515 (Tab1-sayısı K5a-Fig-kaydından alıntı, abstract kullanılmadı)
  - Tamamlayıcı aleyhte-hücreler (Fig-düzeyi, bu kayıtta ikinci-sayı yazılmadı): Valvi 2012 PMID 22027556 (DDE-T3-null) + Lee-2011 CARDIA PMID 21298090 (ters-U Q4-düşüşü)
- **Tam metne erişildi mi:** evet — Warner-2014/2017/2013 PMC-açık (Tab3/Tab4 + Fig1-3 + Web Tables), Høyer-2014 açık-PDF-metni + Europe PMC REST core-doğrulama (2026-11-04, `hitCount=1`, `publicationStatus:ppublish`), Lee-2011 PMC-açık; Lee-2007 kapalı-tam-metin → Tab1-sayısı yalnızca totoloji-notu için, prospektif-hükme taşınmadı / **Supplement okundu mu:** evet (Warner-2014 Web Tables 1-2 puberte-tabakalı; Warner-2017 Tab S1 GEE)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T400

## SINIFLANDIRMA
- **D kodu:** D3 (prospektif doğum-kohortu, prenatal-maruziyet + çocukluk-adiposite izlemi; her iki kol D3; Lee-2007 kolu D3-kesitsel → prospektif-hükme GİREMEZ)
- **E kodu:** E1 (çevresel serum-POP aralığı) · **Gerekçe:** kullanılan doz = CHAMACOS maternal-serum medyan p,p'-DDE 1129 (IQR 607-2837) + p,p'-DDT 11.6 (7.4-47.4) + o,p'-DDT 1.2 (0.7-3.3) ng/g lipid (Warner-2017 Tab1, 12y-alt-örneği); insanda ölçülen aralık = INUENDO genel-pop maternal-serum CB-153 Grönland 107 (10-90p 30-369) / Polonya 11 (3-24) / Ukrayna 27 (8-54) + DDE Grönland 300 (75-954) / Polonya 385 (160-718) / Ukrayna 639 (329-1303) ng/g lipid + NHANES-genel-pop LSGM DDE 444.53→198.97 ng/g lipid (Li-2022, 2005-2016); oran = Salinas-DDE / NHANES-genel-pop ~1129/199-445 ≈ 2.5-5.7 kat (mesleki-yakın-üst, mesleki-aplikatör-altı); Salinas-o,p'-DDT genel-pop-LOD-yakınına göre ~10-kat-üst-dilim
- **İlgili katman(lar):** L1 (popülasyon epidemiyolojisi) + L3 (kohort izlem)
- **İlgili hipotez kartı/kartları:** H14 (POP/pestisit) — omurga yeniden okunmadı, ikinci-sayı yazılmadı
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:** insan; gebe-kadın + çocuk
  - Pozitif-kol: CHAMACOS Salinas (Kaliforniya, Meksika-kökenli düşük-gelirli tarım-toplumu; para-mesleki yüksek-maruziyet); 1999-2000 gebe-kaydı
  - Null-kol: INUENDO (Grönland-Inuit/balık-diyeti + Varşova-Polonya + Kharkiv-Ukrayna); 2002-2004 gebe-kaydı, genel-pop arka-planı (yüksek-uç Grönland-dahil)
- **n:** toplam CHAMACOS 601-kayıt → 527-canlı-doğum → 417-DDT/DDE-serumlu → analiz 270 (7y) / 261 (9y) / 240 (12y, %57.9 kız, %93 puberte-girmiş); INUENDO gebe-kayıt 1441 → analiz 1109 (Grönland 525 + Polonya 92 + Ukrayna 492); prenatal-Tab4 n=1109, postnatal-Tab5 n=1047 · **biyolojik replikat** anne-çocuk-çifti / teknik replikat yok (GC-MS tek-ölçüm)
- **Süre:** CHAMACOS gebelik-serumu (ort ~26 hf) → 2 / 3.5 / 5 / 7 / 9 / 12y antropometri; INUENDO gebelik-serumu (medyan-hf Grönland 24 / Polonya 33 / Ukrayna 23) → 5-9y tek-nokta antropometri (2010-2012)
- **Maruziyet / müdahale:** maternal-serum o,p'-DDT + p,p'-DDT + p,p'-DDE (CHAMACOS, ng/g lipid, log10-sürekli, 10-kat-artış başına β/OR; lipid-ayarlı) vs maternal-serum CB-153 (total-PCB-vekili) + p,p'-DDE (INUENDO, ng/g lipid, tersil; Verner-toksikokinetik-modeliyle ilk-12-ay birikimli postnatal-tahmin ayrı-satırda)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması (log10-sürekli / T1-referans); plasebo YOK (gözlemsel kohort)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — / analiz — (antropometri eğitimli-personel standart-protokol; laboratuvar-körlüğü varsayılamaz)
- **Birincil sonlanım (önceden belirlenmiş):** BMI-z (CDC/WHO) + fazla-kilolu/obez (≥85p / IOTF) + bel-z / bel ≥90p + yağ-% (çoklu-sonlanım, düzeltmesiz — çoklu-test şerhi); INUENDO-birincil BMI-z (5-9y), overweight-OR "data not shown"
- **Ölçüm yöntemi:** tartı + stadiometre + esnek-bant bel (çift-ölçüm) + BIA/DXA yağ + GC-MS serum-OC; CDC-2000 / WHO büyüme-eğrisi z-skoru
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS / INUENDO kohort-protokolü; POP-obezite hipotezi sonradan-eklenmiş gözlemsel-ikincil analiz (K9 ikincil-hipotez bayrağı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan-kohortu).
Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok* (abstract yok; tümü Tab/Fig/Supplement)

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| [POZİTİF] 9y erkek BMI-z, 10-kat o,p'-DDT | referans (log10-sürekli) | adj-β +0.34 | +0.34 z | — | %95 GA 0.08-0.60, p-int(seks)=0.02 | Warner-2014 Tab3 |
| [POZİTİF] 9y erkek BMI-z, 10-kat p,p'-DDT | referans | adj-β +0.23 | +0.23 z | — | %95 GA 0.03-0.43, p-int=0.03 | Warner-2014 Tab3 |
| [POZİTİF] 9y erkek fazla-kilolu/obez, 10-kat o,p'-DDT | kız-null referans | adj-OR 2.51 | — | ~+%151 odds | %95 GA 1.00-6.28, p-int=0.02 | Warner-2014 Tab4 |
| [POZİTİF] 9y erkek fazla-kilolu/obez, 10-kat p,p'-DDT | referans | adj-OR 2.11 | — | ~+%111 | %95 GA 1.00-4.46, p-int=0.03 | Warner-2014 Tab4 |
| [POZİTİF] 9y erkek fazla-kilolu/obez, 10-kat p,p'-DDE | referans | adj-OR 1.97 | — | ~+%97 | %95 GA 0.94-4.13, p-int=0.04 | Warner-2014 Tab4 |
| [POZİTİF] 9y erkek bel-z, 10-kat o,p'-DDT / p,p'-DDT | referans | adj-β +0.30 / +0.23 | +0.30 / +0.23 z | — | GA 0.08-0.52 / 0.07-0.39, p-int 0.03/0.04 | Warner-2014 Tab3 |
| [POZİTİF] 12y erkek BMI-z, 10-kat o,p'-DDT / p,p'-DDT / p,p'-DDE | referans | adj-β +0.37 / +0.26 / +0.31 | +0.37 / +0.26 / +0.31 z | — | GA 0.08-0.65 / 0.03-0.48 / 0.02-0.59 | Warner-2017 Tab |
| [POZİTİF-köprü] 7y tüm-örneklem obezite (≥95p), 10-kat o,p'-DDT / p,p'-DDT / p,p'-DDE | referans | adj-OR 1.17 / 1.19 / 1.22 | — | — | GA 0.75-1.82 / 0.81-1.74 / 0.72-2.06 (hepsi NS) | Warner-2013 Tab2 |
| [POZİTİF-köprü] yaş-trendi BMI-z/obezite 2→7y | 2y ~sıfır | yaşla-güçlenme | — | — | p-int(yaş×maruziyet) 0.087-0.196 | Warner-2013 Fig2-3 GEE |
| [ALEYHTE-NULL] prenatal CB-153 → BMI-z havuzlanmış T3 vs T1 (adj) | T1 referans | adj-β −0.07 | −0.07 z | — | %95 GA −0.32-0.18, P-trend 0.73 (null) | Høyer-2014 Tab4 |
| [ALEYHTE-NULL] prenatal p,p'-DDE → BMI-z havuzlanmış T3 vs T1 (adj) | T1 referans | adj-β −0.10 | −0.10 z | — | %95 GA −0.30-0.10, P-trend 0.41 (null) | Høyer-2014 Tab4 |
| [ALEYHTE-NULL] postnatal CB-153 (12-ay birikimli) T3 vs T1 (adj) | T1 referans | adj-β +0.12 | +0.12 z | — | %95 GA −0.15-0.39 (null) | Høyer-2014 Tab5 |
| [ALEYHTE-NULL] postnatal p,p'-DDE T3 vs T1 (adj) | T1 referans | adj-β −0.03 | −0.03 z | — | %95 GA −0.20-0.27 (null) | Høyer-2014 Tab5 |
| [ALEYHTE] Ukrayna-alt-grup tek-anlamlı-hücre: postnatal DDE-orta vs düşük → BMI-z | düşük referans | adj-β −0.35 | −0.35 z (sürücü-tersi) | — | %95 GA −0.67-−0.03 (çoklu-test-içi) | Høyer-2014 metin (Tab5-altı) |
| [ALEYHTE] cinsiyet-tabakası (kız / erkek ayrı) | — | fark YOK | 0 | — | NS ("no difference when stratified by sex") | Høyer-2014 metin (duyarlılık) |
| [ALEYHTE] Valvi DDE-T3-null (vs T2-anlamlı) | T1 referans | DDE-T2 RR 1.67 (1.10-2.55) / T3 null | non-monoton | — | T3 GA sıfırı-kapsar | Valvi-2012 Tab3 (Fig-düzeyi alıntı) |
| [ALEYHTE] Lee-2011 CARDIA ters-U (prospektif, n=90 kontrol) | Q1 referans | Q2-Q3 +6 kg/m²-tepe, Q4-düşüş | ters-U | — | P-quadratic <0.01 | Lee-2011 Tab2 (tavanlı) |
| [TOTOLOJİ-NOTU / ELENDİ-kesitsel] Lee-2007 NHANES MetS, OC-pestisit Q1→Q4 | Q1 OR 1.0 referans | OR 1.0 / 1.5 / 2.3 / 5.3 | — | — | p-trend <0.01 (n=721) | Lee-2007 Tab1 (kesitsel → prospektif-hükme GİREMEZ) |

- **Dağılım ölçüsü:** Warner/Høyer = ayarlı-β ±%95 GA + OR/RR (%95 GA); ham-SD Tab1'lerde (CHAMACOS 9y BMI-z 1.09±1.09, 12y 1.09±1.03; Høyer ülke-BMI-z medyanları aşağıda). SEM değil (SEM ise SD'ye çevrilmedi — SEM-satırı yok).
- **Baz değer (baseline) ve mutlak ölçek (K8):** CHAMACOS 9y ort BMI-z 1.09 (SD 1.09), fazla-kilolu %16.1 + obez %39.9 (toplam %56); 12y BMI-z 1.09±1.03, fazla-kilolu %15.4 + obez %40.0; 7y BMI-z 1.12±1.0, obez %35.6 (96/270); maruziyet-medyan (12y-alt-örneği) o,p'-DDT 1.2 (IQR 0.7-3.3) / p,p'-DDT 11.6 (7.4-47.4) / p,p'-DDE 1129 (607-2837) ng/g lipid. INUENDO maternal CB-153 medyan (10-90p) Grönland 107 (30-369) / Polonya 11 (3-24) / Ukrayna 27 (8-54); DDE Grönland 300 (75-954) / Polonya 385 (160-718) / Ukrayna 639 (329-1303); çocuk BMI-z medyan Grönland 0.7 (−0.4-2.2) / Polonya −0.1 (−1.6-1.9) / Ukrayna 0.2 (−1.1-1.5); overweight+obez Grönland %27 / Polonya %18 / Ukrayna %19. Lee-2007 NHANES n=721 non-diyabetik ≥20y (kesitsel-baz).
- **Doz–yanıt (K4):** CHAMACOS log10-sürekli monoton (10-kat başına β; 7y-null → 9y-anlamlı → 12y-güçlü yaş-trendi); INUENDO 3-tersil monoton-DEĞİL (P-trend 0.41-0.73); Valvi DDE-T2-anlamlı/T3-null non-monoton; Lee-2011 ters-U (Q4-düşüşü). Doz-eğrisi tek-formda birleşmez → doz-tavanı.
- **Zaman seyri:** CHAMACOS sinyal 2y-yok → 7y-null-eğimli → 9y-erkek-anlamlı → 12y-erkek-güçlü (puberte-sonrası sürer); INUENDO gebelik-serumu → 5-9y tek-nokta, yaş-trendi YOK (CHAMACOS-güçlenmesi bu kohortta GÖRÜLMEDİ).
- **Etki büyüklüğü (standardize):** CHAMACOS erkek BMI-z +0.23-0.37 (SD~1.0 → ~0.25-0.35 SD, küçük-orta; OR 2.1-2.5 orta ama GA-alt 1.00-kırılgan); INUENDO |β| ≤0.12 z (ihmal-edilebilir); Ukrayna-ters-hücre −0.35 z (dar-alt-grup).
- **Dropout / kayıp veri:** CHAMACOS %~40 kayıp (601-kayıt → 240-analiz); INUENDO %23 kayıp (1441 → 1109; ülke-izlem Grönland %89 / Ukrayna %80 / Polonya %36, Polonya-seçim-yanlılığı şerhi). ITT yok; complete-case + duyarlılık (Faroe-multiple-imputation-benzer / CHAMACOS-tam-verili-benzer).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Warner-2013 Fig1 (BMI-z-doğrusal-eğim) + Fig2-3 (yaş-etkileşim GEE-eğrileri) Tab2-sayılarıyla aynı, ek-sayı yok; Warner-2014 Fig1 (puberte-tabakalı) Tab3/Tab4-ile-aynı; Høyer overweight-OR "data not shown" (K1-gereği tabloya girmedi); hiçbir abstract-cümle VERİ'ye girmedi.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı-soru (prenatal-OC → çocuk-adiposite) iki-doz-kutbunda zıt-davranır: para-mesleki-yüksek-kutup (Salinas-tarım-toplumu, DDE-medyan 1129 ng/g) erkek-pozitif zincir kurar (7y-null → 9y-erkek β+0.34/OR-2.5 → 12y-erkek β+0.37/0.26/0.31, üç-analitte-birden anlamlı, puberte-ayarına-dayanıklı, çoklu-sonlanımda yön-uyumlu); genel-pop-kutbu (INUENDO 3-ülke, Grönland-yüksek-ucu-dahil CB-153-üst-369 ng/g) prenatal + postnatal 4-ana-estimatta SIFIR-bandıdır (β −0.10-−0.07/+0.12/−0.03, GA-sıfırı-ortalar, P-trend 0.41-0.73) + cinsiyet-tabakasında fark YOK. Doz-ayrımı Fig-düzeyinde tutanaklıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Salinas-erkek-paterni genel-pop-genellemesi DEĞİL (INUENDO sex-ceiling + Valvi-kız-baskın-yön-tutarsızlığı + INUENDO-seks-NS); (ii) INUENDO-null "POP-güvenlidir" DEĞİL (etki-kanıtı-değil, sürücü-kanıtı-yokluğu; CB-153-tek-kongener + BMI-z-tek-fenotip + Polonya-n=92-güç-tavanı); (iii) Ukrayna-orta-DDE-ters-yön (−0.35) "koruyucu" okunamaz (tek-hücre, çoklu-test-içi); (iv) Valvi-T2-anlamlı/T3-null + CARDIA-ters-U yüksek-doz-sönümünü gösterir, monoton-genelleme YASAK.
- **Nedensellik etiketi (K6):** KATKILI (zayıf-orta, prenatal-pencere-amplifikatörü; doz-kutbu-koşullu) · **Gerekçe:** prospektif zaman-sırası + doz-sürekli-çoklu-sonlanım-yön-uyumu + yaşla-güçlenme var (pozitif-kutup) AMA müdahale yok + etki küçük-orta/kırılgan-GA + alt-grup-bağımlı + rezidüel-konfounder (SES/balık-diyet/emzirme/parite) yazarca-itiraflı + genel-pop-kutbunda tutarlılık-şartı sağlanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; ayrıştırıcı veri KISMEN · Olumlu: her iki kohort maternal-prepregnancy-BMI-ayarlı; CHAMACOS doğum-ağırlığı + TV-süresi-ayarlı; INUENDO paternal-BMI + emzirme-süresi-ayarlı + Verner-modeliyle postnatal-transfer ayrı-satırda. Kapatmaz: (i) yağ-havuzu → serum-seyreltme/yoğunlaşma (gestasyonel-lipid-dinamikleri ölçülmedi); (ii) emzirme-transferi prenatal-postnatal-yüksek-korelasyonlu (tam-ayrışmaz); (iii) tek-zamanlı-maternal-serum yarılanma-ömrü-varsayımı; (iv) CHAMACOS'ta maternal-DDT SES/doğum-kohortuyla güçlü-kümeli. Lipofilik-tavan AÇIK.
- **İnsana çeviri mesafesi:** doz-mesafesi ORTA (Salinas-paramesleki-üst genel-pop-üstü-aplikatör-altı; INUENDO-genel-pop-aralığı-Li-NHANES-ile-örtüşür); bağlam-mesafesi BÜYÜK (Salinas-düşük-gelirli-Latina-tarım + Grönland-Inuit-balık-diyeti + Doğu-Avrupa → birbirine-ve-genel-popülasyona genellenemez; obezite-bazı Salinas %56 vs INUENDO %18-27).
- **MetS-totoloji notu (Fig-düzeyi, prospektif-hükme-girmez):** Lee-2007 NHANES-kesitsel OC-pestisit Q4-MetS OR 5.3 (Tab1, n=721, p-trend <0.01) kulağa-düşmanca-gelir ama üç-nedenle VA-173-adiposite-hükmüne GİREMEZ: (1) **Tanım-totolojisi** — NCEP-ATP-III-MetS ≥3/5 bileşeninden biri abdominal-obezitedir (bel ≥102-erkek/≥88-kadın); lipofilik-POP zaten yağ-havuzuyla ilişkili olduğundan maruziyet + sonlanım aynı-havuzu iki-kez-sayar (bel-içeren-MetS ≠ saf-adiposite-sonlanımı; BMI-z/bel-z/yağ-% ile MetS ayrı-satırda tutulur). (2) **Kesitsel-tavan** — KESİTSEL≠PROSPEKTİF kuralı: zaman-sırası yok; kilo-verince-serum-artışı (+%2-4/kg; ~%10-kayıpta ~+%20) + insülin-rezistans-salımı + organ-dağılım-tavanı (registry B3-B6/B10) ters-yönü dışlayamaz; BMI-ayarında sönümlenme-tipi lipofilik-şüphe açıktır. (3) **Yorum-sınırı** — yazar-derleme-dili (Lee-2014 "POP-obezite tutarsız, adipoz güvenli-depo ikili-rolü") obezite-tavanını yazarın-kendisi-koyar; MetS-OR PAF-değildir (OR/RR ≠ PAF; eklemli-seri + PAF YOK). Sonuç: MetS-OR VA-173-prospektif-adiposite-hanesine taşınamaz; yalnızca totoloji-uyarısı olarak tutulur.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Warner-2014/2017:** "Higher prenatal DDT associated with increased BMI/waist/overweight at 9/12y in boys, not girls; support for chemical-obesogen hypothesis; continued follow-up informative." Nedensellik iddia etmez ("may alter risk"), puberte/SES-kısıtını yazar.
- **Warner-2013 (7y):** "Did not find significant positive relation at 7y; trend with age needs follow-up." — Yazarın-kendisi 7y'de tezi-destekler yöndedir; 9/12y'de aleyhe-döner (yaş-penceresi vurgusu).
- **Høyer-2014:** "No clear association between pregnancy and postnatal p,p'-DDE and CB-153 and BMI at 5-9y; hypothesis NOT supported; consistent with US-Collaborative-Perinatal-null." Genelleme-ididası YOK.
- **Lee-2007/2014-derleme:** Kesitsel-MetS-pozitifliği + "background POP-mixture can increase T2D risk; POP-obesity relations inconsistent; adipose dual-role (promotes-T2D + safe-store); large prospective serial-measurement studies needed." — Yorum, veri DEĞİL.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** kohort-Fig/Tab-ile UYUMLU (erkek-alt-grup + yaş-trendi + çoklu-sonlanım-yönü; INUENDO-null-tam-uyumlu); "popülasyon-sürücüsü" genellemesiyle UYUMSUZ (örneklem-seçilmiş, etki-küçük/alt-grup-bağımlı, eklemli-seri + PAF YOK, yazarların-kendi-ihtiyatı var; MetS-OR totoloji + kesitsel-tavanında kalır).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Üç-kohort non-randomize; maruziyet tek-zamanlı-maternal-serum (yarılanma-ömrü-varsayımı; gestasyonel-lipid-dinamikleri + emzirme-transferi ölçülmedi); CHAMACOS %40-kayıp-izlem (seçim-yanlılığı: kalanlar daha-yerleşik?); INUENDO Polonya n=92 + %36-izlem (havuz-estimatı Grönland+Ukrayna-sürükler); CB-153-tek-kongener total-PCB-vekil-DEĞİL (ülkeden-ülkeye DDE-korelasyonu 0.46-0.92-değişir); Verner-modeli-tahmini ölçüm-değil; Grönland-kırsal telefon/ebeveyn-formu ölçüm-gürültüsü; sonlanım INUENDO'da tek-nokta-BMI-z (bel/yağ-% yok → fenotip-tavanı).
- **İstatistik sorunları:** Çoklu-analit (o,p'-DDT/p,p'-DDT/p,p'-DDE/CB-153) × çoklu-sonlanım (BMI-z/bel-z/yağ-%/kategorik) × çoklu-tabaka (cinsiyet × maternal-BMI × puberte × ülke) düzeltmesiz; CHAMACOS OR-GA-alt-sınırları 1.00'de (2.51 [1.00-6.28], 2.11 [1.00-4.46] kırılgan); yaş-trendi p-int 0.08-0.21 sınırda; Valvi-T3-null + CARDIA-ters-U monotonluk-bozar; INUENDO overweight-OR "data-not-shown" (seçici-raporlama şerhi); sex-stratified-β'lar Høyer'de sayıyla-verilmedi (yalnızca "no difference" cümlesi → etkileşim-p YOK).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** CHAMACOS NIEHS P01ES009605/R01ES017054 + EPA R82670901/RD83171001/RD83451301 (kamu); INUENDO AB-çerçeve + Danimarka-kamu; Lee-NHANES CDC-kamu-havuzu. Beyanlı-ücretli-bilirkişilik YOK (taranan-beyan).
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (Valvi-RR-1.70/1.67 + Rhea-HCB/DDE-pozitif + Agay-Shay-RR-2.21 aynı-yön) ama TAM-replikasyon YOK (doz-kesimi log10/tersil/kvartil-farklı, cinsiyet-yönü Salinas-erkek vs Menorca/Faroe-kız-ters, DDE/HCB/DDT-sıralaması değişken, INUENDO-null + PBDE-ters). Stratakis-meta heterojenlik-notu korunur. Europe PMC REST 2026-11-04: 24722999/28917205/23512307/22027556-retraction `hitCount=0`; 24718355 `hitCount=1`, retraction-bayrağı YOK.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ledger yasağı — iddia-defteri satır-no yazılmadı; T400 kuralı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (aynı-yasak; yalnızca K5b-karşı-notu: omurga-1017-genelleme-kanadına INUENDO-sex-ceiling-tavanı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Warner-2025 CHAMACOS-MCS (PMID 39893912, orta-yaş-kardiyometabolik, erkek-patern dış-geçerlilik adayı); Ren-2026 E3N diyet-PBDE (PMID 42230986, ikame-Fig-adayı, Fig-açılmadı); INUENDO-US-Collaborative-Perinatal-atıf (ref-35, yüksek-doz-null-teyidi); Colicchio/Rhea-mix uzantıları (AYRI-satır, aynı-kohort-uzantısı bağımsız-tekrar DEĞİL)
- **Açtığı veri açığı:** (1) Eklemli POP-serum + obezite-prevalans joint-serisi YOK (ülke-düzeyinde yıllık-POP + güncel-pestisit-biyomonitoring + obezite-prevalansı, yaş/kohort/SES-ayarlı); (2) PAF TAHMİNİ YOK (OR/RR ≠ PAF); (3) güncel-pestisit (glifosat/neonikotinoid/organofosfat) × prospektif-BMI serisi YOK; (4) maternal-lipid-dinamikleri + emzirme-transferi-ayarlı lipofilik-tavanı-kapatan kohort YOK; (5) ön-kayıtlı, doz-eşiği-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK
