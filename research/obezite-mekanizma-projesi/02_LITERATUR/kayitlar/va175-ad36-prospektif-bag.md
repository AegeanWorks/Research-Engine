# VA-175 Ad-36 × Prospektif-Adipozite Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-175 prospektif-bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:(adenovirus-36 OR "Ad-36" OR E4orf1 OR SMAM-1) AND TITLE_ABS:(BMI OR obesity OR adiposity OR adipogenesis) AND TITLE_ABS:(prospective OR cohort OR longitudinal OR twin)`
- Hit: 17 (2026-11-04, `resultType=core`, `pageSize=25` ile ilk 25 dilimlendi; dönen/isabit)
- Doğrulama: PMID'ler Europe PMC REST `search?query=EXT_ID:<pmid>` ile tekil çekildi; `commentCorrectionList` tarandı — bu kayıttaki PMID'lerde geri çekme (retraction) kaydı yok (tek istisna 20010727'de `Comment in: MED:21187841`, retraction değil yorum/mektup)
- Kapsam: Yalnızca serostatus-yöntemi + izlem-süresi + sonlanım üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı. Kesitsel / meta / hayvan / yanıt-çalışması ayrı-satırda.

## SINIFLANDIRMA
- Prospektif-bağ taraması (Ad-36 seropozitifliği → sonraki adipozite/BMI/trajektori). Kesitsel seroprevalans elendi.
- İKİZ-TAVANI: İkiz-tasarımı (Atkinson-2005 diskordant çiftler; Goossens-2011 Hollanda/Belçika kohortunda ikiz-kayıt katkısı) nedensellik-kanıtı DEĞİL — paylaşılmayan-çevre-artığı ayrı-satırda tutuldu, senteze taşınmadı.

## TASARIM
- Kaynak: Yukarıdaki tek dize. Omurga yeniden okunmadı.
- Dahil (prospektif kohort, üçlüyü taşıyan):
  1. Sabin-2015 Young Finns longitudinal — PMID 26055076 — çocukluk (11,9y) + erişkin (41,3y) çift-ölçüm, ~29,4y izlem
  2. Voss-2014 ABD Hava-Kuvvetleri retrospektif kohortu — PMID 24971666 — giriş (18-22y, BMI 20-30) → 2012/ayrılmaya kadar izlem
  3. Park-2015 Kore adölesan izlemi — PMID 26428735 — 79 erkek adölesan, 1-yıllık izlem (kesitsel + longitudinal)
- Ayrı-satır (üçlü var ama prospektif-insidans değil / sonlanım dışı):
  A. Atkinson-2005 — PMID 15611785 — 502 kişi + 89 ikiz çifti içinde 28 diskordant çift (KESİTSEL-diskordant; İKİZ-TAVANI)
  B. Goossens-2011 Hollanda/Belçika kohortu — PMID 20010727 — n=509 SNA + 31 visseral-yağ PCR (kohort-kesit, insidans-izlemi yok)
  C. Na-2010 Kore okul-çocukları — PMID 19823186 — n=318, 6-15y (toplum-kohortundan kesitsel analiz)
  D. Tapia-Rivera-2023 — PMID 37515200 — prospektif kohort ama sonlanım metformin-yanıtı (adipozite-insidansı değil)
  E. Gutiérrez-Hurtado-2025 — PMID 40284995 — kohort-içi nested case-control, sonlanım inflamatuvar-yanıt (insidans değil)

## VERİ
- Sabin-2015 Young Finns (DAHİL, metin/Tab): n=449 alt-örnek (1-normal-kalan, 2-normal→obez, 3-çocukluk-fazla-kilo→erişkin-obez). Yöntem: novel ELISA ile çift-zamanlı plazma Ad-36 antikoru (çocukluk ~11,9y, erişkin ~41,3y). İzlem: ort 29,4 (SD 3,2) yıl, aralık 21-31y. Sonlanım: erişkin obezitesi + yaşam-boyu BMI / erişkin bel-çevresi. Yaşam-boyu hiç-negatif-olmayanlarda seropozitiflik: normal-kalan %24,4 vs normal→obez %32,3 (p=0,11, NS). Erişkin-pozitiflik: obezleşenler %21,3 vs normal-kalan %11,6 (p=0,02); fark, normal-kalanlarda çocukluk→erişkin seropozitiflik-düşüşü ile açıklanıyor. Herhangi-bir-yaşta pozitif vs negatif arasında yaşam-boyu BMI ve erişkin bel-çevresi farkı yok.
- Voss-2014 askerî kohort (DAHİL, özet-Tab): Erkek acemiler 18-22y, bazal BMI 20-30, giriş 1995'ten 2012/ayrılığa kadar. Maruziyet: girişte Adv36 serostatusu. Sonlanım: birincil takip-BMI; ikincil ICD-9 V85.25+/278.0* klinik overweight/obez tanısı. Son-takip BMI benzer: enfekte 26,4 vs enfekte-değil 27,2 kg/m2 (p>0,05, NS). Tanı-hazardı: enfekte adj-HR 1,8 (%95 GA 1,0-3,1, p=0,04, bazal-BMI-adj). Bazal-lean (22,5 kg/m2) alt-grupta enfekte HR 3,9 (1,5-9,7, p=0,004; enfeksiyon×bazal-BMI interaksiyon p=0,03).
- Park-2015 Kore izlemi (DAHİL, metin/Tab): n=79 adölesan erkek, 1-yıl. Yöntem: constant virus-decreasing serum metodu (SNA-varyantı). Sonlanım: vücut-kompozisyonu değişimi + metabolik-risk. Seropozitif grupta yağ-% ve açlık-insülini daha yüksek; yazar yorumu "Ad36-deneyimi gelecekteki yağ-kazanımını etkileyebilir". Effect-size bu kayıtta dökülmedi; tam-metin Tab gerekir.
- Atkinson-2005 (AYRI-SATIR, İKİZ-TAVANI, Tab-sonuç): SNA (Ad-2/31/36/37) + lipid paneli. 502 kişide obez %30 vs non-obez %11 Ad-36-pozitif (p<0,001, yaş/cinsiyet/merkez-adj); pozitiflerde kolesterol/trigliserid daha düşük (p<0,003). 28 diskordant ikiz çiftinde pozitif eş: BMI 24,5±5,2 vs 23,1±4,5 kg/m2 (p<0,03); yağ-% 29,6±9,5 vs 27,5±9,9 (p<0,04). Tasarım kesitsel-diskordant → insidans-hanesine yazılmaz.
- Goossens-2011 (AYRI-SATIR, Tab): n=509 serum SNA; genel seroprevalans %5,5 (yaşla-artan); pozitif vs negatif BMI farkı NS; 31 morbid-obez visseral-yağ PCR'da adenoviral-DNA yok. ABD %30/%11 paterninin tersi (düşük-seroprevalans, null).
- Na-2010 (AYRI-SATIR, Tab): n=318 (6-15y), SNA. Obez %28,57 vs non-obez %13,56 pozitif (p=0,0174); ham OR 2,550 (1,154-5,633) ama yaş/cinsiyet/lipid-adj sonrası 1,752 (0,763-4,020, NS). Yüksek-TG OR ham 2,511 (1,448-4,353), obezite-adj sonrası 2,328 (1,296-4,181) — lipid-sinyali obeziteden bağımsız.
- Europe PMC doğrulama: 26055076 + 24971666 (`inPMC=Y`) + 26428735 + 15611785 + 20010727 + 19823186 tekil-dönüş yaptı; `commentCorrectionList` boş (20010727'deki `Comment in` retraction değil). Dhurandhar-bağı: Atkinson-2005 / Voss-2014 / Sabin-2015 yazar-kadrosunda Dhurandhar/Atkinson zinciri mevcut.

## VERİDEN ÇIKARDIĞIMIZ
- Üçlüyü taşıyan prospektif çekirdek: Young Finns (~29y) + askerî-kohort (1995→2012) + Kore 1-yıllık adölesan-izlemi. Yön tutarsız: Finns'te BMI/bel farkı yok (yalnızca erişkin-seropozitiflikte seçici-kalıcılık), askerî-kohortta BMI-null ama klinik-tanı HR-pozitif (öz. lean-başlangıçta), Kore'de yağ-%/insülin-pozitif ama n=79.
- İkiz-satırı (Atkinson-diskordant +1,4 kg/m2 / +2,1pp yağ) nedensellik sayılmaz; Goossens-null (SNA %5,5 + PCR-negatif) ile yan-yana tutulur.
- Na-2010 lipid-sinyali (TG-adj-OR ~2,3) adipozite-insidansı değildir; insidans-hanesine yazılmaz.

## YAZAR İDDİASI
- Sabin-2015: "Kilo-alanlar erişkinlikte daha sık seropozitif; ancak ağırlık-değişimi analizi Ad-36 için nedensel rolü desteklemiyor."
- Voss-2014: "Antikorlar bazal/son-takip BMI ile ilişkili değil; ancak enfekte-lean grupta klinik-tanı hazardı artıyor."
- Park-2015: "Ad36-enfeksiyonu adipozite-artışı ile ilişkili olabilir; adölesan yağ-kazanımını etkileyebilir."
- Atkinson-2005: "Ad-36 artmış-vücut-ağırlığı ve paradoksal-düşük-lipid ile ilişkili; etiyoloji için prospektif çalışmalar gerekir." (Bu kayıt skorlamaz.)
- Goossens-2011 / Na-2010: sırasıyla "Batı-Avrupa'da doğrudan BMI-nedeni rolü yok" / "Kore-çocuklarda lipid-bozukluğu ile güçlü ilişki". (Bu kayıt skorlamaz.)

## ZAYIFLIKLAR
- Tek-dize + başlık-kısıtı (TITLE_ABS): başlıkta `prospective/cohort/longitudinal/twin` geçmeyen prospektifler kaçmış olabilir; 17 isabetin tamamı Fig/Tab taranmadı.
- Seroloji heterojenliği: SNA (Atkinson/Goossens/Na/Park-varyantı) vs Sabin-novel-ELISA; eşik/duyarlılık kohort-arası karşılaştırılamaz; seroreversiyon (Finns'te normal-kalanlarda düşüş) tek-ölçümü kırılgan kılar.
- Sonlanım heterojenliği: BMI-sürekli (null) vs klinik-tanı-HR (pozitif, Voss) vs yağ-% (Park) — birleştirilemez; Voss'ta tanı-kriteri sağlayıcı-bağımlı, BMI-null ile çelişiyor.
- Küçük-n (Park 79; Atkinson-diskordant 28 çift) + alt-grup (Voss-lean HR 3,9) çoklu-karşılaştırma riski; bazal-BMI interaksiyonu kırılgan.
- Karıştırıcı: sosyoekonomik/diyet/enfeksiyon-zamanlaması kohortlarda adj-set dışı; Finns üç-grup seçimi koşullu-örneklem yanlılığı taşıyabilir.

## BAĞLANTILAR
- VA-175 prospektif-bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; defter/ledger/Z-skor/senteze dokunulmadı.
- İKİZ-TAVANI: diskordant-ikiz BMI/yağ-farkı paylaşılmayan-çevre-artığı olarak ayrı-satırda; nedensellik-hanesine taşınmaz.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dize + `EXT_ID:26055076` / `EXT_ID:24971666` / `EXT_ID:26428735` / `EXT_ID:15611785` / `EXT_ID:20010727` / `EXT_ID:19823186` tekil-doğrulama; retraction taraması `commentCorrectionList`).
