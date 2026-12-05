# S01.22-L1 ARAMA KAYDI — Fruktoz malabsorpsiyon: doz-tabakalı prevalans + eşik-doz

> TUR-286 plan §2 L1. Tek sorgu, tekrarlanabilir. **Kural (bağlayıcı): figürler + supplementler, asla abstract.** Doz protokolleri ayrı sütun (15g / 25g / 35g / 50g / diğer); tek "prevalans" sayısı YOK (K12e ikame yasağı). H2-üretmeyenler ayrı not edilir.
> Bu dosya ARAMA kaydıdır; 3–9. aday satırları ön-elemedir, iddia üretmez. Hükme girecek her sayı için ayrı `2026-s01-22-*.md` Fig-kaydı (`99_SABLONLAR/calisma-kaydi.md`) gerekir.

## ARAMA KÜNYESİ

- **Tarih:** 2026-11-04
- **Veritabanı:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`)
- **Tam sorgu dizesi:** `TITLE_ABS:(fructose) AND TITLE_ABS:(malabsorption OR breath OR "hydrogen breath") AND TITLE_ABS:(prevalence OR dose OR threshold)`
- **Filtre:** `FIRST_PDATE:[2010-01-01 TO 2026-12-31]` (= 2010–2026)
- **Parametre:** `format=json&pageSize=100&resultType=core`
- **hitCount:** **61** (2026-11-04 çekimi, 61/61 başlık tarandı)
- **Kayıt:** `02_LITERATUR/kayitlar/2026-s01-22-L1-malabsorpsiyon-arama.md`
- **Plan:** `01_SORULAR/tur-286-fruktoz-malabsorpsiyon-s01-22-PLAN.md` §2-L1 (§1 Ö1/Ö2'yi test eder)

## DOZ-PROTOKOLÜ AYRIMI (havuzlama yok)

| Protokol | Bu aramadaki Fig-doğrulanmış örnek | Not |
|---|---|---|
| 15g fruktoz / 250 mL | Jung 2018 (PMID 29433301) Table 1 + Fig 2A-B + Fig 3A | Düşük-doz kolu; Ö2 alt-basamağı |
| 25g fruktoz / 250 mL | Jung 2018 (PMID 29433301) Table 1 + Fig 2C-D + Fig 3B | Eşik-adayı doz; 15g ile AYRI tutulur |
| 35g fruktoz / 300 mL, 5 saat saatlik | Wilder-Smith 2013 (PMID 23574302) Table 2 + Table 3 + Fig 1/Fig 3 | Büyük kohort; 25g ile birleştirilmez |
| 50g fruktoz / diğer (25g+50g karşılaştırmalı eski literatür, bu hit-listede Fig-doğrulanmadı) | Bu L1 setinde Fig-doğrulanmış 50g kolu YOK | Ayrı L1-tamamlayıcı veya K5b'de açılır; buraya taşınmaz |
| H2-üretmeyen / CH4-only | Ayrı satır (§H2-notu); prevalansa gömülmez | Eşik tanımına bağımlı (Tablo 3 varyantı) |

## TOP ADAYLAR (doz-tabakalı; 2'si Fig-doğrulandı, 7'si ön-eleme taslak)

| # | Çalışma (kısa) | n | Doz (Fig-kaynaklı / taslak) | H2 eşiği (Fig/Tab) | Doz-tabakalı pozitivite (Fig/Tab) | PMID / DOI | Durum |
|---|---|---|---|---|---|---|---|
| 1 | Jung 2018 — SIBO-dışı IBS vs asemptomatik kontrol (Asan, Kore) | 35 IBS + 35 kontrol (SIBO-negatif; 75g glukoz HBT ile 96/198 pozitif elendi — Fig 1 akış) | 15g/250 mL ve 25g/250 mL, ≥1 hafta arayla, kör (Methods "Study Protocol") | >20 ppm H2 VEYA >10 ppm CH4 VEYA >15 ppm H2+CH4 bazal-üstü sürdürülebilir, veya 3 saatte ≥3 ardışık örnekte ≥5 ppm sürdürülebilir artış (Methods "Measurements and Analysis") | 15g: IBS 7/35 (%20.0) vs kontrol 2/35 (%5.7), p=0.070 — 25g: IBS 16/35 (%45.7) vs kontrol 8/35 (%22.9), p=0.040 (Table 1) | PMID 29433301 / DOI 10.5056/jnm17044 / PMCID PMC5885730 | **Fig-doğrulandı (mini-ekstraksiyon §A)** |
| 2 | Wilder-Smith 2013 — 1372 ardışık FGID (IBS 212 / FD 606 / FB 109) | 1372 | Fruktoz 35g/300 mL su, 5 saat saatlik örnek; laktoz 50g ayrı gün (≥4 gün, randomize kör sıra) (Methods "Breath test protocol") | Ardışık 2 ölçümde bazal-üstü >20 ppm H2 veya >10 ppm CH4 (Methods); alternatif CH4 varyantları Table 3'te | Fruktoz-malabsorpsiyon: tüm FGID %44.7; IBS %42.4 / FD %41.6 / FB %41.8 — alt-grup farkı YOK (Table 2 + Fig 1). İntolerans %60.4, ikisi-birlikte %40.4 (Table 2) | PMID 23574302 / DOI 10.1111/apt.12306 / PMCID PMC3672687 | **Fig-doğrulandı (mini-ekstraksiyon §B)** |
| 3 | Berg 2014 — "Unclear abdominal discomfort: pivotal role" (JNM) | Büyük refere kohort (n Fig'den doğrulanacak) | Doz tam-metin Methods/Tab 1'den doğrulanacak (taslak; bu satır hükme girmez) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | Prevalans Fig/Tab okunmadan yazılmaz (taslak aday) | PMID 24840375 / DOI 10.5056/jnm.2014.20.2.228 / PMCID PMC4015196 | Taslak — ayrı Fig-kaydı gerekir |
| 4 | Wilder-Smith grubundan prospektif "Symptomatic fructose malabsorption in IBS" (UEG J) | Prospektif IBS kohortu (n Fig'den doğrulanacak) | Doz tam-metin Methods'tan doğrulanacak (taslak) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | Semptomatik-malabsorpsiyon ayrımı için aday; sayı Fig'den girilecek | PMID 24918018 / DOI 10.1177/2050640614521124 / PMCID PMC4040818 | Taslak — ayrı Fig-kaydı gerekir |
| 5 | Prospektif çok-merkezli IBD'de fruktoz-malabsorpsiyon prevalansı | IBD kohortu (n Fig'den doğrulanacak) | Doz tam-metin Methods'tan doğrulanacak (taslak) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | IBD-alt-grup prevalansı için aday; S01.22 dışı popülasyon, köprüye yazılmaz | PMID 32516791 / DOI 10.1159/000507851 | Taslak — ayrı Fig-kaydı gerekir |
| 6 | TK et al. 2012 — Obez Afro-Amerikanlarda yüksek FM + düşük karaciğer-yağı | Obez Afro-Amerikan kohortu (n Fig'den doğrulanacak) | Doz tam-metin Methods'tan doğrulanacak (taslak) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | BMI/karaciğer-yağı köprüsü (S01.20 falsifikatör hattı Ö4); sayı Fig'den girilecek | PMID 23529994 / DOI 10.1080/07315724.2012.10720445 | Taslak — Ö4/Falsifikatör adayı |
| 7 | Jones/Gibson hattı 2013 — Primer FM'li çocuklarda obezite prevalansı DÜŞÜK (multisenter retrospektif) | Pediatrik FM kohortu (n Fig'den doğrulanacak) | Doz (pediatrik protokol) tam-metin Methods'tan doğrulanacak (taslak) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | Obezite-null yönü (Ö4 destek); sayı Fig'den girilecek | PMID 23625781 / DOI 10.1111/j.2047-6310.2013.00163.x | Taslak — Ö4 adayı |
| 8 | Major 2017 — Kolon-distansiyona aşırı-duyarlılık, aşırı gaz-üretimi DEĞİL (Gastroenterology) | IBS + sağlıklı (n Fig'den doğrulanacak; ~40g fruktoz + MRI/gaz) | Doz tam-metin Methods/Fig 1'den doğrulanacak (taslak) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | Semptom↔gaz ayrışması (Ö3 köprüsü); sayı Fig'den girilecek | PMID 27746233 / DOI 10.1053/j.gastro.2016.09.062 | Taslak — Ö3 mekanizma-köprü adayı |
| 9 | Tuck 2021 — Fruktoz-intoleransı malabsorpsiyonla ilişkili DEĞİL (fonksiyonel GI) | Fonksiyonel GI kohortu (n Fig'den doğrulanacak) | Doz tam-metin Methods'tan doğrulanacak (taslak) | Eşik tam-metin Methods'tan doğrulanacak (taslak) | İntolerans≠malabsorpsiyon (Ö3/Ö4 aleyhte); sayı Fig'den girilecek | PMID 33844393 / DOI 10.1111/nmo.14150 | Taslak — K5 ile birlikte okunacak |

> 3–9. satırlar YALNIZCA önceliklendirme içindir; `VERİ` sayılmaz. Yazar cümleleri (abstract) "YAZAR İDDİASI"na bile bu dosyada girilmez — ilgili Fig-kaydının bölümüdür.

## §A — MİNİ-EKSTRAKSİYON #1: Jung 2018 (PMID 29433301)

- **Hangi Fig doz-tabakalı pozitiviteyi tutar:** **Table 1** (15g ve 25g satırları ayrı; onset/peak H2-CH4 + semptom satırlarıyla aynı tablo) + **Fig 2** (H2 eğrileri: A=15g kontrol, B=15g IBS, C=25g kontrol, D=25g IBS) + **Fig 3** (AUC H2/CH4 means±SE: A=15g, B=25g). **Fig 1** = katılımcı akışı (220 HBT → 198 glukoz → 96 SIBO-pozitif elendi → 42 IBS + kontrol havuzu → dropout sonrası 35+35).
- **n:** IBS 35 (IBS-C 10 / IBS-D 18 / IBS-M 7), kontrol 35; yaş/cinsiyet eşleştirilmiş (Table 1: p=0.810 cinsiyet, p=0.160 yaş). Analiz-dışı: 7 IBS + SIBO-pozitif 2 kontrol + 9 dropout (Fig 1).
- **Sayılar (Table 1'den):** 15g-pozitif IBS 7/35 (%20.0), kontrol 2/35 (%5.7), p=0.070; 25g-pozitif IBS 16/35 (%45.7), kontrol 8/35 (%22.9), p=0.040. Aynı Table 1'de 25g-semptom farkları (IBS vs kontrol): abdominal-ağrı %28.6 vs %0 (p<0.01), kramp %11.4 vs %0 (p=0.020), şişkinlik %40.0 vs %14.3 (p=0.020), dolgunluk %37.1 vs %14.3 (p=0.030), hazımsızlık %14.3 vs %0 (p=0.020), diyare %22.9 vs %2.9 (p=0.010), flatulans %51.4 vs %20.0 (p<0.010). IBS-alt-tipine göre semptom farkı YOK (15g p=0.200; 25g p=0.870 — Results metni, Tablo-dışı).
- **Eşik ve gaz:** Yukarıdaki H2/CH4 tanımı (Methods). Metan-üretici her grupta 2/35 (%5.7) her iki dozda (Table 1, iki doz satırında aynı). AUC semikantitatif, pozitiflik-tanımında kullanılmadı (Methods).
- **Bizim yorum (kısa, hüküm değil):** Doz-yanıt Ö2 ile uyumlu yön (15g %20→25g %45.7 IBS'te); ancak n=35/kol, tek-merkez Kore, 25g-kontrol pozitivitesi %22.9 tavanında. Alt-tip ayrışması yok. S01.22-hükmüne tek başına girmez; Wilder-Smith 35g + K5-null ile birlikte okunur.

## §B — MİNİ-EKSTRAKSİYON #2: Wilder-Smith 2013 (PMID 23574302)

- **Hangi Fig doz-tabakalı pozitiviteyi tutar:** **Table 2** (fruktoz/laktoz × intolerans / malabsorpsiyon / ikisi-birlikte; IBS/FD/FB alt-satırları) + **Fig 1** (alt-grup intolerans prevalans çubukları) + **Table 3** (malabsorber-içi gaz-dağılımı, n=613 fruktoz) + **Fig 3** (malabsorberde diyare vs konstipasyon). **Fig 2** = test-sırası semptom insidansı (provokasyon profili, prevalans değil).
- **n:** 1372 FGID (IBS 212 [IBS-C 37 / IBS-D 67 / IBS-M 94 / IBS-u 14], FD 606 [ppd 368 / eps 238], FB 109; kalanı Rome-III-alt-dışı FGID — Table 1). Kuzey-Avrupa %76, Akdeniz %19.
- **Sayılar (Table 2'den, fruktoz 35g):** intolerans %60.4 / malabsorpsiyon %44.7 / ikisi-birlikte %40.4 (tüm FGID). Alt-grup malabsorpsiyon: IBS %42.4, FD %41.6, FB %41.8 — fark YOK. Yalnız-malabsorpsiyon (intolerans-negatif) %4.3; yalnız-intolerans (malabsorpsiyon-negatif) %20.0 (Results metni + Table 2). Diyet-sonucu: intoleranlarda 6–8 hf adequate-relief %84 (fruktoz), malabsorpsiyon-birlikteliğinde %86 — malabsorpsiyon relief'i öngörmez (Results "Outcome").
- **Eşik ve H2-notu (Table 3, n=613 fruktoz-malabsorber):** H2+CH4− %29.0 / H2+CH4+ %66.8 / H2−CH4+ %4.1 (standart >20/>10 eşiği). Alternatif CH4>20 artışta H2−CH4+ %1.2; bazal>3 ppm tanımında %18.0 — "non-producer" oranı tanım-bağımlı. Ek: ilk-60-dk erken-yükselme ("early rise") fruktozda %12.9 (Results). 3-saat kesiti kullanılsaydı intoleransların %16'sı negatife dönerdi (fruktoz) — 5-saat protokolü notu (Discussion).
- **Bizim yorum (kısa, hüküm değil):** Ö1 (yüksek-dozda yüksek pozitivite) ile uyumlu; ama kritik ayrışma: klinik FGID semptomları test-sırası indüklenen semptomlarla korele (r=0.34–0.51), malabsorpsiyonla DEĞİL (Abstract+Results). Bu, Ö3'ün (semptom öngörür, mekanizma öngörmez) çekirdek Fig-kanıtıdır; K5-null (Tuck 2021) ile birlikte okunmalı.

## H2-ÜRETMEYENLER NOTU (ayrı)

- Jung 2018: metan-üretici 2/35 (%5.7) her grupta, iki dozda sabit (Table 1) — CH4-ölçümsüz tasarımda bu ~%6'lık dilim yanlış-negatif tavanıdır.
- Wilder-Smith 2013: CH4-only oranı eşik-seçimine bağlı %1.2–%18.0 aralığında oynar (Table 3); standart eşikte %4.1. "H2-negatif = malabsorpsiyon-yok" yazılamaz (plan §8 riski).
- Kural: H2-negatiflik ayrı sütunda tutulur; prevalans-paydasından düşülmez, tavan-düzeltmesi yapılmaz (yorum Fig-kaydına aittir).

## ARAMA-SAĞLIK NOTU

- 61 hitin ilk-25'ten sonrası (26–61) aynı başlık-havuzunun devamıdır; doz-dışı (HFCS-epidemiyoloji, GI-fizyoloji derlemeleri) başlıklar elendi, yukarıdaki 9 aday S01.22-önceliklidir (doz / semptom-alım ayrışması / BMI-falsifikatör).
- Klasik eşik-literatürü (Rumessen & Gudmand-Høyer 1986 25g/50g; Rao 2007 normal-bağırsak kapasitesi; Gibson 2007 derlemesi) bu sorgunun başlık-filtresine takılmaz — 2010-öncesi oldukları için plan-dışıdır; ihtiyaç olursa K5b-test-geçerliği dalgasında sitasyon-madenciliğiyle (Jung/Wilder-Smith kaynakçaları) açılır, bu L1 dosyasına eklenmez.
- Supplement kontrolü: Jung ve Wilder-Smith PMC tam-metinlerinde ek-tabla (Table S1 Wilder-Smith) tarandı; doz-eşiğini değiştiren ek-bulgu yok (detay ilgili Fig-kaydına).

## SONRAKİ ADIM (bu dosyada uygulama yok)

- Dalga-A/L2 (`breath + symptom/intake/BMI`) ve Dalga-B/K5-K5b (AYRI geçiş, adversarial brifingli) bu dosyaya KARŞITIRILMAZ.
- Sıradaki Fig-kayıtları: `2026-s01-22-L2-*.md` (semptom-alım/BMI ayrışması), sonra K5/K5b; en son ana-oturum S01.22-hükmü + VA-188 notu.
