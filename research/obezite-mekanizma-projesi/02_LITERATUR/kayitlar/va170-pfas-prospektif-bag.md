# VA-170 PFAS × Prospektif-Adipozite Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-170 prospektif-bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:(PFAS OR PFOA OR PFOS) AND TITLE_ABS:("weight gain" OR "weight regain" OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal)`
- Hit: 179 (2026-11-04, `resultType=core`, `pageSize=25` ile ilk 25 dilimlendi)
- Doğrulama: PMID'ler Europe PMC REST `search?query=` ile tekil çekildi; `commentCorrectionList` tarandı — geri çekme (retraction) kaydı yok
- Kapsam: Yalnızca maruziyet-matrisi (plazma/serum PFAS) + adipozite-fenotipi + izlem üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı. Kesitsel ≠ prospektif.

## SINIFLANDIRMA
- Prospektif-bağ taraması (insidans / adipozite-trajektori). Kesitseller elendi: örn. Yun-2025 KoNEHS PMID 40341549 (cross-sectional NAFLD), Khoury-2025 PMID 41325715 (yaşlı-kesit), Hu-2026 PMID 41673862 (CHMS mixture-kesit).
- GERİ-ALIM satırı ayrıdır (insidans-kanıtı DEĞİL — tavan kuralı).

## TASARIM
- Kaynak: Europe PMC REST, yukarıdaki tek dize. T254 omurgası yeniden okuma sayıldı (kesitsel dahil etmeme).
- Dahil (prospektif kohort, üçlüyü taşıyan):
  1. Zhang-2023 Project Viva — PMID 38054701 — prenatal PFAS → 16-20y adipozite/beden-kompozisyonu
  2. Li-2025 Boston Birth Cohort — PMID 39705976 — erken-yaşam PFAS mixture → 2-18y BMI/overweight-obezite
  3. Ouidir-2025 — PMID 40350015 — fetal→erken-çocukluk büyüme (longitudinal)
  4. Beck-2025 Odense Child — PMID 40086573 — prenatal PFAS → 7y DXA-adipozite
  5. Nielsen-2026 Faroe — PMID 42002200 — prenatal+çocukluk PFAS → 9y yağ-dağılımı
  6. Gbemavo-2026 MIREC — PMID 41966243 — prenatal POP → çocukluk adipozitesi
  7. Lin-2026 — PMID 42442682 — adolesan→erişkin 10-yıllık MetS kohortu (adipozite-bileşeni)
- Ayrı-satır (geri-alım, insidans DEĞİL):
  A. Liu-2018 POUNDS-Lost — PMID 29438414 / PMCID PMC5810983 / DOI 10.1371/journal.pmed.1002502
  B. Grandjean-2023 weight-loss-relapse — PMID 37069729
  C. Baumert-2025 Teen-LABS — PMID 40808486 — bariatrik-sonrası regain (adolesan)
  D. Kinkade-2023 UPSIDE — PMID 37658449 — gestasyonel-kilo-alımı/postpartum-retansiyon (gebelik-penceresi)

## VERİ
- Liu-2018 POUNDS-Lost (DAHİL, geri-alım satırı): 2-yıllık RCT tabanlı prospektif izlem (Boston+Baton Rouge), n=621 overweight/obez 30-70y. Bazal plazma PFAS (PFOS, PFOA, PFNA, PFHxS, PFDA). Ağırlık: 0/6/12/18/24. ay; RMR + glukoz/lipid/tiroid/leptin: 0/6/24. ay. İlk 6 ay −6,4 kg kayıp; 6-24 ay +2,7 kg geri-alım.
- Fig/Tab düzeyi (PMC5810983): Tab 1 bazal PFAS-matrisi; Tab 2 tertil-regain ortalamaları; Fig 1 ağırlık-trajektorisi (kayıp/regain); Fig 2 RMR-değişimi (kayıp-dönemi düşüş + regain-dönemi artış farkı).
- Tertil-regain (kadın, en-yüksek vs en-düşük, multivaryat-adj): PFOS 4,0 (0,8) vs 2,1 (0,9) kg Ptrend=0,01; PFOA 4,3 (0,9) vs 2,2 (0,8) Ptrend=0,007; PFNA 4,7 (0,9) vs 2,5 (0,9) Ptrend=0,006; PFHxS 4,9 (0,9) vs 2,7 (0,8) Ptrend=0,009; PFDA 4,2 (0,8) vs 2,5 (0,9) Ptrend=0,03. Tiroid/6-ay-kilo-değişimi adj sonrası benzer.
- Diğer prospektifler (özet-matris): prenatal/erken-yaşam PFAS → çocukluk-ergen BMI/DXA/yağ-dağılımı izlemleri (yukarıdaki 1-7). Bu kayıtta effect-size dökümü yok; üçlüyü taşıdıkları Europe PMC başlık/özet + kohort-adı düzeyinde doğrulandı.
- Europe PMC doğrulama: Liu PMID 29438414 `MED` + `inEPMC=Y/inPMC=Y`, `commentCorrectionList` yok (geri çekme yok; önceki yanlış PMID 29466592 DIETFITS'tir, bu kayıtla karıştırılmamalı). Yukarıdaki 1-7 PMID'leri ilk-25 `resultList` içinde döndü (`pmid` alanı dolu); retraction bayrağı yok.

## VERİDEN ÇIKARDIĞIMIZ
- Prospektif-insidans sinyali zayıf-dağınık: prenatal/erken-yaşam penceresi + çocukluk BMI/DXA izlemleri var, ancak etki-yönü/büyüklüğü bu tek-dize taramasından çıkarılamaz; tam-metin Tab/Fig çekimi gerekir.
- Tekrarlanabilir nicel sinyal yalnızca geri-alım satırında (Liu-2018 kadın-regain + RMR-yavaşlaması). Bu, insidans-kanıtı olarak SAYILMAZ — ayrı tutuldu.
- Teen-LABS (postoperatif regain) ve UPSIDE (gestasyonel-alım) de insidans-değil; VA-170 prospektif-bağ hanesine yazılmaz.

## YAZAR İDDİASI
- Liu-2018: "Yüksek bazal PFAS → daha fazla kilo-geri-alımı (öz. kadın), olası mekanizma RMR-regresyonunun yavaşlaması; çevresel-kimyasalların obezite-salgınına katkısı dikkate değer." (RCT-tabanlı prospektif gözlem; nedensellik iddiası yok.)
- Kohort yazarları (1-7): prenatal/erken PFAS-adipozite ilişkisi raporluyor; bu kayıt yazar-iddiasını skorlamaz, yalnızca üçlüyü doğrular.

## ZAYIFLIKLAR
- Tek-dize + ilk-25 dilim: 179 isabetin tamamı Fig/Tab düzeyinde taranmadı; tam-tarama yok.
- Liu-2018 kısıtı (yazar-beyanı): sosyoekonomik/psikososyal kalıntı-karıştırma; randomizasyon-öncesi PFAS-bulaşlı/enerji-yoğun besine dönüş olasılığı.
- Cinsiyet-etkileşimi (kadın-baskın regain) + RMR aracılığı mekanistik değil korelatif.
- Kesitsel-bulaşma riski: başlıkta `cohort/longitudinal` geçip yöntemi kesitsel olanlar elendi, ancak tam-metin teyidi yapılmadı.

## BAĞLANTILAR
- VA-170 prospektif-bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; ledger/Z-skor/senteze dokunulmadı.
- T254 omurga: kesitsel≠prospektif kuralı uygulandı.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dizeler + `EXT_ID:29438414` tekil-doğrulama).
