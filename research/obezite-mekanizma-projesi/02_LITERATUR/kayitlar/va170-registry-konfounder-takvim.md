# VA-170 Registry / Panel + Konfounder / Takvim — Tek Tarama Kaydı

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-170 registry
- Arama-dizesi: (PFAS OR PFOA OR PFOS) AND (weight OR BMI OR obesity)
- Kollar: KOL-1 Registry/panel + KOL-2 Konfounder/takvim
- Dil: Türkçe. Statü: TASLAK + K12f (erişim-kısıtlı noktalar işaretli)

## SINIFLANDIRMA
- Tür: registry + panel + konfounder/takvim taraması
- Kapsam: ClinicalTrials.gov + CDC NHANES dokümantasyonu + web
- K1: nedensellik iddiası yok; kayıt/panel/takvim doğrulaması
- K8: PMID/registry-no doğrulaması + geri çekme taraması yapıldı
- Tavanlar: her satırda geçerli; uzun anlatı yok

## TASARIM (iki-kol)
- KOL-1: ClinicalTrials.gov sorgusu + NHANES PFAS panel dönemleri
- KOL-2: yarı-ömür + ikame + eş-maruziyet + faz-out takvimi
- Doğrulama: PMID/registry-no + geri çekme notu araması
- Eksik: TASLAK + K12f ile işaretlenir

## VERİ

### Tablo A — KOL-1 Registry / NHANES-panel
| # | Kaynak | Bulgu | No/DOI | Durum |
|---|--------|-------|--------|-------|
| A1 | POUNDS Lost | PFAS-bazal vs kilo-regain+RMR | PMID:29438414 / NCT00072995 | doğrulandı |
| A2 | POUNDS Lost tam-metin | n=621, 2-yıl, kadınlarda regain | PMCID:PMC5810983 | doğrulandı |
| A3 | Emory PFAS Trial | kolestiramin ile PFAS-yükü | NCT07836023 / 2026-09-23 | doğrulandı |
| A4 | DPP/DPPOS adiposite | PFAS vs kilo/kalça-çevresi | PMID:TASLAK+K12f | TASLAK |
| A5 | PF-ilaç kayıtları | PF-08653945/PF-07976016 obezite-ilaç | NCT07575932/NCT06717425 | dışlandı |
| A6 | NHANES 1999-2000 | serum 11-analit paneli | SSPFC_A dokümanı | doğrulandı |
| A7 | NHANES 2013-2014 | serum+idrar, 14+17 analit | PFAS_H/SSPFAS_H/SSPFSU_H | doğrulandı |
| A8 | NHANES 2017-2018 | ~17 analit, LOD 0.1 ng/mL | PFAS_J / PFAS-J-MET-508 | doğrulandı |
| A9 | NHANES 2017-Mar2020 | aynı çekirdek panel | P_PFAS dokümanı | doğrulandı |
| A10 | Geri çekme | A1-A3 için retraction yok | 2026-11-04 taraması | doğrulandı |

Not-A5: PF-ön-ekli ilaçlar PFAS-değil; yanlış-pozitif sayılmaz.
Not-A4: DPP tam-PMID erişilemedi; TASLAK + K12f.
Not-sayı: dinamik sorgu toplam-sayı erişilemedi; TASLAK + K12f.

NHANES-analit özeti:
- 1999-2000: PFOSA/Me/Et-FOSAA/PFHxS/PFOS/PFOA/PFHxA/PFNA/PFDA/PFUnDA/PFDoA.
- 2013-2014: n-PFOA/Sb-PFOA/n-PFOS/Sm-PFOS + PFHxS/PFNA/PFDA/PFUnDA/PFDoA + idrarda GenX/ADONA/9Cl-PF.
- 2017-2018: FOSA/MeFOSAA/EtFOSAA/PFHxS/PFHpS/n-PFOS/Sm-PFOS/PFHxA/PFHpA/n-PFOA/Sb-PFOA/PFNA/PFDA/PFUnDA/GenX/ADONA/9Cl-PF.

### Tablo B — KOL-2 Konfounder / Takvim
| # | Başlık | Bulgu | Kaynak | Durum |
|---|--------|-------|--------|-------|
| B1 | PFOA yarı-ömür | 2.1-10.1 yıl | ATSDR ToxGuide/Profile | doğrulandı |
| B2 | PFOS yarı-ömür | 3.3-27 yıl | ATSDR ToxGuide/Profile | doğrulandı |
| B3 | PFHxS yarı-ömür | 4.7-35 yıl | ATSDR ToxGuide/Profile | doğrulandı |
| B4 | Kısa-zincir | PFBS ~27 gün / PFBA 72-81 saat | ATSDR + NCBI Kitap | doğrulandı |
| B5 | İçme-suyu kohortu | PFOA 2.7 / PFOS 3.4 / PFHxS 5.3 yıl | Li-2018 OEM | doğrulandı |
| B6 | İkame | GenX/ADONA/F53B kısa-zincir ikamesi | CDC/Kato-2018 + review | doğrulandı |
| B7 | GenX-CAS | HFPO-DA 13252-13-6 / ADONA 919005-14-4 | EPA-analit-listesi | doğrulandı |
| B8 | Diyet/kap | fast-food/balık/paket/kap/toz/su | JAMA/DPP + ATSDR | doğrulandı |
| B9 | Meslek | florokimya-işçisi yüksek-maruziyet | Olsen-2007/Russell-2015 | doğrulandı |
| B10 | Obezite-ikilem | pre=konfounder/post=mediatör | PMCID:PMC7766757 | doğrulandı |
| B11 | PFOA-faz-out | 8-firma, 2010 %95-azaltma, 2015-eliminasyon | EPA-Stewardship-factsheet | doğrulandı |
| B12 | Stockholm-PFOA | Ek-A SC-9/12, 2019-COP9 | UNEP/InforMEA SC-9/12 | doğrulandı |
| B13 | PFOS-kayıt | imalat-son-bildirim 2002, kısıtlı-kullanım | EPA-CDR-notu | doğrulandı |

## VERİDEN ÇIKARDIĞIMIZ
- Registry-var: NCT00072995 + NCT07836023 ilgili; PF-ilaçlar ilgisiz.
- NHANES-paneli 1999-2020 süreklilik gösterir; ikameler 2013 sonrası eklenir.
- Uzun-zincir yıllarca kalır; kısa-zincir gün-hafta düzeyinde atılır.
- PFOA-2015-faz-out + Stockholm-2019 dönüm-noktasıdır.
- Diyet/kap/su/meslek eş-maruziyeti karıştırır; obezite zamanlaması kritiktir.

## YAZAR İDDİASI
- Liu-2018: yüksek-PFAS daha-fazla kilo-regain, özellikle kadınlarda; RMR-baskılanması.
- Cardenas/DPP: yaşam-tarzı-müdahalesi PFAS-kilo-etkisini hafifletir (TASLAK+K12f).
- Emory-NCT07836023: kolestiramin PFAS-atılımını hızlandırabilir (hipotez/test-aşamasında).
- Bu-kayıt: yazar-iddiasını doğrulamaz; yalnızca kaydı listeler.

## ZAYIFLIKLAR
- Dinamik ClinicalTrials.gov toplam-sayı doğrulanamadı; TASLAK + K12f.
- DPP-PMID tam-doğrulanamadı; TASLAK + K12f.
- Kısa-zincir serumda seyrek; idrar-matrisi daha-uygun olabilir.
- Obezite-pre/post ayrımı tek-ölçümde yapılamaz.
- Takvim-etkisi kohort-dönemine göre değişir; dönem-kayması riski.

## BAĞLANTILAR
- PMID:29438414 / PMCID:PMC5810983 / NCT00072995
- NCT07836023 (Emory, 2026-09-23, n=300)
- PMID:35097227 (GenX-gestasyon-fare)
- PMCID:PMC7766757 (konfounder-mediyatör-ikilemi)
- CDC: SSPFC_A / PFAS_H / SSPFAS_H / SSPFSU_H / PFAS_J / P_PFAS
- EPA: 2010/2015-PFOA-Stewardship-factsheet
- UNEP: SC-9/12 PFOA-Ek-A 2019-04-28
- ATSDR: ToxProfile-200 / ToxGuide-200
