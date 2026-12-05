# Tur 489 — VA-198 KAPANDI: insan fenofibratı serum leptini düşürüyor (Damci 2003, Koh 2011); 672'nin kaynaksız notu birincil kimlik kazandı (İddia 1920–1922)

`#VA-198` `#fenofibrat` `#serum-leptin` `#K5` `#kimlik-dogrulama`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t489.md`](../scratch/k13-t489.md) — aramadan **önce** kaydedildi.
**Kapsam:** T488'de açılan VA-198 (672'deki *"fenofibrat serum leptinini düşürür"* notunun kimliksizliği). Europe PMC REST API, 2026-11-21.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1920–1922 (3) | 672 (serum-leptin notu artık kimlikli) | **VA-198 kapandı** | 2 (Ö1 yanlış, Ö3 kısmen yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan fenofibrat→serum leptin çalışması YOK | **YANLIŞ:** en az üç insan çalışması leptini ölçtü; ikisi azalmayı nicel bildirdi (1920, 1921) | ❌ **Yanlış** |
| **Ö2** | Gemfibrozil+leptin aramasında yalnızca Banks 2018 | `TITLE_ABS:gemfibrozil AND TITLE_ABS:leptin` = **9**, ilgili insan kaydı yalnızca PMID 28990588 (BOS trigliseridi); diğerleri sıçan/fare | ✅ **Tuttu** |
| **Ö3 (K5)** | Artış/değişmemiş bildiren bir insan çalışması var | **Kısmen yanlış:** açık yön **tutarlı biçimde AZALMA**; Belfort 2010'da leptin ölçülmüş ama yön özetinde belirtilmemiş (tam metin erişilemedi) → kesin null yok | ❌ **Kısmen yanlış** |

**Kalibrasyon:** T488'de "insan serum leptini ölçülmemiş" diyebilirdim; daraltılmış arama bunu çürüttü. Ders: *"BOS leptini ölçülmemiş"* (VA-44) ile *"serum leptini ölçülmemiş"* aynı cümleye konmamalı — ikincisi Yanlıştı.

## §2 — Arama kaydı

| # | Sorgu | Hit | Hüküm |
|---|---|---|---|
| Q1 | `TITLE_ABS:fenofibrate AND TITLE_ABS:leptin` | 51 | Çoğu kemirici; içinde **PMID 14769493** (insan, T2D) ve **PMID 21075373** (insan RKÇ) |
| Q2 | `TITLE_ABS:gemfibrozil AND TITLE_ABS:leptin` | 9 | İnsan: yalnızca Banks 2018 (PMID 28990588) |
| Q3 | `(fibrate OR fenofibrate OR bezafibrate OR ciprofibrate) AND leptin AND (serum OR plasma)` | 39 | İnsan adayları: 14769493, 21411093, 22943927, 21075373, 20061429 |
| **Q4 (K5, ayrı geçiş)** | aynı + `(unchanged OR no change OR increased) AND (human OR patients OR subjects)` | 14 | Aleyhte yön arandı: **artış bildiren yok**; Belfort 2010 (PMID 20061429) özetinde leptin yönü belirtilmiyor |

## §3 — Birincil kayıtlar (özetten birebir)

1. **PMID 14769493** — Damci T, Tatliagac S, Osar Z, Ilkova H. *Eur J Intern Med* 2003;14(6):357-360, doi:10.1016/S0953-6205(03)90001-X. Başlık: *"Fenofibrate treatment is associated with better glycemic control and lower serum leptin and insulin levels in type 2 diabetic patients with hypertriglyceridemia."* **n=31** T2D, TG 250-400 mg/dL, fenofibrat **250 mg/gün × 3 ay**. Özet: *"decreased fasting serum insulin and leptin levels"*; **BMI, kan basıncı ve LDL değişmedi**. → 672'nin notunun **doğrudan birincil kanıtı**; serum leptindeki azalma yağ kütlesi kaybına bağlı değil (BMI sabit). (İddia 1920)
2. **PMID 21075373** — Koh KK, Quon MJ, Lim S, Lee Y, Sakuma I, Lee YH, Han SH, Shin EK. *Atherosclerosis* 2011;214(1):144-147, doi:10.1016/j.atherosclerosis.2010.10.023. Randomize, tek-kör, plasebo kontrollü **cross-over, n=53** birincil hipertrigliseridemi; fenofibrat **160 mg/gün × 8 hafta**. Özetten birebir: *"fenofibrate therapy ... decreased plasma levels of leptin and resistin by **4±7% (P=0.022)** and 10±3% (P=0.001), respectively"*; ayrıca QUICKI ↑ %4±1 (P=0.009) ve leptin değişimi ile QUICKI değişimi arasında **r=-0.280, P=0.042**. → İkinci, plasebo kontrollü doğrulama. (İddia 1921)
3. **PMID 21411093** — Noguchi T ve ark. *Atherosclerosis* 2011;217(1):165-170. Açık, randomize, dört fazlı cross-over, **n=14**; bezafibrat 400 mg / fenofibrat 200 mg × 8'er hafta; leptin 0/8/12/20. haftalarda **ölçüldü**, ancak özetin Results bölümünde leptin sonucu bildirilmiyor (PCSK9, TG, HDL-C, TC, apoB, insulin, γ-GTP, adiponektin, 8-OHdG bildiriliyor). Tam metin Europe PMC'de yok (404/500); Kanazawa repositorisinde PDF mevcut ama okunamadı. → **ölçüm var, yön çıkarılamadı** (K12f: sayı yok → iddiaya girmez).
4. **PMID 22943927** — Buldak L ve ark. *Int J Clin Pharmacol Ther* 2012;50(11):805-813, **n=67**, 90 gün; özet: *" Therapy with hypolipidemic drugs caused increases in adiponectin levels and decreases in leptin and resistin"* — fenofibrat/atorvastatin/kombinasyon karışık, ajan-spesifik ayrım yok → **destekleyici ama ayırt edici değil**.
5. **PMID 20061429** — Belfort R ve ark. *JCEM* 2010;95(2):829-836, **n=25** MetS, fenofibrat 200 mg/gün × 12 hafta, RKÇ. Leptin ölçülen adipositokinler arasında; özet *"Adiponectin and TNF-alpha levels were also unchanged"* diyor, **leptin için açık hüküm yok**. Tam metin erişilemedi → **kesin null değil, belirsiz** (D4/E3 tavanı).

## §4 — K5 aleyhte geçiş (lehte geçişten ayrı)

- Aranan: leptinin fibrat altında **arttığı veya değişmediği** insan çalışması. **Artış bildiren bulunamadı** (Q4, 14 hit). Bu, 672'nin yönünü güçlendirir; aleyhte tek aday Belfort 2010'dur ve orada da yön **belirtilmemiştir**, yani null değildir.
- ⚠ **Önemli kavramsal ayrım (benim çıkarımım, K9 — gösterilmiş değil):** serum leptinin **azalması** ile leptinin **KBB taşınmasının artması** (Banks 2004, PMID 15111494) aynı yönde değil, **farklı kompartmanlardır**. Damci 2003'te BMI değişmeden serum leptinin düşmesi, bunun yağ kütlesi kaybından değil **azalmış kompansatuar hyperleptinemia / iyileşmiş leptin duyarlılığı** olabileceğini düşündürür; bu, santral taşmanın iyileşmesiyle çelişmez, hatta onunla uyumlu olabilir. **Bu bağlantı doğrudan ölçülmemiştir** — aynı hastada serum leptin + BOS:serum oranı ölçülmedikçe hüküm değildir (VA-44 açık kalır).

## §5 — Ne değişti

- **İddia 672**: serum-leptin notuna iki birincil kimlik eklendi; not artık kaynaksız değil. `%46 TG + biliş` sayısının kaynaksızlığı şerhi **korundu** (T489 kapsam dışı).
- **İddia 1920–1922** eklendi (Damci 2003; Koh 2011; T489 sentezi + K5).
- **VA-198 kapatıldı** (`veri-aciklari.md` satırı güncellendi).
- Türetilmiş dosyalar `uret.py` + `sentez_uret.py` ile yenilendi.

## §6 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ **açık kalır** — serum leptinin düşmesi BOS:serum oranı ölçümünün yerine geçmez |
| Yeni: aynı hastada fenofibrat altında serum leptin + BOS:serum leptin oranı eş-ölçümü | 🔍 önerilen nedensel test (VA-44'ün alt kümesi) |
| `%46 TG düşüşü + biliş` sayısı (672) | ⛔ kaynaksız şerhi korundu; ayrı bir arama gerekir |

**Kendi hatalarım:** Ö1'i %70 güvenle "yok" dedim; yanlıştı. Geniş aramayı daraltmak doğruydu ama *"insan serum leptini ölçülmedi"* ön-kaydı, *"insan BOS leptini ölçülmedi"* (doğru) ile karıştırılmış. Kural 12'ye göre bu bir **kalibrasyon kaçağıdır** ve §6'ya kaydedildi.
