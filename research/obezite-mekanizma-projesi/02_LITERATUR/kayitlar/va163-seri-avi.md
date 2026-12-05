# ÇALIŞMA KAYDI — va163-seri-avi (T408 VA-163: kesintisiz-sezaryen-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (sezaryen-hızı × obezite/BMI × zaman-serisi, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).

---

## KÜNYE
- **Başlık:** Kesintisiz sezaryen-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T408 VA-163)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; bulunan seri + adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, 6/6 bulundu)
- **Tam metne erişildi mi:** kısmi (Mekonnen 2025 tam-metin gövde + Tab 1–4 PMC11919740 üzerinden okundu, Figürler yeniden-digitize edilmedi; diğer adaylarda yalnızca özet/başlık → TASLAK)
- **Supplement okundu mu:** hayır (Mekonnen Europe PMC core `hasSuppl: Y`; Tab S1/S2 açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T408 VA-163 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — arama kaydı; Fig/Tab yeniden-digitize edilmedi, hüküm üretilmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; VA-163 sezaryen ekseni)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core/lite) + web araması (kota nedeniyle düştü, aşağıda); damga tarihi 2026-11-06
- **n:** ana sorgu 1281 isabet (core); ilk 100 başlık çekildi, tamamı tarandı; tamamlayıcı TITLE sorgusu 5 isabet
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(cesarean OR caesarean OR "c-section") AND TITLE_ABS:(trend OR rate) AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 42641651, 41719854, 42721572, 39967282, 38857621, 40780399 — 6/6 bulundu) + tamamlayıcı TITLE sorgusu + bulunan seride tam-metin gövde okuma (PMC11919740, is-retracted=no, status=released)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) sezaryen hızı/oranı + obezite/BMI EŞ-ZAMANLI ölçümü, (b) ≥2 zaman noktası Fig/Tab (kesintisiz seri: ulusal-kayıt, perinatal-registry, claims, ITS), (c) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (d) tek-maruziyet-pencereli kohortlar (maruziyet→obezite/sezaryen) SERİ SAYILMAZ, (e) BMI kolu taşımayan sezaryen-tekil seriler SERİ SAYILMAZ
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + bulunan seride tam-metin gövde + Tab 1–4 okuma (Fig 2/3 açıklamaları gövdeden; yeniden-digitize YOK) + PMID Europe PMC doğrulaması; Fig açılmadı kuralı gereği figür-hücresi taşınmadı
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam) | — | 1281 kayıt (2026-11-06 Europe PMC REST, core) — 100 başlık çekildi, üç-kavram + seri-sinyali taşıyanlar aşağıda | — | — | — | Europe PMC REST (hitCount=1281) |
| Uygun kesintisiz-sezaryen-obezite-serisi (≥2 zaman + sezaryen-hızı + BMI eş-ölçümü) | beklenen ≥1 | 1 BULUNDU: Mekonnen ve ark. 2025, Victoria-Avustralya perinatal-registry 2010–2019 (PMID 39967282, PMCID PMC11919740, açık-erişim, doğrulanmış; is-retracted=no) | — | — | — | tam-metin gövde + Tab 1–4 (Fig 2/3 açıklamaları) |
| Seri-1 tasarım/K8-çerçeve | — | Kaynak 778.988 doğum (Victoria 2010–2019); BMI-verisi eksik 50.645 (%6,5) hariç; final n=219.950 düşük-risk primipar (20–34y, singleton, sefalik, 37–41hf, malprezentasyon hariç); 10 yıllık yıllık noktalar | — | — | — | gövde §2–3 + Fig 1 akış |
| Seri-1 sezaryen trendi | 2010 %27,6 | 2019 %33,2 (dönem toplamı 65.290/219.950 = %29,7 [%95 GA 29,5–29,9]; unplanned 51.725 [%23,5] + planned 13.565 [%6,2]) | +5,6 puan | +%20 relatif | — | gövde + Fig 2 |
| Seri-1 BMI-tabakalı sezaryen (kesitsel gradyan) | normal kilo %25,8 (30.458/118.068) | underweight %21,1 (2.720/12.912); overweight %33,1 (17.984/54.378); obez %40,8 (14.128/34.592); p-trend<0,001. AOR (Model 4, tam-ayarlı): overweight 1,46 (1,42–1,50); obez 2,05 (1,98–2,11); unplanned'da 1,46/2,04 | obez−normal +15,0 puan | — | GA yukarıda (Tab 2) | Tab 1 + Tab 2 |
| Seri-1 PAF (kombine yük) | — | Overweight %6,3 + obezite %7,9 = kombine %14,8 (9.219 önlenebilir vaka); unplanned kombine %15,1; planned kombine %9,6 (planned'da overweight RR 1,16 [0,97–1,38] NS) | — | — | RR/GA Tab 3'te | Tab 3 |
| Seri-1 EŞ-ZAMANLI trend ayrışması (figür-düzeyi bulgu) | obezite-prevalansı %15,5 → %17,8 (+%14,8 relatif); overweight %24,5 → %26,0 (+%6) | sezaryen-içi obezite %21,2 → %23,6 (+%11,3); sezaryen-içi normal %46,8 → %46,7 + overweight %27,8 → %27,7 SABİT. Yıl-etkisi OR 1,024 (1,021–1,028) → overweight+obezite ayarlı 1,023 (1,020–1,026) → tam-ayarlı 1,019 (1,015–1,022). Yıllık PAF sabit | yıl-OR'da sönme ~0,001 | — | GA Tab 4'te (Fig 3 + Tab S2) | Fig 2 + Tab 4 + gövde §3–4 |
| En yakın aday-2 (BMI-trend + sezaryen-bağlantı, TASLAK) | — | Chen ve ark. 2026 (PMID 42641651, doğrulanmış; abonelik-duvarı): ABD vital-istatistik 2016–2023; düşük-risk adequate-GWG n=6.741.787; prepregnancy overweight AAPC 2,6 (%95 GA 2,1–3,2), obezite AAPC 3,6 (2,9–4,4); primer-sezaryen aRR obez 1,57 (1,56–1,58), klas-III 2,01 (1,99–2,02). Sezaryen-HIZ trendi yıl-yıl Fig YOK | — | — | GA/p yukarıda (özet; Fig yok → TASLAK) | özet (BMI-trend + kesitsel bağlantı; eş-seri değil) |
| En yakın aday-3 (Robson-seri + BMI kovaryat, TASLAK) | — | Begum ve ark. 2026 Queensland (PMID 41719854, doğrulanmış; abonelik): 642.857 gebelik 2007–2017; toplam CS %33,3 → %34,4 (stabil); BMI≥30 RG2'de IRR 1,24; midwife-led bakım CS'yi düşürür (IRR 0,83–0,95). BMI yıllık eş-seri Fig YOK | +1,1 puan | — | IRR'ler özet (TASLAK) | özet (Robson-seri; BMI kolu kovaryat) |
| En yakın aday-4 (tek-merkez Grup-1 seri, TASLAK) | — | McGowan ve ark. 2026 Galway (PMID 42721572, doğrulanmış; abonelik): Grup-1 Robson n=4.523, 2014–2023; CS %13,5 → %18,6 (p<0,01); BMI OR'ları 1,55 (25–29,9) → 2,47 (≥40). BMI yıllık eş-seri Fig YOK | +5,1 puan | +%38 relatif | p/OR özet (TASLAK) | özet (tek-merkez seri; BMI kolu kovaryat) |
| En yakın aday-5 (BMI-tabakalı ITS, TASLAK) | — | Atwani ve ark. 2025 ARRIVE-ITS (PMID 38857621, doğrulanmış; abonelik): BMI<40 n=2.051.050 vs BMI≥40 n=71.217 (ABD doğum-sertifikası 2015–2021); 39hf indüksiyon↑ iki kolda; sezaryen↓ yalnızca BMI<40'ta, BMI≥40'ta NS. Obezite-PREVALANS trendi YOK | — | — | aIRR özet (TASLAK) | özet (kesintili seri; üçlüye girmez) |
| En yakın aday-6 (özel-popülasyon, TASLAK) | — | Diwan ve ark. 2025 Kenya WLWH (PMID 40780399, doğrulanmış; abonelik): n=1.190; obez ppBMI iki-katına (2008–2017); GWG z+1 → acil-CS aRR 1,35 (1,03–1,82). Sezaryen-HIZ serisi YOK | — | — | GA özet (TASLAK) | özet (özel kohort; eş-seri değil) |
| Tamamlayıcı TITLE sorgusu (ekolojik seri yakalama) | — | `TITLE:(cesarean OR caesarean) AND TITLE:(trend OR rate) AND TITLE:(obesity OR BMI)` → 5 isabet (2026-11-06, lite): Root 2026 klas-III BMI-kohortu (PMID 42112948, PMC13674836, açık-erişim — kohort, seri DEĞİL); Minsart 2014 Cibuti kesiti; Suidan 2012; Weiss 2004 — üçü de kesit, ekolojik eş-seri YOK | — | — | — | Europe PMC REST (hitCount=5) |
| Aleyhte-veri (Seri-1 içi, tam-metin) | — | (a) Yıl-etkisi BMI-ayarında sönmüyor: 1,024 → 1,023 (Tab 4); (b) planned sezaryende overweight null: AOR 1,18 (0,99–1,41) (Tab 2); (c) sezaryen-içi BMI karması sabit (normal ~%46,7, overweight ~%27,7) (Fig 2); (d) yazarlar: trend "not fully explained", pratik/talep faktörleri gündemde (gövde §4) | — | — | GA'lar tablolarda | Tab 2 + Tab 4 + Fig 2 + gövde |
| PMID doğrulama | 6/6 bulundu | 42641651, 41719854, 42721572, 39967282, 38857621, 40780399 — Europe PMC EXT_ID ile doğrulandı; Mekonnen'de geri-çekilme bayrağı YOK (custom-meta is-retracted=no, status=released); diğer kayıtlarda retraction alanı yok | — | — | — | Europe PMC REST 2026-11-06 |
| Tamamlayıcı web araması | — | `Mekonnen Victoria 2010-2019 obesity cesarean rate trend PAF` (fast, 2026-11-06) + ana-sorgu tamamlayıcısı — SAĞLAYICI KOTASI (429, iki deneme) nedeniyle çalıştırılamadı; web-tekil aday doğrulanamadı | — | — | — | web (2026-11-06, kota-hatası; tekrar gerekli) |

- **Dağılım ölçüsü:** oranlar %95 GA ile (Tab 1, Tab 2, Tab 4); Figürler yeniden-digitize edilmedi (gövde + tablo sayıları; D4 tavan)
- **Baz değer (baseline) ve mutlak ölçek (K8):** KURULDU (Seri-1): baz 2010 sezaryen %27,6 + payda (VPDC yıllık doğumlar; analiz-n 219.950/10-yıl) + mutlak (65.290 CS; kombine-PAF 9.219 vaka). KISMİ: yıllık payda-hücreleri Fig 2'de (yeniden-digitize edilmedi)
- **Doz–yanıt (K4):** seri-dışı kesitsel gradyan: %21,1 → %25,8 → %33,1 → %40,8 (p-trend<0,001); popülasyon-seri doz-yanıtı değildir
- **Zaman seyri:** 10 yıllık yıllık noktalar (2010–2019); joinpoint/kesinti YOK, monotonik artış; PAF-yıllık sabit (Fig 3 + Tab S2 — S2 açılmadı)
- **Etki büyüklüğü (standardize):** hesaplanmadı
- **Dropout / kayıp veri:** %6,5 BMI-eksik (50.645/778.988) + malprezentasyon-hariç düşük-risk seçimi (seçim yanlılığı notu); Fig 2/3'ün yıl-hücre sayıları taşınmadı (figür-kuralı)
- **Raporlanan ama tabloda olmayan veriler:** Fig 2 yıllık-hücreleri + Fig 3 yıllık-PAF değerleri (Tab S2'de; açılmadı) taşınmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında üç-kavramlı kesintisiz eş-seri = 1 BULUNDU (Mekonnen 2025, Victoria 2010–2019): 10-yıllık sezaryen-hız trendi (%27,6 → %33,2) + BMI-tabakalı ölçüm + PAF + yıl-etkisi ayarlaması BİR ARADA Fig/Tab düzeyinde. VE bu seri, obezite-artışının sezaryen-artışını açıklamadığını gösteriyor: yıl-OR BMI-ayarında 1,024 → 1,023 (neredeyse sabit), yıllık-PAF sabit, sezaryen-içi BMI karması sabit.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** bulunma = "obezite sezaryeni sürüklüyor" DEĞİLDİR — seri tam tersi fren verir (trend BMI'dan bağımsız sürüyor). PAF %14,8 "önlenebilir vaka" olarak OKUNAMAZ (yazarların kendi kısıtı: "PAFs are theoretical"). BMI ilk-antenatal vizitte ölçülüyor (2010'da ~13 hf → 2019'da ~10 hf kayması) — gebelik-öncesi BMI değildir. Tek eyalet (Victoria) + düşük-risk primipar seçiminden ulusal/genel popülasyona genelleme yapılamaz.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ekolojik + kohort karışımı zaman-serisi; birey-düzeyi nedensellik kurulamaz; hüküm ana oturumdadır
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: planlı/plansız ayrımı var ama R2b/R4b (pre-labour) ayrımı YOK; endikasyon değişkeni eş-seride taşınmadı
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon verisi (registry); doz/mekanizma yok; düşük-risk primipar diliminden genel obstetrik popülasyona taşıma ana oturumda yapılır

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Mekonnen ve ark.: overweight+obezite sezaryenlerin ~1/7'sinden sorumlu (kombine PAF %14,8) ancak artış trendine "not enough insight / not fully explained"; preconception kilo-eğitimi önerisi. Chen/Begum/McGowan/Atwani/Diwan özet-hükümleri bu kayda taşınmadı (TASLAK — Fig açılmadan uyum hükmü verilemez).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** PAF hesabı kendi paydasında tutarlıdır (Tab 3) ancak "9.219 önlenebilir vaka" teoriktir (yazarların kendi beyanı); trend-açıklamazlığı Tab 4 + Fig 3 ile desteklidir; preconception-eğitim önerisi veriden değil yorumdan gelir.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük kesit; ana sorgu 1281 isabetin yalnızca ilk-100 başlığı çekildi (100-sonrası kaçırma riski); web tamamlayıcısı kota-hatasıyla düştü (tekrar gerekli); Figürler yeniden-digitize edilmedi (D4 tavan); Tab S1/S2 açılmadı (hasSuppl=Y); Seri-1: BMI ilk-vizit ölçümü (gebelik-haftası kayması 13→10 hf), olası öz-bildirim, malprezentasyon-hariç seçim, komorbid eksik-dokümantasyon (yazar beyanı), tek-eyalet.
- **İstatistik sorunları:** yıl-OR'lara CI var, güç hesabı yok; çoklu-karşılaştırma bildirilmemiş; standardize etki yok (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Seri-1: yazar beyanı "nothing to report"; etik onay Western Health HREC QA2020.29 (20.04.2020), kimliksiz veri + onam-muafiyeti. Arama kaydının kendisi için fon beyanı yok.
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tarih (2026-11-06) + hitCount'lar (1281 / 5) + PMID-doğrulamalar (6/6) + PMCID (PMC11919740, açık-erişim) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ana oturum doldurur; NOT: Seri-1 Tab 4, "obezite-artışı sezaryen-artışını sürüklüyor" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Baker YE ve ark. Med J Aust 2024;221:162–168 (Victoria 2010–2019 obezite-trendi refakat makalesi, Mekonnen ref 4); Root ER ve ark. 2026 (klas-III BMI-doğrusal kohort, PMID 42112948, PMCID PMC13674836, açık-erişim — seri değil, doz-gradyanı adayı); Ratnasiri AWG ve ark. PLoS One 2019 (California 2007–2016 maternal-BMI trendi, Mekonnen ref 8); Chen 2026 (ABD vital AAPC adayı, abonelik-duvarı).
- **Açtığı veri açığı:** sezaryen-hız + obezite-prevalans eş-serisinin çok-ülkeli/ulusal-kayıt tekrarı + R2b/R4b pre-labour ayrımlı seri YOK; web tamamlayıcısı kota nedeniyle eksik (tekrar gerekli). (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

- **Arama damgası:** Europe PMC REST `TITLE_ABS:(cesarean OR caesarean OR "c-section") AND TITLE_ABS:(trend OR rate) AND TITLE_ABS:(obesity OR BMI)`, 2026-11-06 (hitCount=1281, core, 100 başlık çekildi/tarandı); tamamlayıcı `TITLE:(cesarean OR caesarean) AND TITLE:(trend OR rate) AND TITLE:(obesity OR BMI)` 2026-11-06 (hitCount=5, lite); web 2026-11-06 kota-hatasıyla düştü (429 ×2, tekrar gerekli).
