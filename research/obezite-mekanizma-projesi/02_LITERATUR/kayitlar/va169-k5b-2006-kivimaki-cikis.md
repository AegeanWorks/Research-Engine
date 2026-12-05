# ÇALIŞMA KAYDI ŞABLONU

> Karşı-kanıt kaydı (va169-k5b): ÇIKIŞ-gradyanı vardiya-gündüz AYNISI + vardiya→gündüz-geçişte SAĞLIK-gradyanı YOK → tenure-uzadıkça kohort SAĞLIKLI-kalanlardan oluşur (tenure-paradoksu); süre–BMI eğimi maruziyet-birikimi + sağkalan-kompozisyonu karışımı.
> Europe PMC sorgusu (2026-11-04): TITLE_ABS:("shift work") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(selection OR "healthy worker" OR confounding) — bu kayıt sorgu-kümesinden seçildi (31 hit, 2 sayfa) ve PMID/DOI Europe PMC core-kayıt ile doğrulandı.

---

## KÜNYE
- **Başlık:** Prevalent cardiovascular disease, risk factors and selection out of shift work
- **Yazarlar / yıl / dergi:** Kivimäki M, Virtanen M, Elovainio M, Väänänen A, Keltikangas-Järvinen L, Vahtera J / 2006 / Scand J Work Environ Health 32(3):204–208
- **DOI / PMID:** 10.5271/sjweh.1000 / PMID 16804623 (Europe PMC core-kayıt ile doğrulandı 2026-11-04; yayıncı-PDF)
- **Tam metne erişildi mi:** evet (sjweh yayıncı-PDF tam metin; Tab 1–3 doğrulandı)
- **Supplement okundu mu:** hayır (Europe PMC/yayıncı kaydında ek dosya yok; tüm sayılar ana metin Tab 1–3 + metinden)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va169-k5b (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3z — insan, prospektif kohort AMA öz-bildirim maruziyet (çizelge anketi) + öz-bildirim boy-kilo/hastalık → zayıf; tek başına mekanizma kurmaz. Nihai kod ana oturum kararı.
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = gözlenen aralık (gerçek-dünya hastane-çizelgeleri: sürekli-gündüz / 2'li / 3'lü / sürekli-gece) ; insanda ölçülen aralık = aynı örneklem ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon seçilimi / dışarı-seçim + sağkalan-yanlılığı)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; süre-sürücü kartına ALEHTE veri)
- **Rakip model bağlantısı:** M-OBS (süre–BMI ilişkisinde seçici-yıpranma/tenure-kompozisyonu)

## TASARIM
- **Model sistemi:** insan popülasyonu; Finlandiya 21-hastane kadın-hemşireler; 20–63 yaş, bazal-yaş vardiya 41.1 (SD 9.5) / gündüz 45.3 (SD 8.6)
- **n:** toplam 7037 ; grup başına: vardiya 5038 (3'lü %81 + 2'li %15 + sürekli-gece %4) + gündüz 1999 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** prospektif 2–4 yıl (bazal 2000–2002 → izlem 2004); tek-grup (hemşire) sosyoekonomik-karıştırma tasarım-dışı
- **Maruziyet / müdahale:** bazal öz-bildirim prevalent-KVH (MI/anjina/hipertansiyon) + 4 risk (yüksek-tansiyon, yüksek-kolesterol, obezite BMI≥30, diyabet) ve risk-yükü (0/1/2/3-4) → (a) kurumdan-ayrılma, (b) kalanlarda vardiya→gündüz-geçiş
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** gündüz-çalışanları (çıkış-gradyanı vardiya-vs-gündüz etkileşim-testi); yaş-10'luk (10-year bands) ayarlı lojistik
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (a) kurumdan-ayrılma (işveren-kaydı; evet/hayır), (b) vardiya→gündüz-geçiş (izlem-anketi; kalanlarda) — ön-kayıt yok (K9)
- **Ölçüm yöntemi:** öz-bildirim boy-kilo (BMI≥30 obezite) + hekim-tanılı hastalık-kontrol-listesi (tıbbi-kayıt uyumu κ 0.73–0.80 atfı); SAS-lojistik, yaş-ayarlı OR + vardiya×risk-etkileşimi
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 — sonlanım kayması değerlendirilemedi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): (uygulanamaz — insan kohortu)

Hücre çalışması ise (§3.4): (uygulanamaz — insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal-yaş vardiya / gündüz | 41.1 ± 9.5 yıl | 45.3 ± 8.6 yıl | −4.2 yıl (vardiya DAHA GENÇ) | — | ANOVA p<0.0001 | Tab 1 + metin |
| Bazal obezite (BMI≥30) vardiya / gündüz | %9.6 (475/4941) / %8.5 (168/1975) | fark +1.1 pp | +13% göreli | yaş-ayarlı p=0.004 | Tab 1 |
| Bazal prevalent-KVH vardiya / gündüz | %9.1 / %11.6 | fark −2.5 pp | — | yaş-ayarlı p=0.74 (null) | Tab 1 |
| Bazal diyabet / HT / yüksek-kolesterol | %1.3/%14.2/%11.0 vs %2.0/%17.3/%14.2 | tümü vardiyada DÜŞÜK/eşit | — | p=0.12 / 0.54 / 0.87 (null) | Tab 1 |
| İzlemde kurumdan-ayrılma vardiya / gündüz | %23.6 / %22.8 | fark +0.8 pp | — | p=0.99 (null) | Tab 1 |
| Vardiya→gündüz-geçiş (kalanlarda) | — | %8.1 (261/3221) | — | — | Tab 1 |
| Kurumdan-ayrılma: vardiyalıda diyabet | referans diyabetsiz (1128/4858) | OR 1.83 (23/62) | — | GA 1.01–3.32 | Tab 2 |
| Kurumdan-ayrılma: vardiyalıda 3–4 risk-yükü | referans 0-risk (806/3472) | OR 2.21 (20/48) | — | GA 1.12–4.39 | Tab 2 |
| Kurumdan-ayrılma: vardiyalıda KVH / obezite / HT / kolesterol | referans | OR 1.04 / 0.93 / 1.14 / 1.06 | — | GA 0.80–1.36 / 0.72–1.19 / 0.93–1.40 / 0.83–1.35 (TÜMÜ null) | Tab 2 |
| Kurumdan-ayrılma: gündüzlüde diyabet / 3–4 risk / KVH | referans | OR 1.62 / 2.24 / 1.53 | — | GA 0.76–3.46 / 1.03–4.87 / 1.08–2.17 | Tab 2 |
| Vardiya×risk-etkileşimi (kurumdan-ayrılma) | — | KVH p=0.87; HT p=0.90; kol p=0.90; obezite p=0.25; diyabet p=0.72; 3-4-risk p=0.83 (TÜMÜ null) | — | — | metin |
| Vardiya→gündüz-geçiş: KVH / HT / kolesterol / obezite | referans | OR 1.15 / 1.04 / 0.89 / 0.88 | — | GA 0.74–1.81 / 0.71–1.53 / 0.57–1.41 / 0.56–1.38 (TÜMÜ null) | Tab 3 |
| Vardiya→gündüz-geçiş: risk-yükü 1 / 2 / 3–4 | referans 0-risk (189/2251) | OR 0.73 / 1.07 / 1.08 | — | GA 0.51–1.05 / 0.60–1.91 / 0.25–4.65 (TÜMÜ null) | Tab 3 |
| Vardiya→gündüz-geçiş: diyabet | 32 diyabetlide 0 geçiş | NA (modele girmedi) | — | — | Tab 3 + metin |
| Öngörü-geçerliği (risk-ölçümü): bazal-HT→insidan-KVH | — | OR 11.85 | — | GA 8.60–16.32 | metin |
| Öngörü-geçerliği: kolesterol→KVH / obezite→KVH | — | OR 1.68 / 2.39 | — | GA 1.13–2.50 / 1.61–3.54 | metin |

- **Dağılım ölçüsü:** % (Tab 1); yaş-ayarlı OR + %95 GA (Tab 2–3)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) giriş-obezite farkı SADECE +1.1 pp (%8.5→%9.6, p=0.004) ve vardiya 4.2 yıl DAHA GENÇ — ham kesitsel fark yaş-kompozisyonuyla KARIŞIK; gündüzde KVH/diyabet DAHA YÜKSEK (ham-ters)
- **Doz–yanıt (K4):** risk-yükü 0/1/2/3-4 ; monotonik KISMEN (kurumdan-ayrılmada 0→1→2 düz, 3-4'te SIÇRAMA 2.21) ; vardiya→gündüz-geçişte doz-yanıt YOK (0.73→1.07→1.08, tümü null)
- **Zaman seyri:** 2–4 yıl tek-izlem; BİRİKİM-hızı YOK — yalnızca ayrılma/geçiş-olasılığı
- **Etki büyüklüğü (standardize):** kurumdan-ayrılma 3-4-risk OR ~2.2 (HER İKİ kolda); vardiya→gündüz obezite OR 0.88 (null, GA geniş)
- **Dropout / kayıp veri:** bazal-yanıt %70 (15346/21938) + izlemde sağkalan-kohort %82 yanıt (9845/11976); kurumdan-ayrılanların izlem-çizelgesi BİLİNMİYOR (işveren-kaydında yok = ayrıldı) — geçiş-analizi SADECE kalan-yanıtlayanlarda (seçim-üstüne-seçim)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** figür yok; tüm sayılar Tab 1–3 + metinde (etkileşim-p'leri yalnızca metinde)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) En-hasta kesim KURUMDAN çıkıyor (3-4-risk OR 2.21 vardiyada + 2.24 gündüzde — KOL-EŞİT), (ii) vardiya→gündüz-GEÇİŞTE sağlık-gradyanı SIFIR (obezite 0.88 null; KVH 1.15 null; diyabet 0/32 geçiş), (iii) giriş-obezite farkı minik (+1.1 pp) ve yaş-karışımlı. Birlikte: uzun-tenure kohortu = kurumda-KALABİLEN sağlıklı-sağkalanlar → süre–BMI eğimi exposure+kompozisyon karışımı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Sağlıksız-vardiyalı gündüze-kaçar, kesitsel-fark SÖNER" GÖSTERMİYOR — geçiş-kanalı null (Tab 3). "Seçim-yoktur" da GÖSTERMİYOR — kurumdan-çıkış-kanalı GÜÇLÜ (Tab 2) ama kol-eşit olduğu için yazar "major-bias-unlikely" diyor; süre-analizleri KURUMDA-KALANLARLA yapıldığında sağkalan-yanlılığı SÜRER.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** prospektif-yön (+) ama öz-bildirim + tek-meslek/kadın + 2-4-yıl-tek-izlem + geçiş-analizi yanıtlama-koşullu; etkileşim-null'ları güçsüz-hücrelerle (3-4-risk n=48/36; diyabet-geçiş n=32) kırılgan
- **Ters nedensellik kontrolü (K7):** uygulanabilir KISMEN ; ayrıştırıcı veri var KISMEN — çıkış-YÖNÜ testi VAR (kurum-çıkışı +; çizelge-değişimi 0) ama tenure-katmanlı BMI-eğimi YOK
- **İnsana çeviri mesafesi:** doğrudan insan + tek-meslek (hemşire) SES-kontrolü tasarım-içi; ancak kadın/Fince-hastane evreni + öz-bildirim + 2000-04 dönemi (gece-çalışma rejimi-günümüzden farklı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Employees with several risk factors are more likely to leave an organization regardless of schedule. Health-related selection out of shift work is an unlikely source of major bias in shift-work–CVD research." + "Primary selection at entrance remains untested; overestimation possible if day-jobs rationed."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** kurum-çıkışı kol-eşitliği "major-bias" iddiasını destekler AMA (a) 3-4-risk/çıkış OR ~2.2 mutlak-kayıp büyük (tenure-kompozisyonu değişir), (b) geçiş-analizi yanıtlayan-kalanlarla koşullu (n=3221) + nadir-hücreler → "seçim-yok" güçlü-null DEĞİL (güç-sınırı yazar-beyansız)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** öz-bildirim hastalık/BMI (ölçüm YOK; κ-atfı genel-nüfustan); kurumdan-ayrılanların akıbeti BİLİNMİYOR (gündüze-mi/geceye-mi/emekliliğe-mi); geçiş-analizi izlem-yanıtlayan-kalanlarla koşullu; 2-4-yıl-değişken-izlem tek-nokta; tek-meslek/kadın
- **Seçim analizleri (kayıt zorunluluğu):** (i) entry-BMI: RAPORLANMIŞ — +1.1 pp (p=0.004) AMA vardiya −4.2 yıl-genç (yaş-karışımlı); (ii) exit-direction: RAPORLANMIŞ — ÇİFT-KANAL: kurum-çıkışı GÜÇLÜ/EŞİT (diyabet 1.83, 3-4-risk 2.21), çizelge-değişimi SIFIR (obezite 0.88 null); (iii) tenure: YOK (süre-katmanlı BMI-eğimi yok — süre-sürücüye doğrudan-süre kanıtı ÜRETMEZ); (iv) dropout: bazal %70 + izlem-koşullu; (v) etkileşim-null'ları nadir-hücre-kırılgan (3-4-risk 48/36; diyabet-geçiş 0/32)
- **İstatistik sorunları:** yaş-10'luk-kaba-ayar (kalıntı-karışma); çoklu-risk/çoklu-sonlanım düzeltmesiz; nadir-hücre GA'ları geniş (3-4-risk GA 1.12–4.39; geçiş-3-4-risk GA 0.25–4.65); etkileşim-testleri düşük-güçlü (p~0.25–0.90 null-güvencesiz)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Finlandiya-Çalışma-Çevresi-Fonu + Bilim-Akademisi (104891/105195/110451); çıkar-bildirimi yok
- **Tekrarlanabilirlik (K10):** bağımsız tekrar ___ ; etki büyüklüğü tekrarda ___ (ana oturum doldurur; aday: Taylor-Pocock-1972 eski-vardiyalı-yüksek-KVH tarihsel-kohortu — dönem-farklı, yön-karşıtı üçgenleme)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (sentez ekibi satır eşleştirecek)
- **Bu çalışmanın zayıflattığı iddia(lar):** süre-sürücü (duration-driver): (i) uzun-tenure = kurumda-kalabilenler (3-4-riskliler OR ~2.2 ile ÇIKMIŞ) → süre–BMI eğimi sağkalan-kompozisyonuyla ŞİŞER/YASSILAŞIR, (ii) vardiya→gündüz-sağlık-kaçışı null (0.88) → "tenure-uzadıkça-maruz-kalanlar" kohortu temiz-değil, (iii) giriş-farkı minik+yaş-karışımlı (+1.1 pp, −4.2 yıl) → kesitsel gradyanın tabanı KARIŞIK
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bøggild-Knutsson-1999 derlemesi (17-çalışma, ~1.4 risk + 4-null — seçim-hipotezi bağlamı); Taylor-Pocock-1972 (eski-vardiyalı-kohortu); Tüchsen-2006 + Yadegafar-2008 (Danimarka-süre/KVH çelişkili-sonuçlar — tenure-paradoksu adayları)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez ekibince) — tenure-katmanlı ÖLÇÜLMÜŞ-BMI eğrisi + kurum-çıkışlıların BMI-izlemi (kayıp-değil-maruziyet-sonlanımı)
