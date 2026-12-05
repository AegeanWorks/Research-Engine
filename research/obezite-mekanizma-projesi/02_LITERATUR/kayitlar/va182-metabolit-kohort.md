# VA-182 Ftalat-Metabolit-Kohort + Harley-Tavanı (Fig-Düzeyi)

> T424 · VA-182 metabolit-heterojenite + Harley-tavanı Fig-düzeyi tarama.
> Kural: Figür/supplement, asla abstract (abstracttan sayı alınmadı). Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı. Omurga yeniden okunmadı; aynı Fig'e ikinci iddia yazılmadı.

---

## KÜNYE
- **Başlık:** Prenatal ftalat metabolitleri × çocukluk adipozitesi — metabolit-spesifik kohort çifti (Harley-CHAMACOS pro-sinyal + Buckley-Mount Sinai null/ters) + Harley-tavanı
- **Yazarlar / yıl / dergi:**
  - (A) Harley KG ve ark. / 2017 / Pediatr Res 82(3):405-415 — CHAMACOS
  - (B) Buckley JP ve ark. / 2016 / Environ Health Perspect 124(4):507-513 — Mount Sinai NYC
- **DOI / PMID:**
  - (A) 10.1038/pr.2017.112 / PMID 28426647 / PMCID PMC5581502
  - (B) 10.1289/ehp.1509788 / PMID 26308089 / PMCID PMC4829985
- **Tam metne erişildi mi:** evet (her ikisi açık-erişim PMC; Tab4/Tab5/Fig1/Fig2 + Tab4/Fig1/Tab5 sayıları tam-metin + eTablolardan alındı)
- **Supplement okundu mu:** evet (A: Suppl Fig S1 DAG + Tab S1 kayıp-karşılaştırma + Tab S2 yaş-cinsiyet %yağ/BMI + Tab S3 cinsiyet-tabakalı + Tab S4 duyarlılık; B: Suppl Fig S1 DAG + Tab S1 BMI-z + Tab S2 cinsiyet-tabakalı-tertil + Tab S3 BMI-z-tertil)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T424 VA-182 worker
- **Geri çekilme notu:** Europe PMC REST 2026-11-04 izi (ön-kayıtlarda): her iki PMID `ppublish`, `commentCorrectionList` yalnızca yorum/düzeltme, retraction bayrağı YOK
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md`

## SINIFLANDIRMA
- **D kodu:** D3 (prospektif doğum-kohortu çifti; prenatal idrar + tekrarlı çocuk izlemi)
- **E kodu:** E1 (çevresel doz; maternal spot-idrar µg/L, sg/kreatinin-ayarlı) · **Gerekçe:** kullanılan doz = kohort-içi gözlenen gebelik idrar dağılımı (mesleki-altı arka-plan; Harley Tab3 GM: MEP 236.0 sg-ayarlı ng/mL, ΣDEHP 0.2 nmol/mL; Buckley Tab2 GM: MEP 223 µg/L, ΣDEHP 0.284 µmol/L) ; insanda ölçülen aralık = aynı matriks (gebe spot-idrar) ; oran = ~1 kat (matriks-içi)
- **İlgili katman(lar):** L1 (popülasyon epidemiyoloji) + L3 (kohort izlem) + L9 (gelişimsel programlama, prenatal-pencere)
- **İlgili hipotez kartı/kartları:** H10 (ftalat)
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:**
  - (A) CHAMACOS: Salinas, Meksika-kökenli düşük-gelirli Latina gebe + çocuk; 1999-2000 gebe-kaydı
  - (B) Mount Sinai: NYC primipar tekil-gebelik + çocuk; 1998-2002 gebe-kaydı
- **n:** (A) toplam 345 analiz (601 kayıt → 537 canlı-doğum → 365 ≥1-antropometri → 3 ikizden biri düşüldü → 17 ftalatsız dışlandı → 345); 12y ~320 ziyaret; GEE 341 çocuk / 1552 gözlem (aşırı-kilo/obez), 1551 gözlem (BMI-z/bel-z), 289 çocuk / 801 gözlem (%yağ) ; grup başına Fig1 kvartil ~75-85/grup · (B) toplam 404 doğum-kohortu (479 kayıt → 75 dışlama → 404; 382 idrarlı → 2 seyreltik dışlandı → 380); analiz 180 çocuk (82 kız, 98 erkek); 363 toplam ziyaret (%yağ), 364 (BMI-z) ; **biyolojik replikat** A:345 / B:180 ; teknik replikat yok
- **Süre:**
  - (A) gebelikte 2× spot idrar (ort 14.0±4.8 ve 26.9±2.5 hf) → çocuk 5 / 7 / 9 / 10.5 / 12y antropometri
  - (B) gebelikte 1× spot idrar (25-40 hf, ort 31.5 hf) → çocuk 3 ziyaret (ort 4.9 / 6.2 / 7.8y; 4-9y bandı)
- **Maruziyet / müdahale:** 11 metabolit / 8 ana ftalat (Tab1 karşılığı): MEP/DEP, MBP/DBP, MiBP/DiBP, MBzP/BBzP, MEHP+MEHHP+MEOHP+MECPP=ΣDEHP (molar-toplam), MCPP (non-spesifik/YM), MCOP/DiNP, MCNP/DiDP; log2-sürekli (iki-kat-artış) + kvartil/tertil + BKMR karışım (A); ln-SD-sürekli + tertil + çoklu-metabolit hiyerarşik Bayes (B); sg/kreatinin-ayarlı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması (iki-kat-sürekli + Q1-ref / T1-ref); plasebo YOK (gözlemsel)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — / analiz — (gözlemsel kohort)
- **Birincil sonlanım (önceden belirlenmiş):** (A) BMI-z (CDC-2000) + bel-z + %yağ (BIA Tanita TBF-300A, 9y+) + fazla-kilolu/obez (≥85p) — çoklu-sonlanım, çoklu-analit şerhli (K9 ikincil-hipotez bayrağı) ; (B) %yağ-kütlesi (sürekli, Tanita TBF-300, tekrarlı) + BMI-z (sekonder) — tek-primer + çoklu-analit şerhli
- **Ölçüm yöntemi:** eğitimli-personel tartı/boy/bel (triplike-ort) + BIA %yağ + CDC z-skoru; idrar SPE-HPLC-izotop-dilüsyon-MS/MS (CDC); LOD 0.2-0.6 (A), Tab2 LOD'ları (B); LOD-altı enstrümantal-okuma veya log-normal-imputasyon; GEE (A) / lineer-karışık Bayes + random-intercept (B)
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS kohort-protokolü + Mount Sinai Çocuk-Çevre-Sağlığı protokolü; ftalat-obezite hipotezi sonradan-eklenmiş gözlemsel analiz (K9 ikincil-hipotez bayrağı; sonlanım-kayması değerlendirilemedi-açık)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz (insan kohort çifti)
Hücre çalışması ise (§3.4): uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

Yalnızca tam-metin Tablo/Figür + supplementten (abstract kullanılmadı):

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (A) 12y fazla-kilolu/obez, doubling MEP | referans (log2-sürekli) | adj-OR 1.3 | — | ~+%30 odds | %95 GA 1.1-1.5 | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MBP (tüm) | referans | adj-OR 1.2 | — | ~+%20 | %95 GA 1.0-1.4 | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MBP erkek / kız | referans | erkek 1.4 / kız 1.0 | — | — | erkek 1.1-1.8 / kız 0.8-1.3; sex-int p=0.04 | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MiBP | referans | adj-OR 1.1 | — | — | %95 GA 1.0-1.3 (null-sınır) | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MBzP | referans | adj-OR 1.2 | — | ~+%20 | %95 GA 1.0-1.4 | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling ΣDEHP | referans | adj-OR 1.3 | — | ~+%30 | %95 GA 1.0-1.6 | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MCPP | referans | adj-OR 1.1 | — | — | %95 GA 0.9-1.3 (null) | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MCOP | referans | adj-OR 1.1 | — | — | %95 GA 0.8-1.3 (null) | A-Tab4 |
| (A) 12y fazla-kilolu/obez, doubling MCNP | referans | adj-OR 1.1 | — | — | %95 GA 0.8-1.4 (null; 5y'de 1.2 [1.0-1.6] sonra söner) | A-Tab4 |
| (A) 12y Q4-vs-Q1 MEP | Q1 referans | adj-OR 2.0 | — | ~+%100 | %95 GA 1.0-3.9 | A-Fig1+Metin |
| (A) 12y Q4-vs-Q1 MBP | Q1 referans | adj-OR 2.1 | — | ~+%110 | %95 GA 1.1-4.2 | A-Fig1+Metin |
| (A) 12y Q4-vs-Q1 MBzP | Q1 referans | adj-OR 1.9 | — | ~+%90 | %95 GA 0.9-3.7 (sınırda) | A-Fig1+Metin |
| (A) 12y Q4-vs-Q1 ΣDEHP | Q1 referans | adj-OR 2.2 | — | ~+%120 | %95 GA 1.1-4.5 | A-Fig1+Metin |
| (A) 12y BMI-z, doubling MEP | referans (sürekli) | β +0.10 z | +0.10 z | — | %95 GA 0.04-0.16 | A-Tab5 |
| (A) 12y bel-z, doubling MEP | referans | β +0.10 z | +0.10 z | — | %95 GA 0.04-0.16 | A-Tab5 |
| (A) 12y %yağ, doubling MEP | referans | β +1.0 pp | +1.0 pp | — | %95 GA 0.3-1.7 | A-Tab5 |
| (A) 12y BMI-z, doubling ΣDEHP | referans | β +0.08 z | +0.08 z | — | %95 GA -0.03-0.19 (null) | A-Tab5 |
| (A) 12y %yağ, doubling ΣDEHP | referans | β +1.1 pp | +1.1 pp | — | %95 GA -0.2-2.4 (null) | A-Tab5 |
| (A) BKMR 12y BMI-z (tümü-medyan) | diğerleri medyanda | MEP/MBP/MBzP/ΣDEHP pozitif-eğim sürer; MCPP+MCOP negatif-eğim (MCPP seyrek-veri-etkili) | — | — | %95 kredibil-aralık Fig2'de | A-Fig2 |
| (B) %yağ, 1-SD ln-artış (tümü, multipl-model) | referans (sürekli) | tüm-analitler null (MEP +0.12; MnBP -0.86; MiBP +0.34; MCPP +0.63; MBzP +0.67; ΣDEHP -0.89) | ~0 pp | — | %95 kredibil-aralıkların tamamı null'u içerir | B-Tab4 |
| (B) %yağ, ΣDEHP T2 vs T1 | T1 referans | -1.77 pp | -1.77 pp | — | %95 GA -4.48-0.97 (null) | B-Fig1+Metin |
| (B) %yağ, ΣDEHP T3 vs T1 | T1 referans | -3.06 pp | -3.06 pp | — | %95 GA -5.99--0.09 (ters-anlamlı) | B-Fig1+Metin |
| (B) %yağ, diğer-tertiller (MEP/MnBP/MiBP/MBzP/MCPP) T2/T3 vs T1 | T1 referans | ~0 pp | ~0 pp | — | GA null'u içerir (kanıt-yok) | B-Tab S2+Metin |
| (B) %yağ × cinsiyet-etkileşimi (sürekli, tüm-analitler) | — | ftalat×sex çarpım-terimi | — | — | %80 GA tamamı null'u içerir (NS, liberal-eşikte-bile) | B-Tab4+Metin |
| (B) %yağ × cinsiyet-etkileşimi (tertil) | — | tertil×sex fark-kanıtı YOK | — | — | GA geniş (NS) | B-Tab S2 |

- **Dağılım ölçüsü:** adj-OR ±%95 GA + GEE β ±GA (A); Bayes β ±%95 kredibil-aralığı + tertil %pp ±GA (B). SEM değil. Ham SD: A-Tab1 kohort-bazı + Suppl-Tab S2 yaş-cinsiyet boy/kilo/bel/%yağ; B-Tab3 yaş-ziyaret %yağ (tüm 18.4±8.4; V1 15.3±7.5; V2 17.5±7.2; V3 21.2±9.0).
- **Baz değer (baseline) ve mutlak ölçek (K8):** (A) kohort-bazı yüksek-adipoziteli: 12y fazla-kilolu/obez ~%59 (58+130/320: %18.1+%40.6; metinde %58.5); maternal prepregnancy fazla-kilo/obez >%65; idrar GM Tab3'te (MEP sg-ayarlı 236.0 ng/mL; ΣDEHP 0.2 nmol/mL). Mutlak BMI-z/bel-z/%yağ farkı Tab5 β'larında (MEP +0.10 z / +1.0 pp küçük-orta; diğerleri küçük/null). Q1-referans mutlakları Fig1/Tab4'te; doubling-OR'lar bu-baz üstüne görece-artış. (B) baz Tab1+Tab3: %yağ-kütlesi ham-ort ±SD (yukarıda); idrar GM Tab2'de (MEP 223 µg/L; ΣDEHP 0.284 µmol/L; NHANES-kadın GM üstü). Mutlak ölçek = yüzde-puanı fark (ΣDEHP T3-T1 -3.06 pp; T2-T1 -1.77 pp). OR-değil direkt-yağ-kütlesi.
- **Doz–yanıt (K4):** kaç doz seviyesi (A) sürekli-log2 + Q1-Q4 + BKMR-eğrisi; (B) sürekli-SD + T1/T2/T3 · monotonik mi (A) MEP monoton-pozitif (5→12y OR 1.3 sabit); MBP/MBzP/ΣDEHP Q4-tepeli (OR 1.9-2.2) ama Tab5'te yaşla-sönme (MBP/MBzP/ΣDEHP erken-güçlü/geç-zayıf); MCPP/MCOP/MCNP doz-eğimsiz-null (BKMR'de MCPP/MCOP negatif-eğim) · (B) ΣDEHP monotonik-ters (0→-1.77→-3.06); diğerleri eğimsiz-null · eğrinin şekli lineer/null-uyumlu (A-Fig2 BKMR; B-spline/eFig kardeş-yayında lineer/null)
- **Zaman seyri:** (A) 5y→12y sürer, 12y'de tepe (yaşla-güçlenme; GEE yaş-boyu MEP/MBzP/ΣDEHP anlamlı); (B) 4y→9y tekrarlı-ölçümde sürer (random-intercept; yaşla-güçlenme YOK, tek-yön-ters)
- **Etki büyüklüğü (standardize):** (A) doubling-OR 1.2-1.3 (küçük), Q4-OR 2.0-2.2 (orta; GA-alt 1.0-1.1'de kırılgan); BMI-z +0.06-0.13 z, %yağ +0.7-1.2 pp (küçük). (B) sürekli-null (~0); tertil-ters küçük-orta (T3 -3.06 pp; GA-alt -0.09'da kırılgan)
- **Dropout / kayıp veri:** (A) %43 kayıp (601→345); complete-case + duyarlılık (kalanlar daha-yerleşik? seçim-şerhi; Suppl-Tab S1) · (B) %55 kayıp (404→180; genç/underweight/düşük-kazanım daha-kayıp; Tab1); complete-case + kayıp-duyarlılığı (sonuç-benzer) + selection-model (kayıp non-ignorable: %yağ +%1 → kayıp-OR 0.81 [0.69-0.94] ama ftalat-β'ları değişmez; B-Tab5)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A-Fig1 Q1-Q4 OR-merdiveni (MEP/MBP/MiBP/MBzP/ΣDEHP/MCPP/MCOP/MCNP; sayılar Tab4 ile aynı, ek-sayı yok); A-Fig2 BKMR-eğrileri (MCPP/MCOP negatif-dönüş; sayı Tab-dışı eğri); B-Fig1 ΣDEHP-tertil ters-merdiven (T1→T3); B-Tab S2 cinsiyet-tabakalı-tertil null-matrisleri
- **Harley-tavanı (TEKRAR-TAVANI, Fig-düzeyi):** aynı-CHAMACOS yeniden-analizler bağımsız sayılmaz: Berger 2021 (n=309, 5y, MEP+MCNP/DiDP karışım-pozitifi) + CHAMACOS büyüme-mixture re-analizi (n=335, 2-14y, aynı prenatal-örnek) + CHAMACOS karışım (ftalat+paraben+fenol, n=309) — aynı-kohort + kısmi-örtüşük-örneklem → tavan-dışı. Bağımsız-adaylar (HOME adölesan-kompozisyon; Generation R fetal-BMI; Taiwan 18y-trajektori; SEPAGES 3y-yağ; 3-kohort-havuzu n=707) bu kayıtta Fig-doğrulanmadı → sayılmaz (aday-listesi yalnızca tavan-notu)
- **Metabolit-heterojenite özeti (Fig-sayılarıyla):** tutarlı-pozitif: MEP/DEP (A'da 5-yaş-noktasında OR 1.3 + BMI-z/bel-z/%yağ üç-sonlanımda + BKMR'de sürer). Kısmi/pencere-bağımlı: MBP/DBP (erkek-vurgulu, sex-int p=0.04; kız-null), MBzP/BBzP (OR 1.2, Q4 1.9 sınırda; Tab5'te geç-sönme), ΣDEHP (A'da OR 1.3/Q4 2.2 ama Tab5 sürekli-null; B'de sürekli-null + tertil-ters -3.06). Null: MiBP (OR 1.1 null-sınır), MCPP (OR 1.1 null; BKMR-negatif), MCOP (OR 1.1 null; BKMR-negatif), MCNP (OR 1.1 null; 5y-tepe sonra sönme). Yön-karşıtlığı: A-ΣDEHP-pozitif vs B-ΣDEHP-ters; A-MBP-erkek-pozitif vs B-MnBP-null; A-MEP-kız-pozitif (OR 1.3) vs havuz-kardeş-kız-TERS (bu-kayıtta Fig-açılmadı, yalnızca yön-notu)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** İki bağımsız prenatal-kohortta (Salinas-CHAMACOS n=345, 2×-idrar + 5-12y; Mount-Sinai-NYC n=180, 1×-idrar + 4-9y) Fig/Tab-düzeyinde metabolit-spesifik ayrışma vardır: MEP/DEP tek başına üç-sonlanımda (BMI-z + bel-z + %yağ) ve GEE-yaş-boyu tutarlı-pozitiftir (doubling-OR 1.3 sabit; Q4 2.0; β +0.10 z / +1.0 pp). ΣDEHP/MBP/MBzP ikinci-katmanda tavanlı-pozitiftir (Q4 1.9-2.2) ama sürekli-β'da null-sınırda ve yaşla-söner. MiBP/MCPP/MCOP/MCNP Fig-düzeyinde null'dur (OR 1.0-1.1; BKMR'de MCPP/MCOP negatif-eğim). Karşı-kohortta (B) sürekli-tümü-null + ΣDEHP monotonik-ters-merdiven (-1.77 NS → -3.06 anlamlı) + liberal-%80'de-bile sex-NS vardır — aynı-pencerede (prenatal) direkt-%yağ ile çoğaltma YOK, yön-karşıtlığı VAR.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Hiçbir satır eklemli ülke-düzeyi ftalat-serum + obezite-prevalans JOINT-SERİSİ göstermez (kohort-içi izlemdir). Q4-OR 2.0-2.2 "iki-kat-risk" gibi okunamaz (baz ~%59 üstüne görece-odds; GA-alt 1.0-1.1'de kırılgan; mutlak β küçük: +0.10 z / +1.0 pp). B'deki -3.06 pp "DEHP zayıflatır" kanıtı DEĞİLDİR (tek-spot, n=180, GA-alt -0.09'da kırılgan). Aynı-CHAMACOS pozitiflikler bağımsız-doğrulama gibi okunamaz (TEKRAR-TAVANI). Abstract OR/β cümleleri Fig-verisi değildir; bu kayıt hiçbir abstract-sayıyı VERİ'ye almadı.
- **Nedensellik etiketi (K6):** KATKILI (zayıf-orta, prenatal-pencere-amplifikatörü; en-iyi-ihtimalle) — sürücü DEĞİL · **Gerekçe:** prospektif zaman-sırası var ama müdahale yok; etki küçük-orta ve metabolit/cinsiyet/pencere-bağımlı (MBP erkek-vurgulu p=0.04; ΣDEHP kohort-arası ters); rezidüel konfounder yazarca itiraflı; Buckley-null/TERS sürücü-eşiğini kapatır
- **Ters nedensellik kontrolü (K7 — KISA-YARILANMA + PVC-KONFOUNDER, uygulanabilir EVET; ayrıştırıcı veri KISMEN):** Olumlu: prenatal-maternal-idrar tasarımı çocuk-adipozitesi→idrar-seyreltme zincirini KIRAR (maruziyet doğumdan-önce); A'da 2×-idrar-ortalaması + BPA/DDE/PBDE-duyarlılık + prepregnancy-BMI/doğum-ağırlığı/puberte-duyarlılık; B'de prepregnancy-BMI + gestasyonel-kilo-alımı + sigara + emzirme-ayarlı + selection-model. Olumsuz: (i) yarılanma saatler-mertebesinde → 2× (A) / 1× (B) spot kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI; ICC ~0.2-0.5 bandı, A-tartışmada itiraflı; DEHP-ICC 0.06-0.29 literatür-tavanı); (ii) PVC-ambalajlı/işlenmiş-gıda ortak-kaynağı = hem ftalat hem enerji-yoğun-diyet (PVC-KONFOUNDER ayrıştırılamadı; A'da fast-food/gıda-güvensizliği + BPA-ayarlı ama FFQ-kısa; B'de diyet-ayarlı-değil); (iii) idrar-seyreltme/sg-düzeltme + emzirme-transferi + gestasyonel-seyreltme ayrı-satırda tutulmadı; (iv) A'da %43 + B'de %55 kayıp + tek-şehir/düşük-SES kümelenmesi. K7 **kapatılamadı** — ama null/TERS yönünde tavan, sürücü-lehine-tavan değil
- **KESİTSEL≠PROSPEKTİF:** Hatch/Stahlhut/Trasande kesitsel-sayıları bu-hükme GİREMEZ (kural gereği elendi; yalnızca tavan-notu)
- **TEK-SPOT-TAVANI:** 2×-gebe-idrarı bile kronik-maruziyet-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. Karışım-null/negatif (A-BKMR MCPP/MCOP-negatif; B-multi≈single; Gao-kardeş karışım-null yön-notu) doz-atfını zayıflatır
- **İkame-tavanı:** ΣDEHP-ters + non-DEHP-null ayrışması toplam-yük-sürücüsünü taşımaz; DEHP-düşüşü (Zota -%37/10y yön-notu) maruziyet-azalış-kanıtı DEĞİL (MiBP-+%206 + MCOP-+%149 ikame-artışı aynı-pencerede yön-notu); DINCH/DEHTP-analizi bu-çiftte YOK (tavan-belirtimi)
- **İnsana çeviri mesafesi:** Doz-mesafesi ORTA (çevresel idrar-düzeyi, Salinas-tarım/Meksika-kökenli-yüksek ama mesleki-altı; NYC-genel-popülasyon; matriks-içi ~1 kat); bağlam-mesafesi BÜYÜK (Salinas-Latina-tarım + NYC-tek-merkez-primipar + %43/%55-kayıp → genel-popülasyona genellenemez; obezite-bazı %59/%21 ile ABD-ortalaması üstü/değişken)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Harley 2017:** "In utero exposure to certain phthalates is associated with increased BMI and risk for overweight/obesity in childhood." Nedensellik iddia etmez ("associated", "further follow-up needed"); cinsiyet-etkileşim + SES/diyet kısıtını yazar; BKMR-karışım ihtiyatı var.
- **Buckley 2016:** "Prenatal phthalate exposures were not associated with increased body fat among children 4-9 years of age, though high prenatal DEHP exposure may be associated with lower fat mass in childhood." Nedensellik iddia etmez ("may be associated"); tek-spot + küçük-n + cinsiyet-güç kısıtını yazar.
- **Veriyle uyumlu mu:** kısmen. Kohort-Fig/Tab ile UYUMLU (çoklu-sonlanım + doz-eğim + yaş-trajektori + null/TERS cephesi); "popülasyon-sürücüsü" genellemesiyle UYUMSUZ (örneklem-seçilmiş, etki-küçük/alt-grup-bağımlı, eklemli-seri + PAF YOK, yazarların-kendi-ihtiyatı var).
- **Fark nerede:** Yazarlar "may/associated/need-follow-up" dili kullanır; veri yalnızca prenatal-pencere alt-grup-amplifikatörüdür; ekolojik-yük hesabı YOKTUR.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** İki kohort da non-randomize; maruziyet spot-idrar (yarılanma-saatler, gestasyonel-seyreltme + emzirme-transferi ölçülmedi); A %43 + B %55 kayıp-izlem (seçim-yanlılığı; duyarlılık-benzer ama kalıntı); B Tanita-ayak-ayak-BIA DXA-değil (hidrasyon-duyarlı; <7y-validasyonsuz, Horlick-denklemi-başarısız, Clasey-korelasyonlu ama kullanılmadı); diyet/SES FFQ/kısa-anket (PVC-konfounder yanlış-sınıflama; B'de enerji-alım-ayarlı-değil); tek-şehir-tek-merkez
- **İstatistik sorunları:** Çoklu-analit (A:8-metabolit + ΣDEHP; B:6-metabolit + ΣDEHP) × çoklu-sonlanım (BMI-z/bel-z/%yağ/kategorik) × çoklu-tabaka (cinsiyet × yaş × puberte) — düzeltme YOK; GA-alt-sınırları 1.0'da (MBP 1.0-1.4, ΣDEHP 1.0-1.6, MBzP-Q4 0.9-3.7; B-T3-alt -0.09; B-T2 null'u içerir) kırılgan; B sex-etkileşim-gücü-düşük (n=180, 82-kız/98-erkek) ama liberal-%80'de-bile NS (güç-itirazını kısmen-kapatır, tamamen-değil); non-monoton-tavan + eşik-artefaktı (MCPP-kategorik-vs-sürekli uyumsuzluğu kardeş-yayında yön-notu)
- **Cinsiyet/pencere-tutarsızlığı:** A-MBP/MCPP erkek-vurgulu (p=0.04/<0.1) vs A-MEP/MBzP/ΣDEHP kız-erkek-benzer vs B-kız-erkek-ikisi-null + %80-NS vs havuz-kız-TERS + Valvi-kız-pozitif/erkek-ters + Sol-erken-negatif/geç-pozitif (yön-notları) → biyolojik-mekanizma-uyumsuzluğu (estrogenik/anti-androjenik açıklama post-hoc)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A NIEHS R01ES021369 + CDC-intramural (kamu); B NIEHS + CDC-intramural (kamu). Beyanlı-ücretli-bilirkişilik YOK
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (A + Gao-kız-trajektori + Wen-18y + Sol-13y-LMW aynı-yön yön-notu) + yön-karşıtlığı VAR (B-null/TERS + havuz-BMI-z-null β -0.02 + Mohanto-EAR/overweight-null + Jiang-BMI-null + SELMA-kız-ters + ECHO-karışım-null yön-notu) ama TAM-replikasyon YOK: doz-kesimi (log2/tertil/kvartil/IQR/SD) farklı, cinsiyet-yönü kohort-arası ters, DDE/PCB-sıralaması tutarsız, Hunt-DINCH-ters yön-karışıklığı büyütür. Harley-tekrarı AJAR-borcu: Fig-düzey bağımsız-tekrar YOK (bu-çiftte B ters-yönde; aynı-CHAMACOS tavan-dışı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (T424 Fig-tarama kaydı; iddia-defterine satır yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (aynı gerekçe)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Gao 2023 Chemosphere PMID 37391081 (n=2950 MEP→FMI/ABSI, tam-metin Fig-gerekli)
  - Wen 2024 Taiwan PMID 38898267 (n=208 18y-trajektori, kapalı-erişim)
  - Kupsco 2022 PROGRESS PMID 34563522 (n=514 ΣDEHP OR 1.53, trimester-ort)
  - Buckley 2016 pooled-prenatal PMID 26745610 (n=707 BMI-z-null β -0.02 + kız-MEP/ΣDEHP-ters; Fig-gerekli)
  - Valvi 2015 Sabadell (yüksek-MW erkek-ters/kız-pozitif; Fig-gerekli)
- **Açtığı veri açığı:** (1) Eklemli ftalat-serum + obezite-prevalans joint-serisi YOK; (2) PAF TAHMİNİ YOK; (3) tekrarlı-idrar (≥3×-gebe + çocukluk) + DXA-yağ-kütlesi + PVC-diyet-ayarlı lipofilik-tavanı-kapatan kohort YOK; (4) ikame-kimyasallar (DINCH/DEHTP/DiNP) × prospektif-%yağ serisi YOK; (5) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK
- **Dokunulmayanlar:** ledger / Z-skor / sentez / iddia-defteri / INDEX / chunk / peer / trap / omurga — hiçbirine yazılmadı; yalnızca bu yeni dosya yazıldı
