# VA-172 NNS × Kilo Prospektif-Bağ — Tek Arama Kaydı

## KÜNYE
- Tarih: 2026-11-04 / VA-172 prospektif
- Arama-dizesi: `TITLE_ABS:(sucralose OR aspartame OR saccharin OR "non-nutritive sweetener") AND TITLE_ABS:("weight gain" OR "weight loss" OR BMI OR obesity) AND TITLE_ABS:(randomized OR trial OR cohort OR prospective)`
- Kaynak: Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`, `resultType=core`, `pageSize=25`)
- İsabet: 93 kayıt; ilk 25 tarandı, kilo-üçlüsü (maruziyet-türü + izlem-süresi + sonlanım) taşıyan 4 kayıt Fig/Tab düzeyinde çıkarıldı
- PMID doğrulama: Europe PMC REST ile doğrulandı (inEPMC=Y: 40708781, 37443272, 41101507; inEPMC=N: 40668953 meta-analiz). Geri çekilme notu: taranan çekirdek kayıtlarda retraction işareti görülmedi.

## SINIFLANDIRMA
- Prospektif / RCT kilo-kanıtı: PMID:37443272 (CARDIA kohort), PMID:40708781 (RCT), PMID:40668953 (RCT meta-analizi)
- Kesitsel (prospektif DEĞİL, bağlam için): PMID:41101507 (SWEET, idrar biyobelirteci, kesitsel)
- GLİSEMİ≠KİLO (ayrı-satır, kilo-kanıtı sayılmaz): PMID:42477477 POUNDS lost — plazma eritritol düşüşü + insülin duyarlılığı/glukoz metabolizması iyileşmesi; sonlanım glisemik, kilo sonlanımı taşımıyor.

## TASARIM
- PMID:37443272 Steffen ve ark. 2023, Int J Obes (CARDIA): n=3088, başlangıç yaş 25.2, BKİ 24.5; diyet öyküsü başlangıç + 7. + 20. yıl; BT ile VAT/IMAT/SAT 25. yılda; obezite insidansı medyan 17.5 yıl izlem. Düzeltme: demografi, yaşam tarzı, toplam enerji, HEI-2015.
- PMID:40708781 Daher ve ark. 2025, Food Sci Nutr: RCT, n=20 sağlıklı, 6 hafta, izokalorik diyet + sağlıklı yaşam danışmanlığı; sukraloz 0.507 mg/kg (n=7) / stevia 0.375 mg/kg (n=6) / kontrol (n=7); antropometri başlangıç + 2 izlem.
- PMID:40668953 Wen ve ark. 2026, Nutr Rev: kilo-yönetim programları içinde NNS RCT'lerinin SRMA'sı; tarama Aralık 2023'e kadar MEDLINE/Web of Science/Ovid/Embase/Cochrane; MD (kilo/metabolik), SMD (açlık).
- PMID:41101507 Cai ve ark. 2025, J Nutr (SWEET): Lifelines'tan 8–17 yaş n=500, zamanlı gece idrarında UPLC-MS/MS ile LNCS/şeker; çok değişkenli lineer regresyon (yaş, cinsiyet, ekran süresi, meyve-sebze).

## VERİ
- CARDIA (Tab/Fig): toplam ArtSw, aspartam, sakkarin, diyet içecek → VAT/SAT/IMAT hacmi pozitif (tümü p-trend ≤0.001); sukraloz null (p-trend >0.05). Aynı maruziyetler BKİ/kilo/bel çevresi ve 25-yıllık artışla ilişkili. Sakkarin hariç (p-trend=0.13) ArtSw/diyet soda insidans obezite riskiyle ilişkili.
- Daher RCT (Tab): grup-içi kilo/BKİ düşüşü kontrol (p=0.026/0.02) ve sukralozda (p=0.028/0.017) anlamlı, steviada değil (p=0.183/0.138); gruplar-arası fark yok — hiçbir grubun kilo kaybında üstünlüğü yok.
- Wen SRMA (Fig/Tab): genel NNS ≈ kontrol (kilo azaltmada eşdeğer); alt-grup "mixed consumption" MD=-0.89 kg (%95 GA -1.61,-0.17), "aspartam-tek" MD=-1.03 kg (%95 GA -2.01,-0.05). Lipidde üstünlük yok; insülin NNS grubunda daha az düştü (MD=+13.80 pmol/L, %95 GA 2.67,24.93). Açlık: idamede null, kayıp fazında NNS ile azalma.
- SWEET kesitsel (Tab): idrar sakkarin↔BKİ z (β=51.59; %95 GA 7.96,95.21); sukraloz↔BKİ z (β=291.29; %95 GA 98.01,484.58) ve WHtR z (β=238.75; %95 GA 44.53,432.98). Toplam şeker/fruktoz/glukoz ters ilişkili. Toplam LNCS, asesülfam, siklamat, steviol null.

## VERİDEN ÇIKARDIĞIMIZ
- Üçlü tamamlananlar: (aspartam/sakkarin × ~20–25 yıl × BT yağ hacmi + insidans obezite) CARDIA; (sukraloz/stevia × 6 hafta × kilo/BKİ) Daher RCT; (NNS-alt tip × RCT süresi × kg farkı) Wen SRMA.
- Yön ayrışması: uzun-süreli gözlemsel aspartam/sakkarin → yağlanma artışı; kısa-süreli RCT/SRMA → null ya da küçük eksi (aspartam/mixed -0.9/-1.0 kg). Sukraloz CARDIA'da null, Daher'de grup-içi düşüş ama gruplar-arası null.
- SWEET biyobelirteç sinyali kesitsel olduğundan prospektif-bağ sayılmaz; ters-nedensellik dışlanamaz.

## YAZAR İDDİASI
- CARDIA: uzun-süreli aspartam/sakkarin alımı daha büyük VAT/IMAT/SAT ve obezite riskiyle ilişkili.
- Daher: izokalorik koşulda sukraloz/stevia kilo yönetiminde güvenli sayılabilir; tatlandırıcılar-arası üstünlük yok.
- Wen: NNS kilo programlarında kontrol kadar etkili; aspartam/mixed alt-grubunda ek kayıp, insülin duyarlılığında daha az iyileşme.
- SWEET: sakkarin/sukraloz idrar düzeyi genel/abdominal obezite göstergeleriyle pozitif ilişkili.

## ZAYIFLIKLAR
- CARDIA: gözlemsel, kalıntı-karıştırıcı + ters-nedensellik (kilo alan diyet içeceğe yönelir); öz-bildirim diyet öyküsü; sukraloz tüketimi düşük-dönem ölçümü olabilir.
- Daher: n=20, 6 hafta, güç düşük; izokalorik + yaşam tarzı danışmanlığı etkiyi maskeler; gruplar-arası null iken grup-içi p değerine dayanarak "güvenli" çıkarımı zayıf.
- Wen: Aralık 2023 kesitli, heterojen NNS tipi/doz/süre; "mixed" alt-grup tanımı bulanık (ölçülmemiş başlangıç maruziyeti).
- SWEET: kesitsel, tek zamanlı gece idrarı; şekerde ters ilişki raporlama/seyreltme yanlılığına açık.

## BAĞLANTILAR
- Europe PMC sorgusu (93 isabet, 2026-11-04): yukarıdaki REST URL; PMID'ler REST `EXT_ID:` ile doğrulandı.
- DOI'ler: 10.1038/s41366-023-01336-y (CARDIA); 10.1002/fsn3.70691 (Daher RCT); 10.1093/nutrit/nuaf094 (Wen SRMA); 10.1016/j.tjnut.2025.10.019 (SWEET); 10.1038/s41366-026-02152-w (POUNDS lost, glisemik ayrı-satır).
- T256 omurgası yeniden okunmadı (görev kısıtı).
