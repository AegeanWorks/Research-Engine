# VA-175 — Serobank + Konfounder/Tavan (tek tarama, iki kol)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-175 serobank
- Görev: TEK arama-dizesi görevi (serobank + konfounder/tavan); defter/ledger/Z-skoru/sentez dışı — yalnızca bu kayıt.
- Kurallar: K1 (doğrulanmamış ID'yi TASLAK + K12f işaretle); K8 (geri çekme notu ara); tavanlar her satırda geçerli (ilişki ≠ nedensellik; insan-enfeksiyonu-kanıtı-değil).

## SINIFLANDIRMA
- Tür: Kayıt taraması (kohort/serobank varlığı + registry sorgusu + konfounder/mekanizma tavanı).
- Kapsam: Ad-36 seroloji × antropometri taşıyan kohort/kayıt; ClinicalTrials.gov sorgusu; hijyen/SES konfounderı; bulaş-yolu belirsizliği; E4orf1 mekanizma tavanı.
- Dil: Türkçe. Bulguya erişilemeyen her satır TASLAK + K12f ile işaretlidir (tavan korunur).

## TASARIM (iki-kol)
- KOL-1 Serobank/kayıt: Ad-36 serolojisi × antropometri taşıyan kohort/kayıt var mı (varsa n + yöntem + dönem)? ClinicalTrials.gov: `(adenovirus-36 OR E4orf1) AND (weight OR BMI OR obesity)` — kayıt var mı?
- KOL-2 Konfounder/tavan: (a) hijyen/SES konfounderı (seropozitiflik-sosyoeokonimik-gradyanı), (b) bulaş-yolu belirsizliği (fekal-oral varsayımı kanıtı), (c) E4orf1 mekanizma tavanı (transgenik-fare + hücre-kültürü; insan-enfeksiyonu-kanıtı-değil).
- Doğrulama: PMID/registry-no doğrula; geri çekme notu ara; erişilemeyen TASLAK + K12f.

## VERİ

### Tablo 1 — KOL-1: Serobank / kohort / registry (tavan her satırda geçerli: ilişki ≠ nedensellik)
| # | Kaynak / kayıt | n + yöntem + dönem | Ad-36 × antropometri | Tavan notu |
|---|----------------|--------------------|----------------------|------------|
| 1-1 | DoD Serum Repository — USAF erkek kohortu (retrospektif kohort; giriş 1995/1999/2001/2003/2005, takip 2012'ye kadar) — PMC4154092 | n=500 (20 tabaka × 25; BMI 20–29.9, 18–22 yaş erkek); serum -30°C saklama, giriş Ad-36 durumu; BMI + ICD-9 tanı takibi | Giriş Ad-36 (+) ile takip sonu BMI farkı yok (26.4 vs 27.2, p>0.05; ilişki düzeyi, nedensellik değil); klinisyen tanısı HR 1.8 (%95 GA 1.0–3.1, p=0.04), bazal BMI 22.5'te HR 3.9 — insan-enfeksiyonu-nedensellik-kanıtı-değil | PMID TASLAK + K12f (PMC4154092 doğrulandı; PMID bu taramada doğrulanamadı; tavan korunur) |
| 1-2 | İsveç kohortları (SDPP/SMC + obezite-cerrahi + çocuk + kan donörü; Almgren vd. PLoS One 2012) | n=1946 (424 çocuk + 1522 erişkin non-diyabetik) + 89 anonim donör; ELISA (fiber-protein); örneklem 1992–1998 ve 2002–2010 | Ad-36 (+) pediyatrik obezite ve kadın şiddetli obezite (BMI≥35) ile ilişkili (OR ~1.6–2.7; ilişki düzeyi, nedensellik değil); yalın grupta %7→%15–20 dönemsel artış obezite artışına paralel — insan-enfeksiyonu-kanıtı-değil | PMID TASLAK + K12f (dergi/yıl/doğrulanmış URL var; PMID bu taramada doğrulanamadı; tavan korunur) |
| 1-3 | Çek adolesan kohortu (Aldhoon-Hainerova vd.) — PMID 23732656 doğrulandı | n=1179 (85 zayıf + 506 normal + 160 fazla kilolu + 428 obez); ELISA + antropometri (kilo/boy/BMI/çevre/yağ-kütlesi) + lipid/glukoz | Ad-36 (+) %26.5; fazla kilolu OR 2.61, obez OR 1.46 (ilişki düzeyi, nedensellik değil); yağ-kütlesi/TC/LDL ile ilişkili, glukoz düşük — insan-enfeksiyonu-kanıtı-değil | PMID 23732656 doğrulandı (PubMed); geri çekme notu yok (bu taramada); tavan korunur |
| 1-4 | İtalyan erişkin (Trovato vd.) — PMID 19786969 doğrulandı | n=203 (68 obez + 135 non-obez); seronötralizasyon + BKI/HOMA/lipid | Ad-36 (+) grupta yaş/BMI/WHR/BP/insülin/HOMA/TG yüksek (ilişki düzeyi, nedensellik değil); yazar modeli HOMA-aracılı mekanizmayı desteklemedi — insan-enfeksiyonu-kanıtı-değil | PMID 19786969 doğrulandı (PubMed); geri çekme notu yok (bu taramada); tavan korunur |
| 1-5 | Çin Han (Zhou vd. 2018; n=824, 2015–2016 Beijing) — PMC6435506 | n=824; ELISA (duple); lojistik regresyon (yaş/cinsiyet düzeltmeli) | Seroprevalans %49.8; obez/non-obez farkı anlamsız (p=0.05); düzeltmeli OR 0.69 (koruyucu yönde ilişki; ilişki düzeyi, nedensellik değil) — insan-enfeksiyonu-kanıtı-değil | PMID TASLAK + K12f (PMC6435506 doğrulandı; PMID bu taramada doğrulanamadı); tavan korunur |
| 1-6 | Şili erişkin (n=250: 99 yalın + 151 obez) — Int J Obes 2019 | n=250; ELISA + lipid/glukoz/insülin/leptin | Seroprevalans obez %58 vs yalın %34, OR 2.67 (ilişki düzeyi, nedensellik değil); obezde glisemi/insülin/HOMA düşük — insan-enfeksiyonu-kanıtı-değil | PMID TASLAK + K12f (DOI/URL doğrulandı; PMID bu taramada doğrulanamadı); tavan korunur |
| 1-7 | Hollanda/Belçika (Goossens vd. 2009; n=509 + 31 visseral yağ PCR) | n=509 serum (SNA) + 31 obez cerrahi visseral yağ PCR; dönem güncel | Seroprevalans %5.5 (obez/non-obez farkı yok, p>0.05; ilişki-yok bulgusu, nedensellik-değil); yağda adenoviral DNA yok — insan-enfeksiyonu-kanıtı-değil | PMID TASLAK + K12f (DOI 10.1038/oby.2009.452 doğrulandı; PMID bu taramada doğrulanamadı); tavan korunur |
| 1-8 | ClinicalTrials.gov sorgusu `(adenovirus-36 OR E4orf1) AND (weight OR BMI OR obesity)` | Kayıt VAR (1 gözlemsel): NCT01843959 Abu Dhabi Diabetes and Obesity Study (gözlemsel kohort, tahmini n=2130, çocuk+erişkin, ADV-36 prevalansı + antropometri/metabolomik); E4orf1 girişimsel kaydı YOK (bu taramada) — registry-ilişki düzeyi, etkililik-kanıtı-değil | NCT01843959 doğrulandı (ClinicalTrials.gov URL); sonuç/son-durum detayı TASLAK + K12f (bu taramada erişilemedi); tavan korunur |

### Tablo 2 — KOL-2: Konfounder / bulaş-yolu / E4orf1 tavanı (tavan her satırda geçerli)
| # | Başlık | Bulgu (tavanlı) | Kaynak / ID durumu |
|---|--------|-----------------|---------------------|
| 2-1 | Hijyen/SES konfounderı (seropozitiflik-SES-gradyanı) | Seroprevalans coğrafya/yaş/dönemle değişir (ABD %30/%11 vs NL/BE %5.5; İsveç yalında %7→%15–20; yaşla artış ≤30 yaş <%5 → >50 yaş >%10) — SES/hijyen/yaş konfounderı dışlanamaz; gradyan nedensellik-kanıtı-değil, tavan korunur | Derleme + Goossens 2009 + Almgren 2012 (URL/DOI doğrulandı; PMID TASLAK + K12f); tavan korunur |
| 2-2 | Bulaş-yolu belirsizliği (fekal-oral varsayımı kanıtı) | Genel adenovirüs bilgisi direkt-temas/fekal-oral/çevresel-su der; Ad-36'ya özgü bulaş-kanıtı yok — fare qPCR: oral yolla hiçbir organda DNA yok, intranazal akciğerde 30. günde DNA var (solunum-yolu hipotezi; insan-enfeksiyonu-kanıtı-değil), tavan korunur | Hwang vd. 2018 qPCR (URL/PDF doğrulandı; PMID TASLAK + K12f) + derleme genel-bulaş cümlesi (PMC4517116); tavan korunur |
| 2-3 | E4orf1 mekanizma tavanı (transgenik-fare) | Adiposit-spesifik indüklenebilir E4orf1-Tg fare: HFD'de kilo-alımı düşük, insülin-tasarrufu, p-Akt yüksek ama adiponektin düşük/inflame-fibrotik WAT — transgenik-model bulgusu, insan-enfeksiyonu-kanıtı-değil, tavan korunur | PMID 26500839 doğrulandı (PubMed); geri çekme notu yok (bu taramada); tavan korunur |
| 2-4 | E4orf1 mekanizma tavanı (hücre-kültürü) | 3T3-L1 + hASC: Ad-36 E4orf1 adipogenez için gerekli+yeterli (RNAi ile kaybolur, PBM-delesyonu ile kaybolur); glukoz-alımı Ras-PI3K/GLUT4 ile artar, inflamatuvar sitokin varlığında da sürer — hücre-kültürü bulgusu, insan-enfeksiyonu-kanıtı-değil, tavan korunur | Rathod 2007 (nature.com/0803748 URL doğrulandı; PMID TASLAK + K12f) + PMID 25450249 doğrulandı; geri çekme notu yok (bu taramada); tavan korunur |
| 2-5 | Geri çekme taraması | Bu tek-taramada Ad-36/E4orf1 çekirdek kaynakları için geri çekme/retraction notu bulunamadı (kısıtlı tarama; yok-hükmü-değil, tavan korunur) | K8: PubMed/dergi sayfası hızlı kontrol; detaylı retraction-watch TASLAK + K12f; tavan korunur |

## VERİDEN ÇIKARDIĞIMIZ
- KOL-1: Ad-36-seroloji × antropometri taşıyan kohort/kayıt VAR (DoD serobank n=500; İsveç n=1946+89; Çek n=1179; IT n=203; CN n=824; Şili n=250; NL/BE n=509+31 PCR) — tümü ilişki-düzeyi, hiçbiri insan-enfeksiyonu-nedensellik-kanıtı-değil (tavan).
- Registry: `(adenovirus-36 OR E4orf1) AND (weight OR BMI OR obesity)` sorgusunda 1 gözlemsel kayıt VAR (NCT01843959, tahmini n=2130, ADV-36 + antropometri); E4orf1 girişimsel kaydı YOK (bu taramada) — etkililik-kanıtı-değil (tavan).
- KOL-2: SES/yaş/coğrafya konfounderı dışlanamaz (gradyan var, nedensellik yok); fekal-oral Ad-36'ya özgü kanıtı yok (farede oral-negatif/intranazal-pozitif; insan-kanıtı-değil); E4orf1 yalnızca transgenik-fare + hücre-kültürü düzeyinde (insan-enfeksiyonu-kanıtı-değil) — tavanlar korunur.

## YAZAR İDDİASI
- Yazarlar çoğunlukla Ad-36 (+) ile obezite/ağır-obezite ilişkisi ve E4orf1-aracılı adipogenez/glukoz-alımı mekanizması iddia eder; bazı yazarlar ters/ilişkisiz sonuç bildirir (NL/BE ilişkisiz; Çin Han koruyucu-yönlü; Mısır çocuk ilişkisiz) — tüm iddialar bu kayıtta tavanla okunur (ilişki ≠ nedensellik; model ≠ insan-kanıtı).

## ZAYIFLIKLAR
- Kesitsel ağırlık + ELISA/SNA heterojenliği + antikor-kalıcılık/PCR-uyumsuzluğu (çocukta seroloji, erişkinde yağ-PCR önerisi) — nedensel-çıkarım-tavanı aşılamaz.
- DoD kohortunda BMI-sonlanımı null iken tanı-sonlanımı pozitif (ölçüm/teşhis-yanlılığı şüphesi) — insan-kanıtı-tavanı korunur.
- Bulaş-yolu ve SES/hijyen düzeltmesi standart-değil; longitudinal prevalans artışı ekolojik-paralellik (nedensellik-değil) — tavan korunur.
- E4orf1 sekretuar-değil/reseptörü-yok; in-vivo doğrulama sınırlı; insan-deneysel-enfeksiyonu etik-dışı olduğundan doğrudan-kanıt yok — tavan korunur.
- PMID/registry-detay eksikleri TASLAK + K12f bırakıldı (K1); retraction taraması kısıtlı (K8) — tavan korunur.

## BAĞLANTILAR
- PMC4154092 (DoD kohort); PMC4517116 (derleme/bulaş-genel); PMC6435506 (Çin Han); PMC3405004 (meta-analiz, PMID TASLAK+K12f); PMID 23732656, 19786969, 26500839, 25450249 (doğrulandı); NCT01843959 (registry); DOI 10.1038/oby.2009.452, nature.com s41366-020-0536-4 / s41366-019-0321-4 / 0803748 (URL doğrulandı, PMID TASLAK+K12f).
- Not: Bu dosya yalnızca VA-175 serobank kaydıdır; ledger/Z-skoru/senteze dokunulmamıştır.
