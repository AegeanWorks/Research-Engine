# VA-183 — Bisfenol × prospektif-adipozite bağı (tek arama)

## KÜNYE (2026-11-04 / VA-183 prospektif)
- Görev: tek arama-dizesi, prospektif-bağ taraması. Başka iş yapılmadı; defter/ledger/Z-skoru/senteze dokunulmadı.
- Arama: `TITLE_ABS:(bisphenol OR BPA OR BPS) AND TITLE_ABS:(BMI OR obesity OR adiposity OR "body weight") AND TITLE_ABS:(prospective OR cohort OR longitudinal)`
- Kaynak: Europe PMC REST `search?query=...&format=json&pageSize=25&resultType=core`, synonym=false.
- Tarih: 2026-11-04. Hit: 239. İlk 25 kayıt tarandı (cursorMark ile dönen/isabit).
- Doğrulama: PMID'ler `EXT_ID:{pmid} AND SRC:MED` + `resultType=core` ile tek tek doğrulandı. Geri çekme notu: `isRetracted/retractionType` alanında işaret yok; Europe PMC kaydında retraction bayrağı yok.
- Kurallar: K1 (tek dize dışına çıkma yok); K8 (PMID REST doğrulama); K12f tavanı (tek-spot tavanı + kesitsel≠prospektif ayrımı uygulandı). Omurga yeniden okunmadı.

## SINIFLANDIRMA
- Prospektif-bağ kaydı: prenatal/erken-çocukluk bisfenol ölçümü → sonraki adipozite izlemi.
- KESİTSEL≠PROSPEKTİF KURALI uygulandı: eşzamanlı idrar-BPA × eşzamanlı Obezite (örn. 9 yaş BPA × 9 yaş BMI) prospektif sayılmadı, ayrı satırda tutuldu.
- TEK-SPOT-TAVANI uygulandı: tek spot idrar BPA/BPS/BPF, kısa yarı-ömür nedeniyle maruziyeti zayıf temsil eder; haftalık havuzlanmış idrar (SEPAGES) hariç tüm tek-spot sonuçlar tavanlı yorumlandı.
- Trasande-NHANES kesitsel satırı prospektif havuza katılmadı; Ikeda/Hokkaido prenatal-BPA kohortu bağlam satırı olarak eklendi.

## TASARIM
- Evren: yukarıdaki tek dize, Europe PMC TITLE_ABS eşleşmesi.
- Süzme: maruziyet-türü + izlem-süresi + sonlanım üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı (özet + core meta; tam-metin Fig/Tab çekimi yapılmadı, üçlü abstract/core'da doğrulanabilir olanlar listelendi).
- Dahil: prenatal BPA/BPF/BPS kohortları, tekrarlı çocukluk ölçümlü kohortlar, BPF/BPS adipokin kohortu, karışım-trajektori kohortları.
- Hariç (bu kayıt için): kesitsel NHANES analizleri (tek satır hariç), vaka-kontrol dışı mekanistik hücre çalışmaları, derlemeler.

## VERİ
Aşağıdaki üçlüler Europe PMC core + özet düzeyinde doğrulanmıştır. Tam referans DOI/PMID ile verilmiştir.

1. Lim vd. 2026 — PMID 42402351, DOI 10.1111/ijpo.70129, PMC13333248, Pediatr Obes.
   - Maruziyet: maternal mid-pregnancy idrar BPA, kreatinin-düzeltmeli, log-sürekli (ort ~2.3 µg/g).
   - İzlem: 528 anne-çocuk, Kore doğum kohortu; çocuk BMI/BMI z-skoru 2,4,6,8,10 yaş.
   - Sonlanım: 10 yaşta cinsiyet-diverjansı; mixed-model erkek +0.13 kg/m2 (95% CI 0.01,0.25), kız −0.20 kg/m2 (95% CI −0.32,−0.08) / 1-log BPA. Retraction: yok, OA.

2. Braun (HOME) 2014 — PMID 25073184, DOI 10.1289/ehp.1408258, PMC4216170, Environ Health Perspect.
   - Maruziyet: gebelik 2./3. trimester + erken-çocukluk spot BPA, kreatinin-normalize.
   - İzlem: 297 çift, Cincinnati; 2–5 yaş BMI linear-mixed + eğim.
   - Sonlanım: prenatal veya erken-çocukluk BPA ile 2–5 yaş BMI artışı yok (10-kat artış β −0.1 ve −0.2, n.s.); en yüksek erken-çocukluk tersilinde 2 yaşta −0.3 ama 2–5 yaş eğimi daha dik (+0.12/yıl vs +0.07/yıl). Retraction: yok.

3. Harley (CHAMACOS) 2013 — PMID 23416456, DOI 10.1289/ehp.1205548, PMC3620748, Environ Health Perspect.
   - Maruziyet: gebelikte 2 spot BPA + çocuk 5 ve 9 yaş spot BPA.
   - İzlem: n=311, 9 yaşa kadar longitudinal; 2–9 yaş BMI z-skoru.
   - Sonlanım: prenatal BPA kızlarda 9 yaş BMI z −0.47 (95% CI −0.87,−0.07), yağ % −4.36, fazla kilo/obezite OR 0.37 (0.16,0.91); 9 yaş eşzamanlı BPA × 9 yaş adipozite pozitif (kesitsel, prospektif sayılmaz). Retraction: yok.

4. Hoepner (CCCEH) 2016 — PMID 27187982, DOI 10.1289/EHP205, PMC5047776, Environ Health Perspect.
   - Maruziyet: prenatal + 3 ve 5 yaş spot BPA.
   - İzlem: NYC iç-şehir kohortu (prenatal n=375, 3y n=408, 5y n=518); 5 ve 7 yaş BMIZ, 7 yaş FMI/%BF/WC.
   - Sonlanım: prenatal BPA → 7 yaş FMI +0.31 kg/m2 (0.01,0.60), %BF +0.79 (0.03,1.55), WC +1.29 cm (0.29,2.30); BMIZ ve 5–7 BMIZ değişimi n.s.; çocukluk BPA n.s. Retraction: yok.

5. Vafeiadi (RHEA) 2016 — PMID 26821262, DOI 10.1016/j.envres.2016.01.017, Environ Res.
   - Maruziyet: 1. trimester maternal spot BPA + çocuk 2.5 ve 4 yaş spot BPA.
   - İzlem: 500 çift, Girit; 6 ay–4 yaş BMI, 4 yaş WC/deri-kıvrımı/toplam.
   - Sonlanım: erken-çocukluk yüksek BPA → 4 yaş adipozite artışı (β BMI ~0.2, WC +1.2 cm, deri-kıvrım +3.7 mm); prenatal tutarsız, kızda negatif/erkekte pozitif yön. Retraction: yok.

6. Guo vd. 2020 — PMID 32135373, DOI 10.1016/j.chemosphere.2020.126340, Chemosphere.
   - Maruziyet: maternal + çocuk 3 ve 7 yaş spot BPA (anne-çocuk 430 çift, Doğu Çin prospektif).
   - İzlem: 7 yaşa kadar.
   - Sonlanım: prenatal BPA → 7 yaş WC +0.508 cm (0.067,0.950); santral obezite OR T2 2.51 (1.15,5.50), T3 2.58 (1.19,5.63), trend p=0.022; kız stratumunda belirgin. Retraction: yok.

7. SEPAGES 2024 — PMID 38728218, DOI 10.1289/ehp13644, PMC11086749, Environ Health Perspect.
   - Maruziyet: gebelik 2./3. trimester (medyan 18/34 hf) + bebek 2 ve 12 ay haftalık havuzlanmış idrar; 4 fenol + 4 paraben + 7 ftalat + 1 non-ftalat.
   - İzlem: doğum–36 ay; Jenss-Bayley nonlineer-mixed ile 3 ve 36 ay büyüme tahmini.
   - Sonlanım: tekrarlı-ölçüm tasarımıyla fenol × 36 aya kadar antropometri; tek-spot tavanını aşan tek tasarım (havuzlanmış). Retraction: yok, OA.

8. Sheyang Mini Birth Cohort 2026 — PMID 42269748, DOI 10.1016/j.envpol.2026.128568, Environ Pollut.
   - Maruziyet: gebelik + 1,3,8,10 yaş idrar; 3 fenol (BPA, triklosan, BP-3) + 4 metal (Pb,Cd,As,Cr).
   - İzlem: 509 çift, 10 yıllık; latent-trajektori ile BMI z (stabil-düşük %90.4, geç-yükselen %9.6).
   - Sonlanım: BPA ana-etkisi yok; 8 yaş Cr toplamda OR 3.35 (1.38,8.12), erkek OR 6.41 (FDR q<0.05); prenatal As erkeklerde pozitif sinyal. BPA-null karışım bağlamı. Retraction: yok.

9. Wuhan ikiz kohortu 2025 — PMID 41038068, DOI 10.1016/j.ijheh.2025.114678, IJHEH.
   - Maruziyet: trimester-spesifik BPA/BPF/BPS (1./2./3. trimester) + 1. ay anne-sütü metabolitleri.
   - İzlem: 1,3,6,9,12 ay büyüme + ZBMI trajektori (GLM/logistik/GEE + mediasyon).
   - Sonlanım: 1. trimester BPA (BPA_1) → 369 süt metaboliti (gliko/lipid yolakları) + bebek büyüme/ZBMI pozitif; süt-metabolit aracılığı. Retraction: yok.

10. Shanghai-Minhang 2026 — PMID 41679492, DOI 10.1016/j.envres.2026.124008, Environ Res.
    - Maruziyet: geç-gebelik tek-spot BPA/BPF/BPS (n=205).
    - İzlem: plasenta DNAm (SLC16A2, SLCO1C1, TTR, DIO3, TRH, bisülfit-amplikon) → infant deri-kıvrımı.
    - Sonlanım: BPA/BPF/BPS → SLC16A2 metilasyonu artışı → deri-kıvrımı artışı (aracılık %10+). Mekanistik prospektif zincir, tek-spot tavanlı. Retraction: yok.

11. Prospektif 0–3 ay BAZ 2026 — PMID 42103002, DOI 10.1016/j.envpol.2026.128292, Environ Pollut.
    - Maruziyet: geç-gebelik maternal idrar BPA (n=997).
    - İzlem: 0–3 ay (1 ve 3 ay izlem); GBTM ile düşük/orta/yüksek BAZ trajektori + mixed-linear.
    - Sonlanım: toplamda BAZ-trajektori ile ilişki yok, ortalama BAZ negatif; alt-grup: düşük-gelirde düşük-büyüme riski artışı, vajinal doğumda yüksek-büyüme riski artışı (BPA × doğum-şekli interaksiyonu). Retraction: yok.

12. Lee (EDC kohortu) 2024 — PMID 38467088, DOI 10.1016/j.envint.2024.108564, Environ Int.
    - Maruziyet: 6 ve 8 yaş idrar BPA (log) + BPS (saptanmayan/alt-üst) + BPF (saptandı/saptanmadı).
    - İzlem: 561 çocuk (6y n=482, 8y n=516), Seul 2015–2019.
    - Sonlanım: BPS-üst-yarım → BMI z +0.160 (p=0.044), yağ-kütlesi +0.104, adiponektin/leptin oranı düşük; BPA tutarsız (yalnız 6 yaş kesitsel +BMI z p=0.016). BPF/BPS ikame-sinyali. Retraction: yok.

13. BPA-kardiyometabolik longitudinal 2024 — PMID 38909471, DOI 10.1016/j.jhazmat.2024.135000, J Hazard Mater.
    - Maruziyet: BPA longitudinal yaklaşım (core kaydı; detay tam-metin dışı).
    - İzlem/sonlanım: kardiyometabolik sonlanımlar; bu kayıtta üçlü tam çıkarılamadı, prospektif havuzda düşük ağırlık. Retraction: yok.

14. Mid-childhood BPA/BPS → adolescent obezite 2022 — PMID 35169665, DOI 10.1097/ee9.0000000000000187, PMC8835638, Environ Epidemiol.
    - Maruziyet: mid-childhood BPA + BPS spot.
    - İzlem: mid-childhood → adolescent obezite.
    - Sonlanım: mid-childhood maruziyet × adolescent adipozite (core düzeyde prospektif). Retraction: yok, OA.

AYRI SATIR — KESİTSEL (prospektif DEĞİL):
- Trasande vd. 2012 — PMID 22990270, DOI 10.1001/2012.jama.11461, JAMA 308(11):1113–1121.
  - Tasarım: NHANES 2003–2008 kesitsel, n=2838, 6–19 yaş, tek-spot idrar BPA kuartilleri × obezite prevalansı/BMI z.
  - Bulgu: Q2 %20.1, Q3 %19.0, Q4 %22.3 vs Q1 %10.3; Q3 ~2 kat, Q4 OR ~2.6; beyazlarda anlamlı, siyah/Hispanik değil; diğer fenollerde yok.
  - Not: Yazarlar ters-nedenselliği dışlayamaz (obez çocukta daha fazla BPA'lı gıda alımı veya yağ-deposu). Brent mektubu PMID 23299594 + yanıt PMID 23299595; geri çekme yok. VA-183 prospektif havuzuna sayılmaz.

IKEDA / PRENATAL-BPA KOHORT BAĞLAMI:
- Hokkaido Study (Kishi/Ikeda-Araki) life-course prospektif kohort: PMID 40222897 (derleme, Proc Jpn Acad Ser B 2025) — prenatal dioksin/OCP/PFAS/plastifiyan/BPA ölçümlü, 20 yaşa kadar izlem; düşük dozda koruyucu/null sinyaller dahil, maruziyet-zamanlaması vurgusu.
- Ergen maruziyet belirleyicileri: PMID 42660479 (Hokkaido, n=420, 9–12 yaş) — mikrodalgada plastik ısıtma × BPS, PVC zemin/koku ürünleri; maruziyet kaynağı bağlamı, adipozite sonlanımı yok.
- Not: "Ikeda" tek-PMID'lik BPA-obezite etkisi olarak okunamaz; Hokkaido prenatal-BPA düşük-konsantrasyon/null örüntüsü olarak bağlanır.

## VERİDEN ÇIKARDIĞIMIZ
- Yön tutarsız: prenatal BPA kimi kohortta erkek-pozitif/kız-negatif (Lim 2026; RHEA; CHAMACOS kız-negatif), kimi kohortta kız-santral-obezite (Guo 2020), kimi kohortta null + eğim-hızlanması (HOME).
- En sağlam prospektif sinyal biçimi BMI düzeyi değil, trajektori/eğim ve yağ-dağılımıdır (HOME eğim, Sheyang geç-yükselen, Wuhan ZBMI-trajektori, CCCEH FMI/WC).
- İkame-bisfenoller (BPS/BPF) adipozite + A/L-oranı sinyalinde BPA'dan daha tutarlı görünüyor (Lee 2024), ancak ölçüm-sınıflaması kaba (saptandı/saptanmadı).
- Mekanistik zincir (Minhang metilasyon-aracılığı, Wuhan süt-metabolit-aracılığı) prospektif-zamanlıdır ama tek-spot maruziyet + küçük n ile tavanlıdır.
- Eşzamanlı BPA-adipozite pozitiflikleri (CHAMACOS 9 yaş, Lee 6 yaş kesiti, Trasande) KESİTSEL hanesine yazılır; prospektif kanıt sayılmaz.

## YAZAR İDDİASI
- Lim: prenatal BPA cinsel-dimorfik, erkeklerde artırıcı/kızlarda azaltıcı; gebelikte BPA azaltım politikası önerisi.
- Braun/Harley/Hoepner: prenatal BPA obeziteyi artırmaz veya kızda azaltır; ancak erken-çocukluk BPA büyüme-hızlanması/FMI/WC artışı ile uyumlu; yaygınlık kaygısı.
- Guo/Vafeiadi: prenatal/erken-çocukluk BPA santral adipoziteyi artırır.
- SEPAGES/Sheyang/Wuhan/Minhang: tekrarlı/karışım/trajektori/mediasyon tasarımlarıyla erken-pencere + epigenetik/süt-metabolit aracılığı iddiası.
- Lee: BPA ikamelerinin (BPS/BPF) adipozite/adipokin bozucu etkisi iddiası.
- Trasande: kesitsel ilişki; nedensellik iddiası yok, ters-nedensellik açık bırakılmış.

## ZAYIFLIKLAR
- TEK-SPOT-TAVANI: Lim, RHEA, Guo, Minhang, 0–3 ay kohortu tek spot idrara dayanır; BPA yarı-ömrü saatler düzeyinde, sınıf-içi korelasyon düşük; maruziyet yanlış-sınıflaması etkiyi hem sönümler hem yön-değiştirir. SEPAGES havuzlanmış tasarım hariç tavan kalkmaz.
- KESİTSEL BULAŞMA: 9 yaş/6 yaş eşzamanlı pozitiflikler diyetsel ters-nedensellik (gazoz/konserve) ve idrar-seyreltme düzeltmesine duyarlı; kreatinin-normalizasyonu kalkınca HOME etkileri zayıflıyor.
- Cinsiyet-etkileşimi çoklu-test yükü: alt-grup p'ler FDR'sız (Sheyang Cr hariç), örneklem küçük (Minhang n=205), tutarlılık düşük.
- Karışım-karıştırıcılar: fenol+metal+ftalat+paraben birlikte; tek-kimyasal β'lar karışım içinde kararsız (BKMR/WQS duyarlı).
- Yayın-dili: 2026 kayıtları (Lim, Sheyang, Minhang, 0–3 ay) çok yeni, bağımsız tekrar yok; HOME/CHAMACOS/CCCEH daha eski ama düşük-doz dönemi farklı.
- Geri çekme: bu kayıttaki PMID'lerin hiçbirinde Europe PMC'de geri çekme bayrağı yok (2026-11-04 kontrolü); Trasande için yalnızca editoryal mektup + yanıt var, geri çekme değil.

## BAĞLANTILAR
- VA-170 PFAS-prospektif-bağ, VA-182 ftalat-prospektif-bağ, VA-173 POP-prospektif-bağ ile yan-yana okunmalı (karışım-kohortlarında birlikte modelleniyorlar).
- VA-179 doğum-u-eğrisi ve VA-192 WIC/bebek-adipozite ile prenatal-büyüme penceresi üzerinden bağlanır.
- Sonraki adım bu kayıtta yok (tek-görev sınırı); sentez/ledger'a dokunulmadı.
