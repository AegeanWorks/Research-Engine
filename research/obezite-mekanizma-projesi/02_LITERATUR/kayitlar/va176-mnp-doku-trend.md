# VA-176 MNP DOKU-TRENDİ — TEK ARAMA-DİZESİ KAYDI

## KÜNYE
- **Kayıt:** `va176-mnp-doku-trend.md`
- **Tarih / tur:** 2026-11-04 / VA-176 trend (tek arama-dizesi görevi)
- **Kapsam:** MNP doku-trendi + eklemli-seri varlığı taraması; defter/ledger/Z-skoru/senteze dokunulmadı
- **Atanmış sorgu (verbatim):** `TITLE_ABS:(microplastic OR nanoplastic OR "micro-plastic" OR MNP) AND TITLE_ABS:(trend OR "time series" OR serum OR blood OR placenta OR stool) AND TITLE_ABS:(human OR cohort OR NHANES OR biomonitoring)`
- **Kaynak:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), `resultType=lite/core`, 2026-11-04 + web (tamamlayıcı başlık/özet taraması)
- **Dönen / isabit:** **532** (tam dize, `hitCount=532`, `pageSize=1`, `resultType=lite`); daraltılmış varyantlar: `TITLE_ABS:microplastic AND TITLE_ABS:trend AND TITLE_ABS:human` → 60; `TITLE_ABS:(microplastic OR nanoplastic) AND TITLE_ABS:(biomonitoring OR blood OR placenta OR stool) AND TITLE_ABS:(human OR cohort)` → 285
- **Tam metne erişildi mi:** evet — ana aday PMC açık erişimden okundu (PMCID PMC13487393, HTML); REST `core` kaydı + özet doğrulandı
- **Supplement okundu mu:** hayır (Extended Analytical Methods / Supplementary Fig. S1 açılmadı)
- **Kaydeden:** VA-176 trend taraması

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/kayıt; bu dosya etki tahmini üretmez; trend sayıları alıntıdır)
- **E kodu:** E4 (insan-akciğerinde ≥2-noktalı MNP serisi VAR, ancak aynı-popülasyonda MNP×adipozite joint-modeli YOK)
- **İlgili katman(lar):** L2 (maruziyet-trendi / doku biyomonitoring)
- **İlgili hipotez kartı/kartları:** H-kartı omurgası **YENİDEN OKUNMADI** (omurga kilitli; zincir varırsa mevcut iddia-no'ya bağlanır, bu turda ikinci iddia yazılmadı)
- **Rakip model bağlantısı:** yok (maruziyet-trend kaydı; model testi değil)
- **K1:** Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi

## TASARIM
- **Model sistemi:** Literatür taraması; MNP doku-trendi (matriks + analitik-yöntem + LOD + örtüşme-penceresi dörtlüsünü Fig/Tab düzeyinde taşıyan EKLEMLİ aday) arandı.
- **n:** Tarama n = 532 başlık/özet (tam dize); Fig/Tab düzeyine inen trend adayı = 1 (A1, aşağıda); yakın-ayrı adaylar = 3 (B1–B3, eklemli sayılmaz).
- **Süre / dönem:** Sorguda tarih filtresi yok; aday dönemi 1991 → 2024 (33 yıl arayla iki kesit, gerçek tekrarlı kohort serisi değil).
- **Maruziyet / müdahale:** yok (gözlemsel tarama).
- **Kontrol grubu:** yok.
- **Randomizasyon / körleme:** uygulanamaz (A1: otopsi serileri; CD68/kollajen skorlamasında patolog LDIR sonucuna kör).
- **Birincil sonlanım (önceden belirlenmiş):** Matriks + yöntem + LOD + örtüşme-penceresi dörtlüsünü taşıyan EKLEMLİ MNP doku-trendi var mı? (Fig/Tab düzeyi)
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması; adayda PMID `EXT_ID` doğrulama + `PUB_TYPE:"Retraction"` taraması; Fig/Tab dörtlü kontrolü; **EKLEMLİ≠AYRI KURALI** + **KONTAMİNASYON-TAVANI** (LOD-altı/kör-kontrolsüz sayılar kanıt-değil) uygulandı.
- **Kayıt no / protokol uyumu:** VA-176; H-kartı omurgası yeniden okunmadı.
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan trendlerin yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu (§VERİ son satır).

## VERİ
| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **532 isabet** | Europe PMC REST, 2026-11-04, `resultType=lite`, `pageSize=1` |
| Daraltılmış varyant (trend/human) | 60 isabet | aynı gün, `resultType=lite` |
| Daraltılmış varyant (biomonitoring/blood/placenta/stool/human/cohort) | 285 isabet | aynı gün, `resultType=lite` |
| Fig/Tab düzeyine inen doku-trend adayı | **1 (A1)** | aşağıda |
| Aynı-popülasyonda MNP×adipozite joint-model adayı | **0 (bulunamadı)** | ayrı-satır, eklemli≠ayrı kuralı |

**A1 — Akciğer iki-nokta karşılaştırması (birincil aday, EKLEMLİ-HÜKMÜ: HAYIR — dörtlü eksik, aşağıda):**
- **Künye:** Marfella R ve ark., Lancet Reg Health Eur. 2026 Oct;69:101804. **PMID 42620939**, PMCID PMC13487393, DOI 10.1016/j.lanepe.2026.101804. Preprint sürümü: Preprints.org 2026-02-12, DOI 10.20944/preprints202602.0868.v1 (PPR1154717).
- **Doğrulama:** Europe PMC REST `EXT_ID:42620939` → `hitCount=1`, `inEPMC=Y`, `inPMC=Y`, `isOpenAccess=Y`, `pubType=research-article/Journal Article`, statü `epublish`; `EXT_ID:42620939 AND PUB_TYPE:"Retraction"` → `hitCount=0` (geri-çekme yok).
- **Tasarım/n/dönem:** Aynı üçüncü-basamak merkezde otopsi; 1991 Oca–Ara (n=42) vs 2024 Oca–Eyl (n=57); parafine-gömülü akciğer, posterior-bazal alt-lob segmenti; standart protokol, 48 saat içinde otopsi, pulmoner ölüm-dışı; Table 1'de yaş/cinsiyet/sigara/mesleki-risk/ölüm-nedeni/mevsimi dengeli. Örtüşme-penceresi: aynı merkez + aynı lob-segment + aynı iş-akışı (iki kesit, arada seri YOK).
- **Matriks:** ~1,0 g deparafinize doku (LDIR) + ayrıca ~0,5 g (Py-GC/MS); Fig. 1A akış şeması.
- **Yöntem:** Birincil LDIR (Agilent 8700, 10–500 µm, HQI ≥0,80, Au-kaplı PET filtre 0,8 µm, KOH+H2O2 digestiyon); destekleyici Py-GC/MS (çift-atış, 600 °C, 11 polimer: PE/PP/PS/ABS/SBR/PMMA/PC/PVC/PET/PA) rastgele alt-örneklemde n=20 (10+10); eksploratuvar SEM/EDX. Fig. 1B–F + Table 1.
- **LOD / kontaminasyon (KONTAMİNASYON-TAVANI kontrolü):** Her batçta (i) prosedürel blank (dokunsuz parafin-kesit, tam iş-akışı) + (ii) laboratuvar/ambiyan blank (açık bırakılmış ön-temizli filtre); LDIR koşullarında eşik-üstü MP YOK; seans-başı enstrümantal arka-plan kontrolü temiz. Py-GC/MS'te enstrümantal blank (kuvars-yünlü kroze) + sistem-temizlik koşusu + prosedürel blank (reajan + kullanılmamış GF/F filtre). **Sayısal LOD/LOQ (parçacık/g veya µg/g eşik-tablosu) makale gövde/özette RAPORLANMADI** → dörtlünün LOD ayağı eksik.
- **K8 (mutlak + baz + dönem + n + yöntem/LOD):** LDIR prevalans 1991'de **8/42 (%19)** → 2024'te **44/57 (%77)**, Fisher p<0,001 (Fig. 1C). Pozitiflerde yük medyan (Q1–Q3): **12,9 (11,3–13,7) → 19,9 (15,5–28,2) parçacık/g doku**, Mann-Whitney p<0,001; iki-parçalı hurdle model (lojistik + Gamma-GLM, 10.000 bootstrap) ile doğrulandı (Fig. 1D). Çap medyan: **56,2 (44,9–73,4) → 22,4 (15,4–37,9) µm** (Fig. 1F). Polimer (pozitiflerde birey-başı relatif %, ort±SD): 1991 PE **%51,7±2** baskın → 2024 heterojen: PET **%28,4±3,1**, PVC **%14,3±2,4**, PS **%14,2±2,6** (Fig. 1E). Py-GC/MS prevalans + relatif-dağılımı benzer buldu; SEM 2024'te S-zengin partikül varlığına işaret etti (eksploratuvar). MP-pozitif akciğerlerde CD68 + kollajen-I, seriden bağımsız daha yüksek (patolog yarı-kantitatif 0–3 + görüntü-analiz %pozitivite).
- **Erişim:** PMC açık HTML'den doğrudan alındı; supplement okunmadı (LOD sayısal değeri supplementte de aranmadı — bu kayıtta eksik sayıldı).

**B1–B3 — Ayrı adaylar (EKLEMLİ sayılmaz, sorgu-iz):**
- **B1:** Weingrill RB ve ark., Environ Int. 2023 Oct;180:108220. **PMID 37741006**, PMCID PMC10593309. Hawai'i plasenta temporal birikim (15-yıllık pencere, Raman spektroskopi + AFM); özet-düzey artış + boyut/kompozisyon değişimi. LOD sayısal + örtüşen adipozite-penceresi Fig/Tab düzeyinde çıkarılmadı → AYRI.
- **B2:** Nihart JL ve ark. beyin/karaciğer 2016 vs 2024 Py-GC/MS serisi (Nat Med 2025; Author correction 2025;31:1367, DOI 10.1038/s41591-025-03675-x); A1'in Evidence-before-this-study + ref-16'sında metodolojik-tartışmalı olarak anılır → bu kayıtta Fig/Tab'a inilmedi, AYRI + tartışmalı.
- **B3:** Xu H ve ark., J Hazard Mater. 2026 Jan 15;502:141054. **PMID 41499874** (PRISMA, 70 insan-örnek çalışması 2019–2025, 0,2–342,55 öğe/g standardize aralık); Tu P ve ark., Environ Sci Technol. 2026;60:1040–1050. **PMID 41469546** (kan+dışkı ML, kesitsel); Zielli SO ve ark. 2026 sistematik derleme (Raman/FTIR heterojenliği). Üçü de trend-serisi DEĞİL (sentez/kesitsel) → AYRI.

**EKLEMLİ-satır (ayrı tutulur):**
- Matriks + yöntem + **sayısal LOD** + örtüşme-penceresi dörtlüsünü Fig/Tab düzeyinde taşıyan + aynı-popülasyonda MNP×adipozite joint-modeli: **bu taramada 0 (bulunamadı)**. A1'in B1/B2/B3 ile yan-yana-konması eklemli sayılmaz. A1 tek başına da LOD-ayak eksikliği + iki-nokta kesitsel tasarım (ara-seri yok) nedeniyle EKLEMLİ değil.

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Atanmış dize 532 dönüyor; Fig/Tab dörtlüsüne en yakın **doku-trendi VAR-ama-eksik**: A1 (1991 n=42 → 2024 n=57, aynı merkez/segment; prevalans %19→%77; yük 12,9→19,9 parçacık/g; çap 56,2→22,4 µm; PE-baskın→PET/PVC/PS heterojenliği; blank-kontrollü LDIR + Py-GC/MS destekli). Kontaminasyon-kontrolü geçti (blanklar temiz), ancak sayısal LOD yok.
- **Ne göstermiyor:** Dörtlü tamamlanmadığı (LOD sayısal yok + gerçek zaman-serisi yok, 33-yıl-aralıklı iki kesit) ve aynı-popülasyonda MNP×adipozite joint-modeli olmadığı için **EKLEMLİ seri YOK**; trend varlığı doz-etkisi veya obezite-bağı demek değildir.
- **Nedensellik etiketi (K6):** Doku-trendi için `tanımlayıcı-seri`; adipozite etkisi için `hüküm yok` (joint-analiz yokluğunda K6 işletilemez).
- **Ters nedensellik (K7):** A1'de uygulanabilir veri yok; MP-pozitiflerde CD68/kollajen-I yüksekliği kesitsel-ilişkidir (depolanma/kalıntı-süre, sağkalım, otopsi-seçilimi ters-yönü dışlamaz) — yazarlar da hipotez-üretici yorumu yapar.
- **İnsana çeviri mesafesi:** Parafin-arşiv otopsi akciğeri ( KOH/H2O2 digestiyon + 10 µm-altı körlük + parafin-çözündürme artığı); yaşayan-birey biyomonitoringi (kan/serum/dışkı tekrarlı-ölçüm) DEĞİL; NHANES-tipi serum-trendi bu dizide Fig/Tab'a inemedi.

## YAZAR İDDİASI
- **A1 (Marfella 2026):** 33-yıl-araylah ilk akciğer karşılaştırması; 2024 akciğerlerinde MNP kontaminasyonu daha sık, daha çeşitli polimerli, daha küçük partiküllü; MP-pozitif örneklerde inflamasyon/fibrozis belirteçleri daha yüksek; yorum gözlemsel-kesitsel-geriye-dönük sınırında **hipotez-üretici** (Interpretation).
- **Veriyle uyumlu mu:** Yön (prevalans/yük artışı + çap küçülmesi + polimer-çeşitlenmesi + blank-temizliği) özet + PMC gövde düzeyinde uyumlu; LOD-sayısallığı ve supplement Fig/S1 detayı okunmadığı için EKLEMLİ-hüküm kurulmadı (KONTAMİNASYON-TAVANI gereği LOD-altı sayı kanıt sayılmadı — burada blanklar temiz olsa da eşik-tablosu yok).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik:** `TITLE_ABS` sorgusu tam-metinde geçen serileri kaçırır; Fig/Tab yalnızca A1'de kontrol edildi (B1–B3 özet-düzeyi); supplement okunmadı; 1991 vs 2024 parafin-arşiv farkı (depolanma-süre, fiksasyon-parti, çevresel-arka-plan kayması) kalıntı-karıştırıcıdır; LDIR 10 µm-altı kör (nano-körlük); tek merkez (Napoli), genellenemez.
- **İstatistik:** `hitCount=532` sorgu-anlık izdir, gün-içi değişebilir; A1'de 1991-pozitif n=8 ile polimer-% ortalamaları kırılgan; hurdle-model detayı supplementte (okunmadı).
- **Komorbidite/ters-yön:** CD68/kollajen-I farkı insidans demek değil; ölüm-nedeni dışı seçim + meslek/sigara kayıt-kısıtı (Tablo 1'de telefonla-tamamlama) açık.
- **Finansman / çıkar çatışması (K11):** taranmadı (tek arama kaydı).
- **Tekrarlanabilirlik (K10):** Sorgu-dizesi + tarih + `hitCount` + PMID `EXT_ID` doğrulamaları + `PUB_TYPE:"Retraction"` (=0) verildi; Europe PMC REST ile tekrarlanabilir.
- **Omurga kilidi:** H-kartı omurgası yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (tarama kaydı; trend alıntısı iddia üretmez; VA-176 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 42620939 (Marfella 2026, Fig. 1/Table 1 + supplement LOD/LOQ + hurdle-detayı doğrula); PMID 37741006 (Weingrill 2023, plasenta Raman LOD + 2006/2013/2021 Fig/Tab); Nihart düzeltme kaydı (Nat Med 2025;31:1367) + Tu 2026 PMID 41469546 (kan/dışkı kesitsel-karşılaştırma).
- **Açtığı veri açığı:** VA-176 falsifikatörüne not: doku-trendi VAR-ama-eksik (makas: prevalans %19→%77, yük 12,9→19,9 parçacık/g, çap ~56→22 µm, dönem 1991→2024, n=42/57, LDIR HQI≥0,80 + Py-GC/MS destekli, sayısal LOD YOK); matriks+yöntem+LOD+örtüşme dörtlülü **EKLEMLİ seri YOK** (ayrı-satır). H-omurgasına dokunulmadı.
