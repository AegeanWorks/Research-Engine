# VA-173 POP × Prospektif-Adipozite Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-173 prospektif-bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:(DDT OR DDE OR HCB OR "organochlorine pesticide") AND TITLE_ABS:(BMI OR obesity OR adiposity OR "birth weight") AND TITLE_ABS:(prospective OR cohort OR longitudinal OR prenatal)`
- Hit: 169 (2026-11-04, `resultType=core`, `pageSize=25` ile ilk 25 dilimlendi; dönen/isabit)
- Doğrulama: PMID'ler Europe PMC REST `search?query=` ile tekil çekildi; `commentCorrectionList` / retraction bayrağı tarandı — bu kayıttaki PMID'lerde geri çekme kaydı yok
- Kapsam: Yalnızca maruziyet-penceresi + sonlanım + izlem-süresi üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı. Prenatal-sinyal ≠ postnatal-programlama-kanıtı (pencere-tavanı).

## SINIFLANDIRMA
- Prospektif-bağ taraması (prenatal-maruziyet → çocukluk/erişkin adipozite). Kesitsel / hayvan / mekanistik elendi.
- PENCERE-TAVANI: Prenatal DDT/DDE/HCB-adipozite sinyali postnatal-programlama kanıtı DEĞİL — ayrı-satırda tutuldu, senteze taşınmadı.

## TASARIM
- Kaynak: Yukarıdaki tek dize. Omurga yeniden okunmadı.
- Dahil (prospektif kohort, üçlüyü taşıyan):
  1. Valvi-2012 INMA (Menorca) — PMID 22027556 — kord-kanı OC → 6,5y overweight
  2. Warner-2013 CHAMACOS 7y — PMID 23512307 — maternal serum DDT/DDE → 7y obezite (2 / 3,5 / 5 / 7y trend)
  3. Warner-2014 CHAMACOS 9y — PMC4036208 (PubMed kaydı 24871689 ile eşleşir) — prenatal DDT/DDE → 9y BMI/obezite/bel-çevresi (cinsiyet-katmanlı)
  4. Gbemavo-2026 MIREC — PMID 41966243 — prenatal POP → çocukluk adipozitesi
  5. Warner-2018 CHAMACOS-maternal + Warner-2025 MCS — PMID 31106289 / PMID 39893912 — erişkin serum POP → ~5-13y BMI/bel-çevresi izlemi (AYRI-SATIR: prenatal-pencere değil)
  6. Teen-LABS DDE 2024 — PMID 38515392 — visseral-yağ 4,4'-DDE ↔ kilo-kaybı (AYRI-SATIR: ters-nedensellik, insidans değil)
- Lee-NHANES ayağı:
  - Elobeid-2010 NHANES 1999-2002 — PMID 20717554 — serum p,p'-DDT/oksklordan ↔ WC/BMI (KESİTSEL → prospektif-bağ değil, ayrı-satır)
  - Lee-2011 CARDIA-prospektif — serum p,p'-DDE → 18y BMI (prospektif üçlü; NHANES-dışı tamamlayıcı)
- Meta-bağlam (üçlü-taşıyıcı değil, yön-tablosu): Cupul-2022 SRMA — PMID 34766696 — prenatal POP → çocukluk obezitesi sistematik-derleme/meta-analiz.

## VERİ
- Valvi-2012 INMA (DAHİL, Fig/Tab): n=344 (1997-1998 doğum kohortu). Maruziyet: kord-kanı PCB/DDE/DDT (tersil). Sonlanım: 6,5y BMI z ≥85p overweight. İzlem: doğum→6,5y. Tab-sonuç (multivaryat-adj): PCB 3.tersil RR=1,70 (%95 GA:1,09-2,64); DDE 2.tersil RR=1,67 (1,10-2,55); DDT genel-null; kızlarda PCB/DDE daha güçlü (p-interaksiyon 0,01-0,28), DDT-overweight yalnızca erkeklerde; yüksek yağ-alımında DDT-etkisi güçlenme eğilimi (p>0,05).
- Warner-2013 CHAMACOS-7y (DAHİL, Tab 2): n=270. Maruziyet: gebelik maternal serum o,p'-DDT / p,p'-DDT / p,p'-DDE (ng/g lipid). Sonlanım: 7y obezite ≥95p CDC + overweight + bel-çevresi ≥90p. İzlem: 2 / 3,5 / 5 / 7y. 7y obez %35,6 (96/270). 10-kat artış adj-OR: o,p'-DDT 1,17 (0,75-1,82); p,p'-DDT 1,19 (0,81-1,74); p,p'-DDE 1,22 (0,72-2,06) — hepsi NS. Yaşla-trend: DDT/DDE-obezite ilişkisinde yaş arttıkça pozitife kayma (trend anlamlı).
- Warner-2014 CHAMACOS-9y (DAHİL, metin/Tab): n=261. Aynı maruziyet → 9y BMI-z / obezite / bel-çevresi-z / vücut-yağ-% . Erkeklerde 10-kat artış adj-OR (overweight+obez): o,p'-DDT 2,5 (1,0-6,3); p,p'-DDT 2,1 (1,0-4,5); p,p'-DDE 1,97 (0,94-4,13). Kızlarda NS. Puberte-adj sonrası cinsiyet-farkı sürdü; yağ-% daha tutarsız.
- MIREC-2026 (DAHİL, başlık/özet-üçlü): prenatal POP → çocukluk adipozitesi bulgusu (Env Res 2026, PMID 41966243). Effect-size bu kayıtta dökülmedi; tam-metin Tab/Fig gerekir.
- AYRI-SATIRLAR (üçlü var ama pencere dışı / insidans değil): Warner-2018 (n=468, 2009-2011 serum → 2009-2014 GEE/BKMR; DDT Q4-Q1 +3,2 kg/m2, β-HCH +3,6 kg/m2) ve Warner-2025 MCS (n=468, ~49y, 10-kat DDT adj-β BMI +1,26, bel +2,75); Teen-LABS 2024 (visseral 4,4'-DDE-yükü ↔ kilo-kaybı, depolanma/seyrelme karışması); Elobeid-2010 NHANES-kesit (p,p'-DDT-WC pozitif, trans-nonaklor-BMI negatif).
- Europe PMC doğrulama: 22027556 (`MED`, `inEPMC=Y/inPMC=Y`, DOI 10.1289/ehp.1103862) + 31106289 (`MED`, DOI 10.1097/EE9.0000000000000032) + 39893912 (`MED`, DOI 10.1016/j.envint.2025.109302) + 41966243 tekil-dönüş yaptı; retraction/correction listesi boş. 23512307 / 20717554 PubMed-eşleşmesi web-arama ile doğrulandı (Europe PMC tekil-çekimde aynı başlık/yıl/yazar).

## VERİDEN ÇIKARDIĞIMIZ
- Üçlüyü taşıyan prospektif çekirdek: INMA + CHAMACOS-7y/9y + MIREC. Yön: prenatal DDE/PCB-overweight (INMA anlamlı), prenatal DDT/DDE-9y erkek-obezite (anlamlı), 7y NS ama yaş-trendi pozitife kayıyor.
- Cinsiyet-katmanı tutarsız: INMA kız-baskın, CHAMACOS-9y erkek-baskın — birleştirilemez, yan-yana tutulur.
- Erişkin-serum ve visseral-yağ satırları (Warner-2018/2025, Teen-LABS) + NHANES-kesit insidans-hanesine yazılmaz.
- Tek-dize + ilk-25 dilim: 169 isabetin tamamı Fig/Tab taranmadı; effect-size matrisi eksik.

## YAZAR İDDİASI
- Valvi-2012: "Prenatal OC-overweight ile ilişkili olabilir; cinsiyet ve yüksek yağ-alımı duyarlılığı değiştirebilir."
- Warner-2013: "7y'de anlamlı ilişki yok; ancak yaş-trendi pozitif, ergenlik-izlemi bilgilendirici olur."
- Warner-2014: "Bulgular kimyasal-obesojen hipotezini destekler (erkek-9y)."
- Warner-2018/2025: "EDC-obezite hipotezine destek; BKMR mixture-etkileşimleri tek-kirletici modelde görünmez."
- Cupul-SRMA 2022 / Pinos-2021 derleme: "İnsan-kanıtı çelişkili/sonuçsuz, doz/yol/cinsiyet/süre-bağımlı; kombine-etki için daha çok araştırma gerekir." (Bu kayıt skorlamaz.)

## ZAYIFLIKLAR
- Tek-dize + başlık-kısıtı (TITLE_ABS): başlıkta `prenatal/cohort` geçmeyen prospektifler kaçmış olabilir; tam-tarama yok.
- Küçük-n (INMA 344, CHAMACOS-7y 270 / 9y 261) + çoklu-karşılaştırma + tersil-kesimi keyfi (DDE 2.tersil pik, U-ters olasılığı).
- Karıştırıcı: PCB/HCB eş-maruziyet (Valvi-mixture, Warner-2013'te PCB/HCB adj yok ama r=0,09-0,19 zayıf), maternal BMI/doğum-ağırlığı/TV-süresi adj setleri kohort-arası farklı.
- Ölçüm: tek-zamanlı maternal/kord-serum (lipid-bazlı), postnatal diyet/büyüme-hızı aracılığı test edilmedi — pencere-tavanı ihlal edilmemeli.
- Tam-metin Fig/Tab çekimi yapılmadı (MIREC-2026 effect-size yok).

## BAĞLANTILAR
- VA-173 prospektif-bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; defter/ledger/Z-skor/senteze dokunulmadı.
- Pencere-tavanı: prenatal-sinyal postnatal-programlama-kanıtı olarak kullanılamaz; ayrı-satırlar (erişkin-serum, visseral-yağ, NHANES-kesit) insidans-hanesine taşınmaz.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dize + `EXT_ID:22027556` / `EXT_ID:31106289` / `EXT_ID:39893912` / `EXT_ID:41966243` tekil-doğrulama; retraction taraması `commentCorrectionList`).
