# ÇALIŞMA KAYDI — VA-164 (emzirme zaman-kapısı) · COUNTER-EVIDENCE (va164-k5a)

> Kural K1: VERİ bölümü sayılarla dolduruldu. Sibling kaydı — KURAL 3 bayrağı: sibling-null, kovaryat-ayarlı pozitifi ezer. İddia üretmez, ana oturum hükmeder.
> Sorgu damgası (Europe PMC REST + web, 2026-11-04): TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling). PROBIT/Colen yinelenmedi.

---

## KÜNYE
- **Başlık:** Improved estimates of the benefits of breastfeeding using sibling comparisons to reduce selection bias
- **Yazarlar / yıl / dergi:** Evenhouse E, Reilly S / 2005 / Health Serv Res 40(6 Pt 1):1781–1802
- **DOI / PMID:** 10.1111/j.1475-6773.2005.00453.x (Europe PMC doğrulandı 2026-11-04; PMC başlığında 2004.00453.x varyantı) / PMID 16336548 (PMCID PMC1361236)
- **Tam metne erişildi mi:** evet (açık erişim; Tablo 1–6 + metin okundu)
- **Supplement okundu mu:** hayır (ek dosya yok — Europe PMC hasSuppl N)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / counter-evidence-subagent (va164-k5a)

## SINIFLANDIRMA (öneri — ana oturum atar)
- **D kodu:** D-öneri (sibling sabit-etki / within-family first-difference, doğal-deney) · **Gerekçe:** 2,734 sibling çifti; between-tahmin ile within-tahmin doğrudan karşılaştırıldı
- **E kodu:** E-öneri · **Gerekçe:** kullanılan doz = herhangi-emzirme (evet/hayır) + süre (ay, braket-orta-nokta) ; insanda ölçülen aralık = ABD Add Health ergenleri (1994, doğum ~1976–1985) ; oran = n/a (gözlemsel)
- **İlgili katman(lar):** L-öneri (SES-seçilim/konfounding katmanı)
- **İlgili hipotez kartı/kartları:** H20-öneri (emzirme zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel pozitifliğin aile-SES seçilimi açıklaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; ABD National Longitudinal Study of Adolescent Health (Add Health) Wave 1 (1994), ulusal temsilî ergen örneklemi
- **n:** toplam 16,903 ergen (abstract); bilinen emzirme öyküsü 15,839 ; sibling 2,734 çift (sibling alt-örneklem 4,425 çocuk) ; diskordant ever/never 576 sibship, süre-diskordant 523 çift (%20.9) ; grup başına n/a (sürekli maruziyet)
- **Süre:** tek dalga ergenlik ölçümü (10–18 yaş; uzun-dönem etki sorusu)
- **Maruziyet / müdahale:** emzirme statüsü (evet/hayır) + süresi (ay; braketler 0–3, 3–6, 6–9, 9–12, 12–24, >24 — orta-nokta ile sürekliye çevrilmiş)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** hiç emzirilmemiş kardeşler (within-family); between-modellerde hiç emzirilmemiş çocuklar
- **Randomizasyon:** yok (gözlemsel + sibling doğal-deney) · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** 15 sonlanım (adiposite için: BMI + >85p overweight/at-risk + >95p overweight)
- **Ölçüm yöntemi:** boy-kilo (ergen/ebeveyn bildirimi, Add Health); CDC yaş-cinsiyet büyüme eğrileriyle persentil (yöntem); tablolarda OLS katsayısı
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohort)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** KARMA — ever/never + toplam süre (ay); EKSKLÜZİV vs parsiyel ayrımı YOK (Add Health formül/ek-gıda sormuyor; yazarlar açıkça belirtiyor)
- **SES işleme:** between-modellerde geniş kovaryat seti (doğum ağırlığı, doğum sırası, cinsiyet, ekstrakuriküler aktivite, gelir-ihtiyaç oranı, ebeveyn eğitimi, ırk/etnisite, ebeveyn astım/diyabet/alerji/kilo durumu; Tablo 4) + within-modelde AİLE SABİT ETKİSİ (paylaşılan tüm gözlenmeyen aile-çevre heterojenliğini diferansiyelle siler). Yazar sonucu: kovaryatlara rağmen between-pozitiflik within'de çöktü.
- **Sibling tasarımı:** EVET — family fixed-effects first-difference (denklem 1→3); tanımlama diskordant %20.9'a dayanır (288 çift biri-hiç, 235 çift farklı-süre; ortalama süre farkı 6.1–6.5 ay).

## VERİ  ⟵ *sayılar; yorum yok*

**Tablo 5 — süre (ay başına katsayı; OR olanlar logit):**

| Sonlanım | Between full | Between sibling | Within-FE | Kaynak |
|---|---|---|---|---|
| BMI (OLS) | −0.03 (0.006) bold | −0.03 (0.01) bold | +0.01 (0.03) ns — İŞARET DÖNDÜ | Tablo 5 |
| Overweight/at-risk (OR) | 0.98 bold | 0.98 bold | 1.01 (0.01) ns | Tablo 5 |
| Overweight (OR) | 0.98 bold | 0.99 ns | 1.00 (0.02) ns | Tablo 5 |

**Tablo 6 — statü (ever/never):**

| Sonlanım | Between full | Between sibling | Within-FE | Kaynak |
|---|---|---|---|---|
| BMI (OLS) | −0.41 (0.07) bold | −0.34 (0.16) bold | +0.40 (0.33) ns — İŞARET DÖNDÜ | Tablo 6 |
| Overweight/at-risk (OR) | 0.79 (0.03) bold | 0.87 (0.08) ns | 1.32 (0.21) bold — TERSİNE anlamlı | Tablo 6 |
| Overweight (OR) | 0.77 (0.04) bold | 0.88 (0.11) ns | 1.17 (0.25) ns | Tablo 6 |

**Diğer sayılar:**
| Sonlanım | Değer | Kaynak |
|---|---|---|
| Ham ortalama farkı ever vs never (full): BMI −0.77; overweight −0.030 | Tablo 3 |
| Between'de anlamlı sonlanım: 15'ten 10'u (full) / 9'u (sibling); within'de SADECE PVT kaldı | Tablo 5/6 + abstract |
| Spesifisite çapası PVT: between +1.95 (0.22) → within +1.68 (0.94) korundu (zeka etkisi yaşıyor, kilo etkisi ölüyor) | Tablo 6 |
| Diskordant yapı: 523 çiftin 288'inde biri-hiç (diğeri ort 5.8 ay), 235'inde farklı-süre (ort fark 6.5 ay) | Tablo 2 + metin |

- **Dağılım ölçüsü:** SE (parantez); yazar-bold eşiği %10 (bu kayıt "bold"u yazar-anlamlılığı olarak aktarır)
- **Baz değer (baseline) ve mutlak ölçek:** bilinen-öykülülerin %43.9'u emzirilmiş, ort süre 5.4 ay; emzirilenlerde BMI ham −0.77 farkı between-kovaryatla −0.41'e iner, within'de +0.40'a döner
- **Doz–yanıt (K4):** süre-sürekli (ay); between'de monotonik negatif eğim; within'de eğim SIFIRLANDI/TERSİNE DÖNDÜ (doz-etki yok)
- **Zaman seyri:** tek dalga (10–18 yaş); uzun-dönem sorusu, tekrarlı izlem yok
- **Etki büyüklüğü (standardize):** bildirilmedi; within-BMI nokta tahmini klinik sıfır-çevresi (+0.01/ay, +0.40 ever)
- **Dropout / kayıp veri:** %18.3 bilinmeyen emzirme öyküsü (görüşülen yetişkin anne değilse); analiz-dışı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (tablo-makale); 12/15 ham-fark between'de anlamlıydı (Tablo 3)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aileler-arası emzirme avantajı (BMI −0.41, overweight OR 0.77–0.79) aile-içinde yok oldu; süre-etkisi işaret değiştirdi, ever-etkisi overweight/at-risk'te TERSİNE anlamlı (OR 1.32) çıktı. 15 sonlanımın 14'ünde within-null; yalnızca zeka (PVT) yaşadı → obezite-koruması SES-seçilimi artefaktı deseni.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Emzirme kilo için zararlı" kanıtı değil — within OR 1.32 tek-hücre tersliği, yazarlarca "araştırılmalı anomali" bırakıldı; eş-zamanlı Nelson/Gordon-Larsen ve Anderson/Butcher/Levine sibling-modelleri ters DEĞİL düz-null buldu (yazarlar metinde not ediyor).
- **Nedensellik etiketi (K6):** KORELE (between) → NULL (within) · **Gerekçe:** paylaşılan aile-SES heterojenliği between-tahmini şişiriyor; within-FE onu siler silmez etki çöküyor/işaret değiştiriyor.
- **Ters nedensellik kontrolü (K7):** kısmen — düşük-doğum-ağırlığı kontrol edildi; prematüre-düşük emzirme örüntüsü between'de ayarlandı (Tablo 4: <5 lbs %8 vs %4).
- **İnsana çeviri mesafesi:** ABD 1976–1985 doğumlular, 1994 ergenliği; antropometri bildirime-dayalı; bugünkü formül kompozisyonuna genelleme sınırlı; bebeklik-değil ergenlik sonlanımı.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Neredeyse tüm between-korelasyonlar within-modelde anlamsızlaştı (tek istisna zeka). ... Deneysel-olmayan emzirme çalışmaları, ırk/etnisite/gelir/eğitim kontrol edilse bile bazı uzun-dönem faydaları abartıyor."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** within-örneklem küçük (güç) uyarısı yazarlarda var; ama nokta-tahmin çöküşü + işaret-dönüşü güç-tek-başına-açıklamasını aşıyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** eksklüzivite ayrımı yok (en kritik VA-164 açığı); antropometri ölçüm-değil bildirim; within-aile lehe-bias kalabilir (telafi-edici ebeveyn yatırımı, hatalı-sınıflama amplifikasyonu — yazarlar Discussion'da üç caveat olarak sayıyor); tek dalga.
- **İstatistik sorunlar:** yazar-bold eşiği gevşek (%10); within-SE'ler between'in ~2–5 katı (güç kaybı) — ancak Colen-patterniyle aynı yönde nokta-çöküş var; 15 sonlanım çoklu-test düzeltmesiz.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** AHRQ T32 HS00086 + NICHD P01-HD31921 (federal eğitim/araştırma fonu); sanayi fonu yok; COI beyanı yok.
- **Tekrarlanabilirlik (K10):** Colen & Ramey 2014 (NLSY sibling, aynı desen) + Nelson/Gordon-Larsen 2003 + Anderson/Butcher/Levine 2003 (ikisi de within-null; ters-yön YOK) ile yön-tutarlı; Hawkins 2019 Project Viva sibling-FE (PMID 30883194) aynı desenin üçüncü tekrarı adayı (bu kayda alınmadı, okunacaklarda).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: doz-yanıtlı koruyucu emzirme iddiası; between→within çöküşü + işaret-dönüşü)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hawkins SS ve ark. 2019 Child Obes (PMID 30883194, PMCID PMC6622557 — Project Viva sibling-FE, discordant-outcome OR'lar 0.97/0.94 ns); Metzger & McDade 2010 Am J Hum Biol (PMID 19693959, paywall — kütüphane erişimiyle doğrulanmalı); Nelson/Gordon-Larsen/Adair Add Health within-family (Epidemiology 2006 düzeltmeli).
- **Açtığı veri açığı:** eksklüziv-ay (exclusive-months) dozuyla sibling-tasarım bir arada yok (bu üçlü VA-164'ün ana boşluğu)
