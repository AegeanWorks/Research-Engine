# VA-179 — 2024–2026 Doğum-Ağırlığı → Adipozite Pencere-Taraması

## KÜNYE (2026-11-04 / VA-179 güncelleme)
- Tarama tarihi: 2026-11-04
- Pencere: PUB_YEAR:[2024 TO 2026]
- Verilen sorgu-dizesi: `("birth weight" OR macrosomia OR "large for gestational age") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Europe PMC REST ile doğrulandı. Omurga yeniden okunmadı.
- Birincil Fig-düzeyi aday (bu kayıt): Liu S ve ark., Front Nutr 2026 — PMID: 42845592 — DOI: 10.3389/fnut.2026.1883738
- Kayıt dili: Türkçe. Ledger / defter / Z-skoru / senteze dokunulmadı.

## SINIFLANDIRMA
- VA-179 altoturumu: doğum-ağırlığı → çocukluk/adolesan adipozitesi.
- Tür: yeni-pencere güncellemesi (2024–2026), gözlemsel epidemiyoloji taraması.
- Kapsam: makrozomi/YBBA (yüksek doğum ağırlığı) + düşük doğum ağırlığı (LBW) → BMI/fazla kilo/obezite/santral obezite; GDM-artış-izlem çalışmaları bağlantılarda.

## TASARIM
- Sorgu-iz:
  - Geniş sorgu (verilen dize, `sort=CITED desc`): `hitCount=18960`, ilk 25 sonuç jenerik (AHA istatistikleri, mikrobiyom derlemeleri) — Fig-düzeyi değil, elendi.
  - Daraltma-1 `TITLE:("birth weight" AND (obesity OR BMI OR adiposity)) AND PUB_YEAR:[2024 TO 2026]`: `hitCount=37`.
  - Daraltma-2 `TITLE:(macrosomia OR "large for gestational age") AND PUB_YEAR:[2024 TO 2026]`: `hitCount=290`.
  - Kontrol `"birth weight" AND adiposity AND PUB_YEAR:[2024 TO 2026]`: `hitCount=2441`.
- Birincil kayıt tasarım: retrospektif analiz, STROBE uyumlu; Jiangsu Fiziksel Uygunluk Taraması 3 dalga, çok-aşamalı tabakalı küme örneklemesi, 13 şehir, 3–6 yaş, n=23.362.
- Tanı: fazla kilo/obezite = Çin Ulusal Sağlık Endüstri Standardı WS/T 423-2022 (BMI-SDS).
- İstatistik: çok-değişkenli lojistik regresyon (8 kovaryat: yaş, cinsiyet, araştırma yılı, bölge, kentsel-kırsal, gestasyonel yaş, doğurganlık yaşı, anne eğitimi) + alt-grup forest-plot + kısıtlı kübik spline (RCS) doz-yanıt + duyarlılık (karma-etkili lojistik, kesim-noktası değişimi, gestasyonel yaş çıkarma).
- PMID doğrulama: `EXT_ID:42845592` Europe PMC REST `resultType=core` → `hitCount=1`, başlık/yazar/dergi/özet eşleşti.
- Geri çekilme taraması: Europe PMC core kaydında geri çekme/düzeltme bayrağı yok; `publicationStatus=epublish`, `dateOfRevision=2026-10-09` (dizin revizyonu); retraction-notice başlığı dönmedi. Durum: geri çekme notu bulunamadı.

## VERİ
- Prevalans (3–6 yaş): fazla kilo %19,2; obezite %9; birleşik %28,2.
- RCS: doğum ağırlığı → 3–6 yaş kilo/BMI ilişkisi nonlineer; alt aralıkta yatık eğim, üst aralıkta dik eğim (`P-nonlinearity < 0,001`).
- Makrozomi vs normal doğum ağırlığı (ayarlı): fazla kilo OR=1,464 (%95 GA: 1,326–1,616); obezite OR=2,346 (2,087–2,648); birleşik OR=2,006 (1,839–2,188); tümü p<0,001. Alt-grupta küçük yaşta etki daha belirgin.
- LBW (ayarlı): fazla kilo ile ilişkisiz (p=0,165); obezite OR=0,628 (p=0,027), birleşik OR=0,736 (p=0,010) — yani bu kohortta artmış risk değil, daha düşük odds. Alt-grup stratifikasyonunda tüm alt-gruplar anlamsız; gestasyonel yaş etkileşimi anlamlı: term LBW'de birleşik risk daha düşük (p=0,001), pretermde ilişkisiz (p>0,05).
- Kovaryat-ayarlı doz-yanıt eğrisi: alt aralıkta düz, üst aralıkta keskin yükseliş (`P-nonlinearity < 0,001`).

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde VA-179 yönü korunuyor: yüksek uç (makrozomi) → erken çocukluk fazla kilo/obezite riskini ~1,5–2,3 kat artırıyor; eğri J-değil, alt-uçta yassı / üst-uçta dik nonlineer.
- Düşük uç bu veri-setinde obeziteyi açıklamıyor; term/preterm heterojenliği LBW sinyalini sıfırlıyor. VA-179 "LBW → adipozite" kolu için bu çalışma destek vermiyor.
- Fig-düzeyi değer: RCS doz-yanıt + forest-plot alt-grupları doğrudan VA-179 eğri-şekli iddiasına takılabilir (üst-uç dikleşmesi).
- Omurga değişikliği önermiyoruz; tek-kayıt güncellemesi.

## YAZAR İDDİASI
- Yazarlar: doğum ağırlığı 3–6 yaşta kilo/BMI ve fazla kilo/obezite riskiyle nonlineer ilişkili; düşük aralıkta yatık, yüksek aralıkta dik; LBW etkisi sınırlı ve gestasyonel yaşa bağımlı; makrozomi normal ağırlığa göre belirgin yüksek risk taşır, etki yaş büyüdükçe azalır.

## ZAYIFLIKLAR
- Retrospektif + kesitsel sonuç ölçümü (3–6 yaşta tek BMI); nedensellik kurulamaz.
- Doğum ağırlığı ve kovaryatlar tarama-kayıtlarına dayanıyor; maternal BMI/GDM/glisemi, beslenme, postnatal büyüme hızı yok.
- Tek ülke (Çin, Jiangsu) + Çin WS/T 423-2022 kesimleri; genellenebilirlik sınırlı (ABD NHANES kesimleriyle birebir değil).
- LBW paradoksu (koruyucu yönlü OR) muhtemelen artık-karıştırma / sağkalım / sınıflama artefaktı; preterm interaksiyonu post-hoc yorum riski.
- Makale Europe PMC'de tam-metin açık değil (`inEPMC=N, inPMC=N`); Tablo/Fig sayıları özetten alındı, Fig piksel-doğrulaması yapılmadı.

## BAĞLANTILAR
- Fig-düzeyi tamamlayıcı-1: He J ve ark., Medicine (Baltimore) 2026 — PMID: 42175443 (Europe PMC core ile doğrulandı, `inPMC=Y`, geri çekme notu yok). NHANES 1999–2020, n=6.867 adolesan. HBW vs NBW (ayarlı): BMI β=1,205; WC β=3,387; WHtR β=0,012; FLI β=4,745; genel obezite OR=2,629; santral obezite (WC/WHtR) OR=1,713/1,618; MASLD OR=1,960. LBW anlamsız. VA-179'un genel+santral+ektopik yağ üçlüsünü aynı veri-setinde verir.
- Fig-düzeyi tamamlayıcı-2: Tian G ve ark., Front Endocrinol 2026 — PMID: 42780458 (doğrulandı, PMC13597339, geri çekme yok). n=15.910, 6–18 yaş. LBW + güncel fazla kilo/obezite bileşimi → kardiyometabolik risk-kümeleşmesi OR=6,11 (%95 GA: 3,32–10,53); aditif etkileşim anlamsız; medyasyonda güncel BMI üzerinden pozitif indirekt etki + negatif direkt etki (kompetitif medyasyon). LBW kolunun "zayıf değil, yolak-farklı" okumasını dengeler.
- GDM-artış-izlem (LGA köprüsü): GO MOMs Study Group, Diabetes Care 2026 — PMID: 42251767 (doğrulandı, PMC13594796). Erken-gebelik glisemik test → GDM + LGA öngörüsü; VA-179'un maternal-glisemi → makrozomi → adipozite zincirinin giriş-ucunu günceller.
- GDM-artış-izlem-2: Inamura T ve ark., J Obstet Gynaecol Res 2026 — PMID: 42933398 (LGA/macrosomia başlık taramasında). Asyalı kadınlarda pregestasyonel prediyabet → GDM'den bağımsız LGA; GDM-negatif LGA artışını açıklar.
- Prevalans çerçevesi: Kirakoya-Samadoulougou ve ark., BJOG 2025 (Suppl) — PMID: 41213838; 23 düşük-orta gelirli ülkede 2000–2021 LGA/makrozomi prevalansı (bireysel-katılımcı verisi). Arka-plan oranı için.
- Sorgu-iz notu: verilen geniş dize tek başına Fig-düzeyi vermedi (18.960 isabet, üst-sıra jenerik); yukarıdaki daraltmalarla adaylara ulaşıldı. "Bulunamadı" hükmü verilmedi — adaylar var.
