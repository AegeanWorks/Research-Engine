# ÇALIŞMA KAYDI — Emmerich 2025, <24 ay ulusal yüksek weight-for-length serisi 2013–2023 (NHANES)

> VA-192 / T276 tamamlayıcı: Akinbami 2017 (PMID 28213608, 1976–2014, 6–23 ay) + Freedman 2017 WIC (PMID 27965380) kayıtlarına eklenir, onları tekrarlamaz.

---

## KÜNYE
- **Başlık:** Trends in Obesity-Related Measures Among US Children, Adolescents, and Adults
- **Yazarlar / yıl / dergi:** Emmerich SD, Fryar CD, Stierman B, Gu Q, Afful J, Ogden CL / 2025 / JAMA 333(12):1082–1084
- **DOI / PMID:** 10.1001/jama.2024.27676 / PMID 39946125 (PMCID PMC11826431)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin + Tablo 1–2; Europe PMC ile künye doğrulandı, 2026-11-04)
- **Supplement okundu mu:** evet (Supplement 1 yalnızca veri-paylaşım bildirimi, 15.7 KB; analiz eki yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192

## SINIFLANDIRMA
- **D kodu:** D9 (ulusal tekrarlı kesitsel antropometri serisi, ölçümlü; Akinbami 2017 kaydının 2013-sonrası devamı)
- **E kodu:** E1 · **Gerekçe:** mobil muayene merkezinde ölçülmüş rekümbent boy + ağırlık; protokol değişikliği yok; öz-bildirim yok
- **İlgili katman(lar):** L1 (fenotip), L9 (gelişimsel)
- **İlgili hipotez kartı/kartları:** S00.9 (çerçeve sorusu: bebek adipozitesi seküler trendi), H22 (doğum ağırlığı — doğrudan test etmez, zamanlama kapısı)
- **Rakip model bağlantısı:** M-DEV (test edilen gelişimsel zamanlama kolu); M-EBM dışı

## TASARIM
- **Model sistemi:** ABD sivil kurumsal-olmayan nüfus, 24 aydan küçük bebekler; NHANES 2013–14, 2015–16, 2017–Mar2020, Ağu2021–Ağu2023
- **n:** <24 ay ölçümlü: 609 (2013–14) ; 630 (2015–16) ; 852 (2017–Mar2020) ; 238 (2021–23) ; toplam analitik örneklem 41.449
- **Süre:** 4 kesitsel dalga, ~10 yıl
- **Maruziyet / müdahale:** takvim dönemi (seküler trend); eşik WHO ≥97.7 persentil (≈ +2z)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel seri); cinsiyet alt grup + ırk/Hispanik ayarlı model
- **Randomizasyon:** yok · **Körleme:** ölçüm standardize, analiz kör değil
- **Birincil sonlanım (önceden belirlenmiş):** yüksek weight-for-length prevalans trendi (lineer + kuadratik polinom regresyon, eşit-olmayan dalga aralığı hesaba katılarak)
- **Ölçüm yöntemi:** ölçülmüş rekümbent boy + ağırlık → WHO standardı ≥97.7 persentil
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel sürvey; K9 sonlanım kayması yok)

### Tasarım kontrol listesi
- NHANES örneklem ağırlıklı, karmaşık sürvey tasarımı (R survey + SUDAAN); yanıtsızlık ağırlıklandırması + nonresponse bias değerlendirmesi (2026-11-04 erişimli NCHS özetine atıf)
- Muayene yanıt oranı %68.5 (2013–14) → %25.6 (2021–23); 2021–23 tasarım değişikliği (ırk/Hispanik oversampling kaldırıldı)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 2013–14 | 2015–16 | 2017–Mar2020 | Ağu2021–Ağu2023 | Yıllık değişim | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|
| Yüksek weight-for-length, genel (WHO ≥97.7) | %8.1 (GA %5.8–11.1) | %8.9 (GA %6.8–11.4) | %7.7 (GA %5.3–10.8) | %8.1 (GA %4.5–13.2) | −0.04 puan/yıl (GA −0.53–0.44) | lineer p=.86 ; kuadratik p=.98 | Tablo 1 |
| Erkek | %8.2 (5.4–11.7) | %9.5 (6.5–13.4) | %9.3 (6.2–13.2) | %8.1 (3.3–16.2, güvenilmez-d) | −0.04 (−0.71–0.63) | p=.92 / .52 | Tablo 1 |
| Kız | %8.1 (4.4–13.4) | %8.2 (4.6–13.2) | %6.0 (3.2–10.1) | %8.1 (3.3–16.1, güvenilmez-d) | −0.04 (−0.78–0.70) | p=.92 / .49 | Tablo 1 |
| Bağlam: 2–5 yaş obezite (CDC ≥95.) | %9.4 (6.8–12.6) | %13.9 (11.6–16.5) | %12.7 (10.8–14.8) | %14.9 (11.9–18.3) | +0.50 (+0.11–+0.89) | p=.01 | Tablo 1 |

- **Dağılım ölçüsü:** %95 GA (ağırlıklı oran); n küçük dalgalarda GA geniş
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2013–14 %8.1; 2021–23 %8.1 — mutlak fark ~0 puan
- **Doz–yanıt (K4):** yok (dönem kategorik; lineer + kuadratik test null)
- **Zaman seyri:** 4 dalga; %7.7–8.9 bandında dalgalanma, monotonluk yok
- **Etki büyüklüğü (standardize):** kohort farkı sıfırdan ayrılamıyor
- **Dropout / kayıp veri:** ölçümü olmayanlar analiz dışı; ağırlıklandırma ile ele alınmış; 2021–23 bebek hücresi n=238 (en küçük)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** ayarlı modeller (cinsiyet, yaş, ırk/Hispanik) benzer sonuç verdi (metin); 2021–23 cinsiyete-özgü tahminler NCHS güvenilirlik standardını karşılamıyor (göreli GA genişliği >%130, dipnot d)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2013–14 → 2021–23 arasında <24 ay WHO ≥97.7 yüksek weight-for-length prevalansında anlamlı seküler trend YOK (%8.1 → %8.1). Akinbami 2017'nin 2014'te bıraktığı null seri, doğumdan başlayan 0–24 ay penceresinde ve pandemi-sonrası dalgayla 2023'e uzatılmış olarak doğrulanıyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Bebekte sorun yok" demiyor — %8.1 düzey halen mevcut; ayrıca aynı tabloda 2–5 yaş obezitesi +0.50 puan/yıl ARTTI (p=.01): plato 24. aydan sonra kırılıyor, bebek penceresi özgül.
- **Nedensellik etiketi (K6):** KORELE (trend null) · **Gerekçe:** tekrarlı kesitsel seri; bireysel nedensellik kurulamaz, popülasyon zamanlama kapısını (Z1/Z7) test eder
- **Ters nedensellik (K7):** uygulanır — bebek adipozitesi maternal/obezite ortamının sonucu olabilir; bu kayıt ayrıştırmaz
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu; çeviri mesafesi yok; ama 2021–23 yanıt oranı %25.6 → seçim yanlılığı uyarısı (yazarlar ağırlık + bias değerlendirmesi yaptı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Among children younger than 24 months, high weight-for-length did not change from 2013-2014 to August 2021-August 2023."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok; yazarlar yanıt-oranı düşüşünü ve BMI'nin yağlılığı doğrudan ölçmediğini sınırlılık olarak yazıyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** 2021–23 bebek hücresi küçük (n=238, GA 4.5–13.2); yanıt oranı %25.6'ya düştü (pandemi + tasarım değişikliği); cinsiyete-özgü 2021–23 tahminleri güvenilmez (dipnot d); tanım Akinbami'den farklı (≥97.7 persentil, 0–24 ay — doğrudan değil, tamamlayıcı pencere)
- **İstatistik sorunlar:** güç düşük — küçük artış dışlanamaz (yıllık değişim GA −0.53–+0.44); ırk/Hispanik alt grup serisi bebeklerde raporlanmamış (oversampling kaldırıldığı için)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Intramural CDC/NCHS; çıkar çatışması bildirimi yok
- **Tekrarlanabilirlik (K10):** Saif/Fryar/Ogden NCHS Health E-Stat 118 (Haziran 2026, DOI 10.15620/cdc/252451) aynı evrende 1971–1974 → 2021–23 tarihsel seriyi raporluyor (Ağu2021–23 %8.1 WHO / %7.4 CDC); WIC-PC serisi farklı düzeyde (%12 bandı) ama yön olarak plato ile uyumlu

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** S00.9 null seri (1112'yi tamamlar/uzatır; yeni satır no main session atar)
- **Bu çalışmanın zayıflattığı iddia(lar):** "bebek adipozitesi 2010 sonrası arttı" öncülü (S00.9-Ö1)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Saif NT ve ark. NCHS Health E-Stat 118 (2026) — tam tarihsel tablo; Chaparro CM ve ark. AJCN 2019 (PMID 31011750, paywall — LA County 0–4 yaş paket ayrıştırması, tam metin erişilince okunacak)
- **Açtığı veri açığı:** VA-192 (doğumdan itibaren kesintisiz ulusal seri + maternal-ayarlı prospektif bebek BMI/yağ kütlesi; NH Black alt grup serisi hâlâ eksik)
