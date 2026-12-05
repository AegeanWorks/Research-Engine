# VA-179 Doğum-Ağırlığı × Yetişkin-Adipozite Prospektif-Bağ — Tek Arama Kaydı

## KÜNYE
- Tarih: 2026-11-04
- VA: VA-179 prospektif (doğum-ağırlığı × yetişkin-adipozite, U-eğrisi sorgusu)
- Arama-dizesi: `TITLE_ABS:("birth weight" OR macrosomia OR "small for gestational age") AND TITLE_ABS:(obesity OR adiposity OR BMI) AND TITLE_ABS:(prospective OR cohort OR longitudinal OR "U-shaped")`
- Kaynak: Europe PMC REST `https://www.ebi.ac.uk/europepmc/webservices/rest/search`, `resultType=core`, `pageSize=25`
- Hit: 3521 (2026-11-04 sorgusu, ilk 25 kayıt tarandı; tekrar/dönen + doğum-kategorisi/izlem/sonlanım üçlüsü eksikler elendi)
- Doğrulama: PMID'ler Europe PMC REST `EXT_ID:` ile tek-tek doğrulandı (9 PMID, hit=1 her biri); geri-çekme (retraction/retracted pubType) notu YOK
- Kurallar: K1 (birincil-kaynak önceliği); K8 (üçlü: doğum-kategorisi + izlem-süresi + sonlanım zorunlu); K12f tavanı (bu kayıt Ledger/Z-skoru/senteze yazmaz)
- Dil: Türkçe
- U-EĞRİSİ≠MONOTONİK KURALI: IUGR/düşük-ucu ile makrozomi/yüksek-ucu aşağıda ayrı-satırda tutuldu; diyabet-U'su adipozite-kanıtı gibi yazılmadı

## SINIFLANDIRMA
- Tür: prospektif-bağ taraması (meta-analiz omurgası + makrozomi-kohortları + ROLO-sekonderleri)
- Kapsam: Fig/Tab düzeyinde sayı verenler (Harder-T2D-U, Schellong-U-testi, Zhao-erişkin, Yu-obezite, IDEFICS, Pan-Çin, ROLO-preteen/trajektori, Lin-Çin dahil)
- Hariç: kesitsel, SGA-tanımı + izlem vermeyen, sonlanımı BMI/adiposite olmayan, protokol-dışı derleme

## TASARIM
1. **Schellong ve ark. 2012 PLoS One, PMID:23082214, PMCID:PMC3474767** — Sistematik derleme + meta-analiz (omurga).
   - Doğum-kategorisi: düşük <2500 g / normal 2500-4000 g / yüksek >4000 g.
   - İzlem: 1-75 yaş (66 çalışma, 26 ülke, N=643.902 kişi).
   - Sonlanım: uzun-dönem overweight riski (OR) + meta-regresyon (Fig2/Fig3/Tab).
   - Doğrulama: Europe PMC hit=1, `isOpenAccess=Y`; geri-çekme YOK.
2. **Harder ve ark. 2007 Am J Epidemiol, PMID:17215379, DOI:10.1093/aje/kwk071** — Meta-analiz (T2D-U karşı-omurgası, adipozite DEĞİL).
   - Doğum-kategorisi: düşük <2500 g / normal 2500-4000 g / yüksek >4000 g.
   - İzlem: erişkin T2D (14 çalışma, N=132.180).
   - Sonlanım: T2D OR + U-testi (meta-regresyon/kategorik).
   - Doğrulama: Europe PMC hit=1; geri-çekme YOK.
3. **Zhao ve ark. 2012 Eur J Pediatr, PMID:22383072, DOI:10.1007/s00431-012-1701-0** — Erişkin meta-analizi.
   - Doğum-kategorisi: düşük <2500 / normal 2500-4000 / yüksek ≥4000 g.
   - İzlem: erişkin overweight/obezite (15 çalışma, N=211.457).
   - Sonlanım: OR + BMI mean-difference.
   - Doğrulama: Europe PMC hit=1; geri-çekme YOK.
4. **Yu ve ark. 2011 Obes Rev, PMID:21438992, DOI:10.1111/j.1467-789X.2011.00867.x** — Sistematik derleme + meta-analiz.
   - Doğum-kategorisi: düşük <2500 / yüksek >4000 g (± normal-ref).
   - İzlem: okul-öncesi → ergenlik (33 çalışma, 20'si meta).
   - Sonlanım: obezite OR.
   - Doğrulama: Europe PMC hit=1; geri-çekme YOK.
5. **Sparano ve ark. 2013 Matern Child Health J (IDEFICS), PMID:22976881, DOI:10.1007/s10995-012-1136-2** — Avrupa kohortu.
   - Doğum-kategorisi: >90. persentil makrozomi (Macro-ND / Macro-D) vs AGA-ND.
   - İzlem: doğum → 6.0±1.8 yaş (n=10.468).
   - Sonlanım: overweight/obezite + BMI/çevre/deri-kıvrımı (Tab).
   - Doğrulama: Europe PMC hit=1; geri-çekme YOK.
6. **Pan ve ark. 2019 World J Pediatr, PMID:30635839, DOI:10.1007/s12519-018-0218-7** — Batı-Çin kohortu.
   - Doğum-kategorisi: makrozomi ≥4000 g vs normal 2500-3999 g.
   - İzlem: doğum → <3 yaş (n=1767, 714 makrozomik).
   - Sonlanım: obezite z-skoru (weight-for-length/age, BMI-for-age) (Tab).
   - Doğrulama: Europe PMC hit=1; geri-çekme YOK.
7. **Callanan ve ark. 2023 Nutr Metab (ROLO-preteen), PMID:37667333, PMCID:PMC10476328** — ROLO sekonder-analizi.
   - Doğum-kategorisi: ≥4 kg (n=208) ve ≥4.5 kg (n=65) eşikleri.
   - İzlem: doğum → 9-11 yaş (n=405; biyobelirteç n=213).
   - Sonlanım: BMI-z, boy-z, DXA-yağsız-kütle, C3/ICAM-1, shuttle-run (Tab2/Tab3/Fig).
   - Doğrulama: Europe PMC hit=1, `isOpenAccess=Y`; geri-çekme YOK.
8. **Callanan ve ark. 2025 J Obes (ROLO-trajektori), PMID:41132617, PMCID:PMC12543617** — ROLO longitudinal.
   - Doğum-kategorisi: ≥4 kg vs <4 kg.
   - İzlem: doğum, 6-ay, 2/5/10 yaş (n=337, 181 ≥4 kg; spline-multilevel).
   - Sonlanım: ağırlık/boy/BMI/çevre trajektorileri (Fig/Tab).
   - Doğrulama: Europe PMC hit=1, `isOpenAccess=Y`; geri-çekme YOK.
9. **Lin ve ark. 2025 Front Public Health, PMID:40196860, PMCID:PMC11973101** — Çin okul-longitudinali.
   - Doğum-kategorisi: <3.0 / 3.0-3.4 / 3.5-3.9 / ≥4.0 kg (makrozomi).
   - İzlem: 2016-2019, 7-10 yaş → 11-13 yaş (n=1204).
   - Sonlanım: genel-obezite (BMI) + santral-obezite (WHtR) (Tab2/Fig).
   - Doğrulama: Europe PMC hit=1, `isOpenAccess=Y`; geri-çekme YOK.
10. **2026-11-04 ilk-25 eleme notu:** SGA-fetal-büyüme + maternal-BMI/GDM exposé'lu başlıklar ile osteoporoz/demans dışı sonlanımlar üçlüsü (kategori+süre+adiposite) vermedikleri için omurgaya alınmadı.

## VERİ
- IUGR/düşük-ucu (AYRI SATIR — monotonik-U birleştirilmedi):
  - Schellong: düşük (<2500) vs ≥2500 OR=0.67 (0.59-0.76); normal-ref (2500-4000) OR=0.73 (0.63-0.84). Yön: AZALMIŞ-overweight-riski.
  - Yu: düşük (<2500) vs ≥2500 OR=0.61 (0.46-0.80); seçim-yanlılıklı 2 çalışma çıkınca OR=0.77 (0.58-1.04) null; kohort/large/high-quality alt-grupta null.
  - Zhao-erişkin: düşük vs normal OR=1.17 (0.94-1.46) null; BMI fark -0.14 kg/m²; düşük vs ≥2500 OR=1.12 (0.90-1.40) null; BMI fark -0.42.
  - Lin: düşük (<3.0 kg) referans-altı; lineer-eğrilerde en-düşük antropometri; WHtR J-şekli yalnızca erkek 11-13y (p=0.026).
- Makrozomi/yüksek-ucu (AYRI SATIR):
  - Schellong: yüksek (>4000) OR=1.66 (1.55-1.77); normal-ref OR=1.60 (1.45-1.77); ayarlı OR=1.96 (1.43-2.67). Meta-regresyon lineer-pozitif (p<0.001). U-bulan: meta-içi 3/66 (%4.5), derleme-geneli 6/108 (%5.6).
  - Yu: yüksek (>4000) vs ≤4000 OR=2.07 (1.91-2.24); okul-öncesi→ergenlik alt-gruplarında korunur.
  - Zhao-erişkin: yüksek vs normal OR=1.46 (1.27-1.68); BMI fark +0.76 kg/m²; yüksek vs <4000 OR=1.43 (1.25-1.64); BMI fark +0.79. Yazar-sonuç: lineer/J/U YOK, yalnızca-yüksek-etkisi.
  - IDEFICS: Macro-ND erkek OR=1.7 (1.3-2.2), kız OR=1.6 (1.3-2.0); Macro-D kız OR=2.6 (1.1-6.4); BMI/çevre/deri-kıvrımı makrozomikte yüksek.
  - Pan: makrozomi obezite OR weight-for-length 1.90 (1.04-3.49); weight-for-age 3.74 (1.96-7.14); BMI-for-age 1.64 (0.89-3.00) ns.
  - ROLO-preteen: ≥4.5 kg weight-z B=+0.325 (0.018-0.633), height-z +0.391 (0.079-0.703), yağsız-kütle +1.353 kg (0.264-2.442), dayanıklılık +0.407 (0.006-0.808); ≥4 kg C3 B=-0.095 (-0.162--0.029). Overweight/obezite %29.3 ama yazar: adverse-kardiyometabolik güçlü-kanıt YOK.
  - ROLO-trajektori: crude/adjusted nulla-yakın, erken-büyüme dışında 10-yıllık anlamlı-trajektori YOK.
  - Lin: 3.5-3.9 kg OR=1.5 (1.1-2.0); makrozomi OR=1.4 (1.0-2.0); santral-obeziteyle bağ YOK (J hariç).
- Diyabet-U karşı-çıpa (adiposite-U DEĞİL):
  - Harder-T2D: düşük vs ≥2500 OR=1.32 (1.06-1.64); yüksek vs ≤4000 OR=1.27 (1.01-1.59); normal-ref düşük 1.47 (1.26-1.72), yüksek 1.36 (1.07-1.73). U-doğrulandı. Adiposite-omurgasıyla karıştırılmadı.

## VERİDEN ÇIKARDIĞIMIZ
- Adiposite-ucu monotona-yakın asimetriktir: düşük-uc AZALTIR/nulla-gider, yüksek-uc ARTIRIR; çift-uc-artışı (gerçek-U) adipositede meta-düzeyde YOK.
- Yüksek-uc etkisi tutarlı ama büyüklük ılımlı (OR ~1.4-2.1, BMI +0.76-0.79); ROLO-uzun-izlemde sönümlenir (preteen/trajektori null'a-yakın).
- Harder-T2D-U'su adipositeye taşınamaz; T2D-U ile overweight-monotonluğu aynı-eğri DEĞİL.
- SGA/IUGR-ucundan yetişkin-obeziteye U-okunamaz; düşük-ucun obezite-artışı iddiası kohort-kısıtında desteksiz.

## YAZAR İDDİASI
- Schellong: "Düşük doğum-ağırlığı uzun-dönem overweighti azaltır, yüksek doğum-ağırlığı ~2-kat artırır; intrauterin-overnütrisyonu önlemek korunmadır."
- Harder-T2D: "Diyabet-riski U-şekillidir; small-baby-hipotezi lineer-ters DEĞİL."
- Zhao: "Erişkinde lineer/J/U YOK; yalnızca yüksek-doğum-ağırlığı overweight/obeziteyi artırır."
- Yu: "Yüksek-BW obeziteyi artırır, prenatal-etki aracısı olabilir."
- ROLO (2023/2025): "Makrozomi tek-başına uzun-dönem kardiyometabolik-risk DEĞİL; trajektori klinik-anlamsız-zayıf."
- IDEFICS/Pan/Lin: "Makrozomi çocukluk-obezitesinin bağımsız-öncülüdür (maternal-diyabetten bağımsız IDEFICS; erken-yaş Pan/Lin)."

## ZAYIFLIKLAR
- Schellong: 1-75 yaş havuzu (heterojenite yüksek); bireysel-düzey kovaryat yok; 42 çalışma meta-dışı (seçim); overweight-tanımı çalışma-bağımlı.
- Harder-T2D: adiposite-sonlanımı YOK (bu kayda yalnızca U-karıştırma-kontrolü için alındı); eski-literatür (2011-öncesi).
- Zhao/Yu: örtüşen-birinciller (çift-sayım riski); yayın-yanlılığı dışlanamaz; SGA/IUGR gestasyonel-yaş-ayarı tutarsız.
- IDEFICS: retrospektif-doğum-verisi (anket + kayıt); diyabet-anne-kümesi küçük (Macro-D güvensiz).
- Pan: <3 yaş obezite-tanımı WHO-z-eşiğine duyarlı (BMI-for-age ns); rezidüel konfounder (beslenme/büyüme-hızı).
- ROLO: önceki-makrozomik-doğumdan seçilmiş-anne (genellenemez); n küçük (337/405); non-fasting biyobelirteç; çoklu-test.
- Lin: tek-bölge Çin-örneklemi; doğum-ağırlığı anket-kayıt karması; santral-obezite J-şekli tek-alt-grup (erkek).

## BAĞLANTILAR
- Omurga-yeniden-okuma: Schellong Fig2 (düşük-uc OR=0.67) + Fig3 (yüksek-uc OR=1.66) + ayarlı OR=1.96 + meta-regresyon p<0.001 VA-179 sayısal-iskeleti kurar; Harder-T2D Tab (1.32/1.27, normal-ref 1.47/1.36) U-karşı-çıpasıdır; Zhao Tab (1.17-null / 1.46) + Yu Tab (2.07 / 0.61→0.77-null) + IDEFICS/Pan/ROLO/Lin Tab'ları makrozomi-kolu tamamlar.
- Sonraki-iş (bu kayda DAHİL DEĞİL, Ledger'a dokunulmadı): catch-up-büyüme + maternal-BMI/GDM-ayrışımı avı; SGA-kohort üçlü-tamamlama.
