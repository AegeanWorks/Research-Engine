# ÇALIŞMA KAYDI — Trinh 2026, Norveç+Japonya pediatrik ayaktan antibiyotik serisi 2018–2023 (ITS)

> VA-162 / T246 tamamlayıcı: T246 omurgasındaki (ABD-ağırlıklı) serilere eklenir, onları tekrarlamaz — YENİ kesit: iki-ülkeli pediatrik ITS (Norveç ulusal kayıt + Japonya JMDC claims), geniş-spektrum kırılımı, Mart-2020 kesme noktası.

---

## KÜNYE
- **Başlık:** Paediatric outpatient antibiotic utilization patterns and use of healthcare services before, during and after the COVID-19 pandemic: interrupted time series analysis using data from Norway and Japan
- **Yazarlar / yıl / dergi:** Trinh NTH, Fukasawa T, Yanai T, Okura T, Takayama A, Sakai T, Reiakvam OM, Nordeng HME, Kawakami K / 2026 / J Antimicrob Chemother 81(7):dkag217
- **DOI / PMID:** 10.1093/jac/dkag217 / PMID 42313421 (PMCID PMC13276868; Europe PMC ile doğrulandı, 2026-11-04; OA)
- **Tam metne erişildi mi:** evet (PMC tam metin + Fig 1–3, Tab 1–2, Tab S2–S4 metin-içi özetleri)
- **Supplement okundu mu:** kısmen (ek Tab S1–S4 ve Fig S1–S9 ana metinde özetlendi; STROBE-ITS uyarlaması Ek S1; docx eki indirilip satır-satır okunmadı — ana Fig/Tab + ITS Tab 2 yeterli görüldü)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va162

## SINIFLANDIRMA
- **D kodu:** D9 (iki-ülkeli popülasyon ekolojik kesintili zaman serisi; bireysel reçete-sonuç eşleşmesi yok)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = ayaktan reçete dolumu/claim agregası (1000 çocuk-başına/ay) ; insanda ölçülen bireysel maruziyet aralığı = yok (alınan doz/süre bilinmiyor) ; oran = hesaplanamaz
- **İlgili katman(lar):** L8 (antibiyotik maruziyeti), L9 (erken-yaşam/gelişimsel pencere — 0–17 yaş, 0–1 ve 2–5 alt-kırılımlı), L7 (mikrobiyota — ölçülmedi, yalnızca zamanlama kapısı)
- **İlgili hipotez kartı/kartları:** H17 (antibiyotik maruziyeti — kart sonucu tekrar okunmadı)
- **Rakip model bağlantısı:** M-MB (pediatrik maruziyet-zamanlama ayağı); nedensellik kurmaz

## TASARIM
- **Model sistemi:** insan pediatrik popülasyonu; Norveç ulusal bağlantılı kayıtlar (Statistics Norway + Norveç Reçete Kaydı LMR + KUHR birinci-basamak) ve Japonya JMDC claims (büyük işletme sigortalıları + bakmakla yükümlüler); <18 yaş; yaş bantları 0–1 / 2–5 / 6–9 / 10–14 / 15–17 + cinsiyet
- **n:** 1.699.377 (Norveç) + 3.844.199 (Japonya) = ~5.5M çocuk; 1.235.424 dolum (Norveç, çocukların %32.4'ünde) + 18.288.406 claim (Japonya, %55.8); aylık 72 kohort (Oca-2018 → Ara-2023); kesme öncesi 26 + sonrası 45 zaman noktası
- **Süre:** 6 yıl aylık seri (2018–2023); kesme noktası Mart-2020 (pandemi ilanı)
- **Maruziyet / müdahale:** takvim dönemi + pandemi kesmesi (ITS: düzey + eğim değişimi, RR); ATC J01 sistemik antibakteriyeller; geniş-spektrum tanımı ESAC-Net (J01CR + J01DC/DD + J01F-erythromycin-haliç + J01MA)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel); kesme-öncesi düzey/eğim karşı-olgusal referans; quasi-Poisson + 4 Fourier terimi (2 harmonik, mevsimsellik), otokorelasyonda Newey–West
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (idari veri)
- **Birincil sonlanım (önceden belirlenmiş):** (i) antibiyotik reçete hızı (/1000 çocuk/ay), (ii) geniş-spektrum reçete hızı, (iii) geniş-spektrum oranı, (iv) önceki 7 günde bakteriyel tanı ile ilişkili reçete oranı + (sekonder) vizit hızları
- **Ölçüm yöntemi:** Norveç dispensed-dolum + Japonya claim; tanı: ICD-10 / ICPC-2 öncesi-7-gün (duyarlılık: 14-gün + gevşetilmiş tanım Tab S3); DDD kullanılmadı (pediatride uygunsuz — yazar gerekçesi)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; STROBE-ITS uyarlaması Ek S1; K9 kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Pediatrik ekolojik ITS — §3.1 D9.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Pandemi-öncesi reçete hızı, Japonya | 120–200 /1000/ay (stabil) | — | — | — | pre-trend RR ~0.99 (0.99–1.00) | Fig 1 + Tab 2 |
| Pandemi-öncesi reçete hızı, Norveç | 10–20 /1000/ay (stabil) | — | — | — | pre-trend RR 1.00 (1.00–1.01) | Fig 1 + Tab 2 |
| Düzey değişimi Mart-2020, Norveç genel | ref pandemi-öncesi düzey | RR 0.55 | −%45 | −%45 | %95 GA 0.45–0.67 | Tab 2 + Fig 1 |
| Düzey değişimi Mart-2020, Japonya genel | ref | RR 0.47 | −%53 | −%53 | %95 GA 0.41–0.55 | Tab 2 + Fig 1 |
| En keskin yaş düşüşü: Norveç 2–5y / Japonya 6–9y | — | RR 0.45 / RR 0.41 | −%55 / −%59 | — | GA 0.32–0.63 / 0.33–0.51 | Tab 2 |
| Eğim değişimi (rebound), iki ülke | — | RR ~1.02/ay | +%2/ay | — | Norveç 1.01–1.03, Japonya 1.02–1.03; 2023-sonu beklenen düzeye dönüş | Tab 2 + Fig 1 |
| Geniş-spektrum bazal payı: Japonya / Norveç | %65–70 / ~%10 | — | ~55–60 puan fark | — | pre-trend Norveç artıda (RR 1.00–1.01) | Tab 1 + Tab 2 + Fig 2 |
| Geniş-spektrum ORANI düzey değişimi, Norveç genel | ref | RR 1.20 (+%20) | +%20 | +%20 | GA 1.11–1.30, kalıcı (eğim ~1.00) | Tab 2 + Fig 2 |
| Aynı oran, Norveç 0–1y / 2–5y / 6–9y | — | RR 1.51 / 1.45 / 1.37 | +%51 / +%45 / +%37 | — | GA'lar Tab 2'de, anlamlı | Tab 2 |
| Aynı oran, Japonya genel | ref | RR 0.97 (−%3) | −%3 | −%3 | GA 0.95–0.98, eğim ~1.00 | Tab 2 + Fig 2 |
| Bakteriyel tanılı reçete oranı bazal: Norveç / Japonya | ~%50 / ~%65 | — | — | — | — | Fig 3 |
| Aynı oranda düzey değişimi: Norveç / Japonya | — | RR 0.90 / RR 0.95 | −%10 / −%5 | — | GA 0.88–0.92 / 0.93–0.97 | Tab 2 + Fig 3 |
| Pediatrik vizit hızı düzey değişimi: Norveç / Japonya | Norveç 200–300/1000/ay stabil | Norveç RR 1.28 (+%28) / Japonya RR 0.70 (−%30) | — | — | GA 1.04–1.58 / 0.63–0.77 | Tab S2 + Fig S6–S7 |
| Bakteriyel-tanılı vizit: Norveç / Japonya | — | RR 0.62 (−%38) / RR 0.64 (−%34) | — | — | GA 0.54–0.72 / 0.58–0.70 | Tab S2 + Fig S8–S9 |
| Tablo 1 (reçetelerin %90'ı): Norveç 10 molekül (geniş-spektrum yalnızca klindamisin %4.0) / Japonya 22 molekül (yarısı geniş-spektrum; örn. klaritromisin %19.0) | — | — | — | — | — | Tab 1 |

- **Dağılım ölçüsü:** ITS RR + %95 GA (quasi-Poisson, Newey–West); ham sayımlar idari tam-sayım
- **Baz değer (baseline) ve mutlak ölçek (K8):** Norveç ~15/1000/ay, Japonya ~160/1000/ay mertebesi — 10 kat ülke farkı (kültür/erişim farkı, doz değil)
- **Doz–yanıt (K4):** yok (maruziyet = dönem)
- **Zaman seyri:** tek keskin çukur Mart-2020; öncesi stabil, sonrası ~+%2/ay toparlanma; 2023-sonu beklenen bantta (Fig 1 dotted counterfactual)
- **Etki büyüklüğü (standardize):** düzey RR'ları büyük (0.45–0.55), ancak ekolojik; bireysel standart etki yok
- **Dropout / kayıp veri:** Norveç göç verisi yok (~<%1 net migrasyon, yazarlar ihmal edilebilir saydı); Japonya JMDC sigortalı-altkümesi (evrensel kapsamda akut pediatrik bakım-duyarlılığı düşük varsayımı); yazılmayan/alınmayan reçete yakalanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 fitted vs counterfactual (dotted) yakınsaması 2023; Fig 2 Norveç yüksek-kalori (küçük-yaş) geniş-spektrum persistansı; 14-gün bakış ve gevşetilmiş tanı duyarlılığı sonucu değiştirmiyor (~%70 Japonya / ~%50 Norveç, Tab S3)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Pediatrik ayaktan antibiyotik hızı iki ülkede de Mart-2020'de YARIYA indi (−%45 Norveç, −%53 Japonya) ve 2023'e kadar beklenen düzeye döndü. Bazal reçeteleme kültürü 10 kat farklıydı ama şok yanıtı paralel. Norveç'te dar-spektrum rejimde geniş-spektrum ORANI + %20 sıçrayıp kalıcı oldu (özellikle 0–5 yaş); Japonya'da zaten %70 olan geniş-spektrum oranı neredeyse oynamadı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel antibiyotik-obezite nedenselliği göstermez; 2020 çukuru "stewardship başarısı" değildir (vizit/enfeksiyon iletim çöküşü + bakım-arama değişimiyle karışık); Japonya-Norveç bazal farkı doz-farkı değil, reçeteleme-kültürü/erişim farkıdır; bakteriyel-tanı kodları gerçek etiyoloji değildir (kodlama yanlılığı, yazarlar uyarıyor).
- **Nedensellik etiketi (K6):** KORELE (kesintili ekolojik) · **Gerekçe:** karşı-olgusal projeksiyon var ama bireysel eşleşme yok; popülasyon zamanlama kapısını (Z1) test eder
- **Ters nedensellik kontrolü (K7):** uygulanır ama ayrışmaz — enfeksiyon insidansı (solunum virüs çöküşü) hem reçeteyi hem viziti düşürür; yazarlar "müdahale-dışı seküler trendler (ulusal kampanyalar) modele giremedi" diye şerh eder
- **İnsana çeviri mesafesi:** doğrudan pediatrik insan popülasyonu; doz-süre bilinmediğinden E4; JMDC'nin Japonya-geneli temsiliyeti kısıtlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** pandemi pediatrik reçetelemeyi "önemli ölçüde değiştirdi"; "sürdürülebilir stewardship gerekli"; bulaş-azalması + bakım-erişim değişimi doğal-deney olarak yorumlanıyor; tanı-destek araçları (point-of-care, delayed prescription) öneriliyor.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** düzey/eğim RR'ları iddia ile uyumlu (Tab 2); ancak "pandemi etkisi" atfı, yazarların kendi saydığı karıştırıcılar (ebeveyn davranışı, tele-sağlık artışı, mikoplazma pikleri, ulusal kampanyalar) nedeniyle nedensel değil, tanımlayıcı kalıyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** idari veri (yazılan-vs-doldurulan-vs-içilen ayrımı yok); tanı-kodu etiyoloji vekili (yanlış-sınıflama); JMDC seçilimi; Norveç göç paydası şişmesi (<%1); tek kesme noktası (Mayıs-2023 sonrası gevşeme modellenmedi).
- **İstatistik sorunları:** 2023-sonu izole aykırı pikler modelde tam yakalanamadı (yazarlar kesmeden uzak olduğu için etki tahminini bozmadığını savunuyor); yaş/cinsiyet alt-grup çokluğu (Tab 2'de ~50 RR, düzeltmesiz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Norveç Araştırma Konseyi + Pfizer Sağlık Araştırma Vakfı (yazar beyanı).
- **Tekrarlanabilirlik (K10):** JMDC + Norveç kayıtları kısıtlı-erişimli; kod *its2es* R paketiyle paylaşıldı; STROBE-ITS kontrol listesi Ek S1'de.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no yazılmadı — ana oturum hükmü)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yamamoto 2026 (OFID, ofag312 — Japonya ulusal politikalar ITS, 2016–19); Kitagawa 2026 (Spectrum, e02213-26 — Nara pediatrik panel+stewardship ITS).
- **Açtığı veri açığı:** bireysel doz-süre ve endikasyon-uygunluk bilinmiyor; veteriner tonajı YOK (evren tamamen beşerî-tıbbî pediatrik ayaktan); DDD yok (bilinçli olarak kullanılmadı).

---
- **Birim:** reçete dolumu/claim, 1000 çocuk-başına/ay (oran + geniş-spektrum oranı) · **Evren:** beşerî-tıbbî, pediatrik ayaktan (Norveç ulusal + Japonya JMDC) — veteriner YOK · **Dönüm yılı:** 2020-03 (ITS kesmesi: RR 0.55 Norveç / 0.47 Japonya; rebound ~+%2/ay, 2023'te beklenen düzeyde)
- **Arama damgası:** Europe PMC REST `TITLE_ABS:(antibiotic) AND TITLE_ABS:(consumption OR prescription OR sales) AND TITLE_ABS:(trend OR secular OR "time series")`, 2026-11-04; web tamamlayıcı.
