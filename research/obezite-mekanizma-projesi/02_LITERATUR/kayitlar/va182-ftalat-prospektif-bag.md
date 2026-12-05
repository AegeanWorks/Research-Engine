# VA-182 Ftalat × Prospektif-Adipozite Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-182 prospektif-bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:(phthalate OR DEHP) AND TITLE_ABS:(BMI OR obesity OR adiposity OR "body weight") AND TITLE_ABS:(prospective OR cohort OR longitudinal)`
- Hit: 153 (2026-11-04, `resultType=core`, `pageSize=25` ile ilk 25 dilimlendi)
- Doğrulama: PMID'ler Europe PMC REST `search?query=EXT_ID:<PMID>` ile tekil çekildi; `publicationStatus=ppublish`, `commentCorrectionList`/retraction bayrağı yok — geri çekilme notu bulunamadı
- Kapsam: Yalnızca maruziyet-türü + izlem-süresi + sonlanım üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı. Kesitsel ≠ prospektif. TEK-SPOT-TAVANI uygulandı. Omurga yeniden okunmadı.

## SINIFLANDIRMA
- Prospektif-bağ taraması (prenatal/erken-yaşam ftalat → BMI-trajektori / EAR / overweight-obezite).
- Kesitseller elendi (başlıkta cohort/longitudinal geçse bile yöntem kesitsel): örn. Bajkin-2026 PMID 42555762 (açıkça cross-sectional tiroid), Dolios-2024 PMID 38824227 (630 çocuk 4-8y cross-sectional), Hartmann-2024 HBM4EU PMID 39142134 (2876 çocuk + 2499 adölesan cross-sectional multi-country), TREE salpenjit PMID 41942020 (cross-sectional).
- BMI ayar-değişkeni olanlar (tiroid/MetS-kemik/uyku) prospektif-bağ hanesine yazılmadı; yalnızca ELEMENT-MetS abdominal-obezite bileşeni sınır-not olarak tutuldu.

## TASARIM
- Kaynak: Europe PMC REST, yukarıdaki tek dize. Omurga yeniden okunmadı.
- Dahil (prospektif kohort, üçlüyü taşıyan):
  1. Sol-2025 Generation R — PMID 40023387 — prenatal ftalat → 6ay-13y BMI-SDS
  2. Wen-2024 Taiwan — PMID 38898267 — prenatal ftalat → 2-18y BMI-z trajektori
  3. Mohanto-2024 JECS-Aichi — PMID 39419254 — 1.5/3y ftalat → 7.5y EAR + overweight/obezite + longitudinal BMI
  4. Jiang-2026 Xiamen — PMID 42503950 — çocukluk PAE → 3-yıllık izlem boy/kilo/BMI-Z
  5. Wang-2025 China constant-exposure — PMID 40098058 — 5 tekrarlı izlem, constant-high vs low + lifestyle
  6. Sınır-not: Xochihua-2026 ELEMENT PMID 41887488 — tekrarlı ftalat → MetS (abdominal-obezite bileşenli)
- Hariç-satır (bu diziden, prospektif DEĞİL): yukarıdaki kesitseller + IVF-foliküler-sıvı preprints (PMID yok: PPR1331804, IND609061847).

## VERİ
- Sol-2025 GenR (DOI 10.1016/j.envres.2025.121253): n=1379 popülasyon-kohortu. Maruziyet: maternal spot idrar trimester 1/2/3 (ftalik asit + LMW/HMW + ΣDEHP). İzlem: BMI-SDS 6ay,1,2,3,4,6,10,13y; linear mixed. Fig/Tab düzeyi (özet): IQR ln first-trimester HMW → 6ay BMI -0.10 (%95 CI -0.15,-0.04); ΣDEHP → -0.09 (-0.15,-0.04); ftalik asit → 13y +0.11 (0.03,0.18); LMW → 13y +0.13 (0.04,0.21). 2./3. trimester null.
- Wen-2024 Taiwan (DOI 10.1038/s41370-024-00696-5): n=208. Maruziyet: gebelikte maternal idrar 7 metabolit (LC-MS/MS). İzlem: 2-18y BMI-z, trajektori-analizi + GEE + lojistik. DEP metabolitleri → 2-18y BMI-z artışı (GEE); doubled ΣmDEHP (3 mono-hekzil DEHP metaboliti) → 18y'e kadar stable-high trajektoride kalma riski artışı. Overweight/obez sıklığı %15-35 bandında.
- Mohanto-2024 JECS-Aichi (DOI 10.1016/j.envres.2024.120165): n=452. Maruziyet: 1.5 ve 3y'de 16 metabolit / 8 ftalat. İzlem: doğum,1.5,2,3,4,5,6,7.5y muayene; latent-class mixed + lojistik + quantile g-comp. 3y log10 ΣDEHP +1 birim → 6y BMI kızlarda anlamlı; 1.5y MiBP + 3y ΣDIDP → longitudinal BMI kızlarda anlamlı; tekil-ftalat → EAR veya 7.5y overweight/obezite null; mixture → EAR null.
- Jiang-2026 Xiamen (DOI 10.3760/cma.j.cn112338-20251103-00785): n=848, 7-13y, 2018-2020 3-yıllık izlem, ≥2 tekrarlı ölçüm dahil. Maruziyet: 7 PAE metaboliti. İzlem: boy-Z, kilo-Z, BMI-Z; linear mixed + quantile g-comp (cinsiyet-tabakalı). Kızlarda MnBP → boy-Z β=-0.023 (-0.041,-0.005); MEHP → boy-Z β=-0.016 (-0.029,-0.003); erkeklerde null; mixture null; BMI-Z anlamlı değil.
- Wang-2025 China (PMID 40098058): n=740 (829 davet, 5 tekrarlı visit). Maruziyet: constant PAE (CL vs CH). İzlem: overweight/obezite; lojistik. Unhealthy-lifestyle kızlarda CH vs CL: overweight/obezite OR 2.99 (1.11,8.05); obezite OR 11.58 (1.38,96.87); lifestyle etkileşimli.
- Europe PMC doğrulama: 40023387 + 38898267 + 39419254 + 42503950 `MED`, `pmid` dolu, `inEPMC=N/inPMC=N` (abonelik), `hasReferences=Y`, retraction/evaluation yok. 40098058 ilk-25 özet diliminden; tekil-çekim bu kayıtta yapılmadı, üçlü özet-düzeyinde.

## VERİDEN ÇIKARDIĞIMIZ
- Üçlüyü tam taşıyan çekirdek: GenR + Taiwan + JECS-Aichi (prenatal/erken ftalat → uzun BMI izlemi, Fig/Tab çıkarılabilir).
- Yön tutarsız: GenR erken-negatif/geç-pozitif; Taiwan pozitif-trajektori; JECS kız-spesifik zayıf-pozitif + EAR null; Xiamen boy-negatif/BMI-null; Wang constant-high + unhealthy-lifestyle kızlarda güçlü.
- DEHP tekrar eden maruziyet-türü (ΣDEHP/ΣmDEHP/MEHP/MEHHP) ancak etki-büyüklüğü kohorta + pencereye + cinsiyete bağlı; tek-dize effect-size sentezine yetmez.
- TEK-SPOT-TAVANI: Taiwan tek maternal spot → tavan içi (en zayıf); GenR 3 trimester + JECS 2 nokta + Xiamen ≥2 tekrar → tavanı kısmen aşar; Wang 5 tekrar → tavan-dışı en güçlü.

## YAZAR İDDİASI
- Sol-2025: "Yüksek maternal ftalat → erken yaşta düşük, geç yaşta yüksek BMI ile ilişkili; pencere-spesifik (1. trimester)." (nedensellik iddiası yok.)
- Wen-2024: "Prenatal ftalat (öz. DEP/DEHP) → 18y'e uzanan BMI artışı / stable-high trajektori." (nedensellik iddiası yok.)
- Mohanto-2024: "Erken-çocukluk ftalatı EAR/7.5y obeziteyle ilişkili değil; kızlarda longitudinal BMI'da az sayıda pozitif." (null-ağırlıklı.)
- Jiang-2026: "Bazı PAE'ler (MnBP/MEHP) kızlarda boy ile negatif ilişkili; BMI ilişkisi yok." (büyüme-sonlanımı.)
- Wang-2025: "Sürekli yüksek PAE + sağlıksız yaşam kızlarda obezite riskini artırır." (etkileşim-vurgulu.)
- Bu kayıt yazar-iddiasını skorlamaz, yalnızca üçlüyü doğrular.

## ZAYIFLIKLAR
- Tek-dize + ilk-25 dilim: 153 isabetin tamamı Fig/Tab düzeyinde taranmadı; tam-tarama yok.
- Spot-idrar tavanı: kısa yarı-ömür nedeniyle tek spot kronik maruziyeti temsil etmez; Taiwan kaydı tavan-içi sayıldı.
- Cinsiyet-spesifiklik + küçük alt-grup OR'ları (Wang obezite OR 11.58 geniş CI) kırılgan.
- Kesitsel-bulaşma riski: başlıkta prospective/cohort geçip yöntemi kesitsel olanlar elendi, ancak tam-metin teyidi yapılmadı.
- Dil/erişim: Jiang-2026 Çince tam-metin + abonelik duvarı (özet-İngilizce); GenR/JECS/Taiwan abonelik.

## BAĞLANTILAR
- VA-182 prospektif-bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; defter/ledger/Z-skor/senteze dokunulmadı.
- KESİTSEL≠PROSPEKTİF + TEK-SPOT-TAVANI uygulandı.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dize + `EXT_ID:40023387`, `EXT_ID:38898267`, `EXT_ID:39419254`, `EXT_ID:42503950` tekil-doğrulama).
