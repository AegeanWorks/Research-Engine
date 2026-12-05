# VA-86 — Brierley 2021: Glp1r vagal afferent → NTS sinyali (Fig düzeyi)

> T462 VA-86 kaydı. İddia 790'ın vagal kaynak borcunu kapatmak için Fig-düzeyinde BİRincil kaynak.
> Kural K1: aşağıdaki "VERİ" sayıları tam-metnin Results/Fig lejantından alınmıştır; abstracttan sayı taşınmamıştır.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümündedir.

---

## KÜNYE

- **Başlık:** Central and peripheral GLP-1 systems independently suppress eating.
- **Yazarlar / yıl / dergi:** Brierley DI, Holt MK, Singh A, de Araujo A, McDougle M, Vergara M, Afaghani MH, Lee SJ, Scott K, Maske C, Langhans W, Krause E, de Kloet A, Gribble FM, Reimann F, Rinaman L, de Lartigue G, Trapp S / 2021 / Nat Metab 3(2):258–273.
- **DOI / PMID:** 10.1038/s42255-021-00344-4 / PMID 33589843 / PMCID PMC7116821 (author manuscript; Europe PMC + PMC ile doğrulandı). YASAK-PMID listesinde YOK (23056530, 24506870, 25878058, 36082078, 36581316, 24787262, 38796563 ile çakışmıyor).
- **Tam metne erişildi mi:** evet (PMC tam-metin: Results Fig 1–8 lejantları + Methods + Extended Data Fig 1–8; 2026-11-07 açıldı).
- **Supplement okundu mu:** evet (Extended Data Fig 1–8, PMC içinde; ayrı suppl dosya yok — yazar beyanı: tüm veri manuskript + extended data içindedir).
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T462 VA-86.

## SINIFLANDIRMA

- **D kodu:** D5 (in vivo fare, AAV-hedefli devre manipülasyonu + uygun viral/vehicle kontroller; repo emsali va077-infra-kaynak K1 ile tutarlı: aynı DREADD/CNO paradigması D5/E4 verilmişti).
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = kemogenetik CNO 2 mg/kg i.p. + optogenetik terminal uyarımı (20 ms / ~5 mW) + AAV-DTA ablasyon ; insanda ölçülen aralık = insan vagal CNO/opto karşılığı YOK, insan nodoz GLP-1 maruziyeti bilinmiyor ; oran = hesaplanamaz. (Not: aynı makalenin semaglutid kolu tek başına E3 olurdu — 60 µg/kg tek doz, insan günlük ~3.4 µg/kg/gün'ün ~17 katı — ama bu kaydın vagal çekirdeği yapay aktivasyondur, bütün E4.)
- **İlgili katman(lar):** L2 (merkezi regülasyon: vagal afferent → NTS sinyali; NTS/PPG devresi) + L4 (periferik hormonal sinyal: GLP-1/GLP-1R).
- **İlgili hipotez kartı/kartları:** yok (aday-envanterde GLP-1/vagal ayrı H kartı saptanamadı; VA-83 / iddia 790 bağlamı).
- **Rakip model bağlantısı:** yok (sürücü hükmü yok; mekanizma düğümü — M-EBM alım koluyla arayüz, model testi değil).

## TASARIM

- **Model sistemi:** fare; transgenik C57BL/6NJ, 5 hat (PPG-Cre:tdRFP, PPG-Cre:GCaMP3, PPG-YFP, GLP-1R-Cre:tdRFP, GLP-1R-Cre × PPG-YFP); 10–32 hafta; her iki cinsiyet (within-subjects deneyler cinsiyet-dengeli kohort).
- **n:** toplam 136 fare. Vagal kol: Glp1rNodose-hM3Dq beslenme/metabolizma n=7 (within-subjects); Glp1rNodose-ChR2 lezzet koşullama n=5, akut alım n=5, NTS cFos n=5 kontrol / 4 ChR2; kemogenetik NTS cFos validasyonu n=3 + 3; viral transdüksiyon validasyonu 374 tdRFP+ / 366 eYFP+ hücre, 3 fare nodozu; rabies tracing n=8 fare (903 RABV+ / 1188 Glp1r+ / 1460 Oxtr+ hücre, L+R nodoz). **Biyolojik replikat** hayvan-başına (teknik tekrar yok; yazar beyanı) / teknik replikat kesit-düzeyi (IHC sayımı).
- **Süre:** viral recovery nodoz ≥2 hafta, NTS ≥3 hafta; akut alım saatlik (karanlık faz 1–24 sa) + 48–72 sa izlem; cFos perfüzyon uyarımdan 90 dk / 3–4 sa sonra.
- **Maruziyet / müdahale:** bilateral nodoz 500 nl AAV (hM3Dq / ChR2 / tdTomato, laringeal dal rostral+kaudali); NTS terminal opto: 20 ms mavi puls / 3 sn (~5 mW) veya lezzet koşullamada 10 lick → 20 ms ~5 mW (+10 sn kilit); CNO 2 mg/kg i.p. (karanlık onset −15 dk); karşılaştırma kolları: oksitosin 0.4 mg/kg i.p., liraglutid 200 µg/kg s.c., semaglutid 60 µg/kg s.c.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** within-subjects salin vehicle (counterbalanced, her hayvan kendi kontrolü); opto: kontrol virüs/boya + tethered-pulsuz; ablasyon: eGFP vs DTA; standart chow (Teklad 2018/7912) ad lib; çözücü: salin/CNO vehicle.
- **Randomizasyon:** var (between-subjects: littermate yarı-rastgele, cinsiyet/yaş dengeli; within-subjects: CNO/salin counterbalanced) · **Körleme:** katılımcı yok (hayvan) / uygulayıcı belirtilmemiş (otomasyon kısmi telafi: FED/Phenomaster/Promethion) / analiz BSS video kodlama kör (Cohen κ>0.9); cFos sayım körlüğü belirtilmemiş.
- **Birincil sonlanım (önceden belirlenmiş):** registry yok; makalede tek birincil sonlanım ön-kaydı yok (çok-deneyli devre haritalama; K9 değerlendirilemez).
- **Ölçüm yöntemi:** FED pellet / Phenomaster / Promethion alım + indirekt kalorimetri (RER, EE-Weir); Ensure lick süresi (BORIS video); cFos IF + DAB-Ni (Fiji Cell Counter); RNAscope (Glp1r/Oxtr) + rabies-GFP; ex vivo GCaMP3 Ca2+ (ΔF/F0, AUC).
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) registry yok; hayvan çalışması, ön-kayıt yok → kayma değerlendirilemez, hipotez-üretici riski not edildi.

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):

- [x] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **hayırlı şerh:** kontrol chow'dur (Teklad 2018/7912), HFD karşılaştırması yok; bu çalışma diyet-etkisi değil devre-manipülasyonu sorduğu için diyet konfounderı düşük, ama chow kompozisyonu olduğu gibi not edildi.
- [x] Yağ kaynağı/kompozisyonu belirtilmiş — chow ticari formül (2018/7912); detay kompozisyon tablosu makalede yok.
- [x] Sükroz/nişasta eşlenmiş — HFD yok, eşleme sorusu geçersiz (chow tek diyet).
- [ ] Termonötralite belirtilmiş (___ °C) — **HAYIR: 20–24 °C (tipik 21 °C); termonötr değil (§3.3 kusuru, ZAYIFLIKTA).**
- [x] Işık döngüsü / besleme zamanı belirtilmiş — 12 sa aydınlık/karanlık; testler karanlık onset.
- [x] Barındırma (tekli/çoklu) belirtilmiş — cerrahi/davranış öncesi grup, testte bireysel (FED/Phenomaster/Promethion habituasyonlu).
- [x] Her iki cinsiyet — evet (cinsiyet-dengeli; cinsiyet-ayrıştırmalı güç düşük, Ext Data 1–2'de raporlanmış).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Karanlık-faz kümülatif alım (Glp1rNodose-hM3Dq, ad lib) | salin (within-subjects; ortalama grafikte, sayı tabloda yok) | CNO 2 mg/kg (aynı 7 hayvan) | yön: CNO < salin | — (baz tabloda yok) | Drug×Time F(12,144)=2.078, p=0.0218, n=7 | Fig 3b |
| 24 sa vücut ağırlığı değişimi (aynı kohort) | salin | CNO | yön: azalma (geçici) | — | paired t(6)=2.323, p=0.0296, n=7 | Fig 3e |
| Işık-fazı alım / metabolizma (aynı kohort) | salin | CNO | fark yok | — | t(6)=0.0141 p=0.989 (alım); t=0.952 p=0.378; t=0.0406 p=0.969, n=7 | Ext Data Fig 3a–c |
| RER / EE (aynı kohort) | salin | CNO | fark yok | — | t(6)=1.642 p=0.152 (RER); t=0.543 p=0.607 (EE), n=7 | Fig 3c–d |
| Koşullu lezzet tercihi (Glp1r terminal opto, CS+ oranı) | pre-test | post-test (laser-eşli) | yön: kaçınma (tercih düştü) | — | paired t(4)=3.216, p=0.0324, n=5 | Fig 3h |
| Akut 0.5 sa alım (opto laser-açık vs tethered-kapalı) | kapalı | açık | yön: baskılanma | — | paired t(4)=3.976, p=0.0165, n=5 | Fig 3i |
| NTS toplam cFos (opto terminal uyarımı) | kontrol virüs (n=5) | ChR2 (n=4) | yön: ChR2 > kontrol (NTS geneli robust) | — | unpaired t(7)=4.122, p=0.0044 | Fig 3j–k |
| PPG-NTS cFos ko-lokalizasyonu (opto) | kontrol | ChR2 | fark yok | — | Mann-Whitney U=6, p=0.4127 | Fig 3l |
| NTS cFos (kemogenetik Glp1rNodose-hM3Dq) | kontrol enjeksiyon (n=3) | hM3Dq + CNO (n=3) | yön: artış | — | unpaired t(4)=2.981, p=0.0407 | Ext Data Fig 3d–e |
| PPG-NTS cFos ko-lokalizasyonu (kemogenetik) | kontrol | hM3Dq | fark yok | — | Mann-Whitney U=0, p=0.100 | Ext Data Fig 3f |
| Nodoz→PPG-NTS monosinaptik girdi (rabies + RNAscope) | — (dağılım sayımı) | 903 RABV+ / 1188 Glp1r+ / 1460 Oxtr+ hücre (L+R nodoz, 8 fare) | Glp1r-tek başına: RABV girdilerin <%5'i; Glp1r-tek hücrelerin <%5'i PPG'ye sinaps | — | oranlar Fig 4f; dual Glp1r/Oxtr: Glp1r'lerin %24.7'si, Oxtr'lerin %19.7'si; RABV girdilerin %9'u dual; dual hücrelerin %26.1'i RABV+ | Fig 4e–i + Ext Data Fig 4c–d |
| Oxtr-tek başına girdi payı (aynı tracing) | — | RABV girdilerin %33'ü Oxtr-tek; Oxtr-tek hücrelerin %21'i PPG'ye sinaps | — | — | Fig 4g–h | Fig 4g–h |
| Semaglutid NTS/AP cFos (60 µg/kg s.c., 4 sa) | vehicle (n=3) | semaglutid (n=4) | yön: artış (NTS + AP) | — | NTS t(5)=4.59 p=0.0029; AP t(5)=2.66 p=0.0225 | Fig 7h–j |
| Semaglutidde PPG-NTS aktivasyonu | — | PPG-NTS'lerin <%3'ü aktive | — | — | Fig 7k (Exendin-4 prioru ile tutarlı) | Fig 7k |

- **Dağılım ölçüsü:** SEM (tüm paneller mean ± SEM) ← *mutlak SD için SD = SEM × √n; ham ortalamalar grafikte, sayısal tablo yok.*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) **EKSİK — mutlak alım (g) ve baz cFos sayıları metin-tabloda yok, yalnızca Fig barları + test istatistikleri var; %/kat hesabı yapılamaz, bu bir zayıflıktır.**
- **Doz–yanıt (K4):** kaç doz seviyesi 1 (CNO tek doz 2 mg/kg; opto tek patern; semaglutid/liraglutid tek doz) ; monotonik değerlendirilemez ; eğri yok.
- **Zaman seyri:** etki karanlık-faz saatlik alımda ilk saatlerde (Fig 3b Drug×Time p=0.0218); NTS cFos 90 dk (opto/kemo validasyon) ve 4 sa (semaglutid); Ensure/pellet büyük-öğün etkisi 1 sa refeed penceresinde (Fig 1, PPG kolu).
- **Etki büyüklüğü (standardize):** raporlanmamış (Cohen d/η² yok); test istatistikleri yukarıda.
- **Dropout / kayıp veri:** mistarget/düşük transdüksiyon <%10 dışlandı (öngörülmüş eleme); ITT yok (hayvan).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** tüm mutlak ortalamalar + viral spesifite/efisyans %'leri (Ext Data 3h–i; 374/366 hücreden hesap, % Fig'de) + Fig 5 Ca2+ tek-hücre AUC dağılımı (75 hücre/3 fare/8 dilim;oxytocin yanıt %84, U=48 p<0.0001 — bu Ca2+ PPG-NTS/oksitosin koludur, vagal Glp1r kolu değil).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Genetik tanımlı Glp1r vagal afferentlerin aktivasyonu (kemo/opto) NTS'yi aktive eder (toplam cFos artışı, Fig 3k + Ext Data 3e), yemeyi baskılar (Fig 3b,e,i) ve lezzetten kaçınma koşullar (Fig 3h) — yani Glp1r-etiketli vagal afferent→NTS sinyali Fig-düzeyinde FONKSİYONELDİR (yeterlilik). Aynı aktivasyon PPG-NTS nöronlarını ayrıca işe almaz (Fig 3l + Ext Data 3f NS) ve rabies/RNAscope Glp1r-tek girdiyi <%5 bulur (Fig 4f) — periferik Glp1r-vagal kol santral PPG devresinden ayrıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Endojen GLP-1 ligandının fizyolojik öğünde bu lifleri ateşlediğini GÖSTERMİYOR (uyarım yapaydır; ligand-evoked ephys bu makalede yok). Gastrik-boşalma takifilaksisi/akomodasyon mekanizmasını ÖLÇMÜYOR (habituasyon protokolü yok). Kronik adipozite sonlanımı YOK (akut alım + 48–72 sa).
- **Nedensellik etiketi (K6):** YETERLİ · **Gerekçe:** Glp1r VAN aktivasyonu tek başına NTS cFos + yeme baskılanması üretiyor (gain-of-function, within-subjects + opto). Endojen GLP-1 → vagal → tokluk zinciri için etiket KATKILI'ya düşer (gereklilik/ligand kolu bu makalede test edilmedi).
- **Ters nedensellik kontrolü (K7):** uygulanabilir kısmen — aktivasyon→davranış yönü deneysel dayatmayla ayrıştırılmış (within-subjects salin kontrol); ama obezite→vagal duyarlılık yönü ve insan fizyolojik GLP-1 dozu için ayrıştırıcı veri YOK.
- **İnsana çeviri mesafesi:** fare nodozu → insan nodozu (anatomi ayrı kaynak ister); CNO/opto insan karşılığı yok (E4); 21 °C soğuk-stresli barınma + chow + akut karanlık-faz alımı; insan dozu/semaglutid kolu E3 (~17×). Obezitede savunulan-yağ-kütlesi kaymasına doğrudan köprü YOK.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Periferik ve santral GLP-1 sistemleri birleşik bir bağırsak-beyin tokluk devresi DEĞİL, bağımsız devrelerdir; Glp1r vagal afferentler PPG-NTS'nin majör girdisi değil (majör girdi Oxtr-VAN), PPG-NTS liraglutid/semaglutid anoreksisi için gerekli değil; PPG-NTS aktivasyonu semaglutidle kombinede ek baskı sağlar (obezite hedefi).
- **Veriyle uyumlu mu:** evet · **Fark nerede:** ana devre-ayrışması iddiası Fig 3–7 ile uyumlu; ancak "terapötik kombinasyon" uzantısı fare akut-alım verisinden insan obezite tedavisine sıçrar (çeviri iddiası, veri değil).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** n küçük (cFos n=3–5, davranış n=5–8); güç hesabı yok; registry/preregistrasyon yok (K9); termonötralite yok (21 °C, §3.3); tek diyet (chow); akut alım, kronik adipozite yok; uyarım yapay (DREADD/ChR2 paterni fizyolojik GLP-1 salınımı değil); ligand-evoked GLP-1R aktivasyonu bu makalede YOK (endojen-sinyal borcu sürer); rabies verimi eksik-sayım (yazarlar kabul eder).
- **İstatistik sorunları:** (çoklu karşılaştırma Fig-içi Sidak/Tukey ile ele alınmış, ama deneyler-arası multiplisite yok; n<5'li kollar (cFos n=3) kırılgan; mutlak ortalamalar tabloda yok (K8 — yalnızca bar + p); dağılım SEM (SD'ye çevrim için ham SEM gerekir); cinsiyet-ayrıştırmalı güç düşük.)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC MR/N02589X/1, UCL Global Engagement, NIH R01 DK116004, Wellcome 106262/Z/14/Z + 106263/Z/14/Z, MRC MC_UU_12012/3, NIH MH059911 + DK100685; liraglutid/semaglutid Novo Nordisk bağışı (Lotte Bjerre Knudsen ile görüşme); FR+FMG laboratuvarı AstraZeneca/Eli Lilly/LGM'den ilişkisiz fon + FMG Kallyope danışmanlığı. Karşılaştırıcı seçimi (tek doz GLP-1RA) firma-molekülüyle yapılmış — tasarım notu olarak kayda geçti.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok (bu exact DREADD/opto + rabies kombinasyonunun); etki yönü prior vagal-GLP-1R literatürüyle tutarlı (yazar sitasyonları [23][25]), ama PPG-NS ayrışması bu makaleye özgü.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** iddia 790 (VA-83 çözümü: vagal afferent kolun Fig-düzeyinde varlığı + periferik/santral devre ayrışması; "konum/afferent" teziyle uyumlu).
- **Bu çalışmanın zayıflattığı iddia(lar):** "birleşik periferik→santral GLP-1 tokluk devresi (Glp1r-vagal → PPG-NTS)" hipotezi (yazarın ana negatif sonucu; Fig 3l/4f/7k).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bucinskaite V ve ark. 2009 Neurogastroenterol Motil (PMID 19453518 — ligand-evoked gastrik vagal ephys + exendin(9-39) blokajı; duvarlı, Fig-borcu); Gaisano GG ve ark. 2010 Neurogastroenterol Motil (PMID 20003076 — nodoz patch-clamp KV inhibisyonu + jejunal afferent; Unpaywall serbest-PDF adayı, erişim denenmeli); Krieger JP ve ark. 2016 Diabetes (PMID 26470787 — VAN Glp1r knockdown, gereklilik kolu); Lansbury EL ve ark. 2025 Int J Mol Sci (PMID 40076675, PMC11899847 — nodoz Glp1r/Cckar/Npy2r ko-ekspresyon anatomisi, OA).
- **Açtığı veri açığı:** ligand-evoked insan vagal GLP-1R aktivasyonu (ephys/Ca2+ Fig) + termonötr kronik adipozite sonlanımı + vagal akomodasyon/habituasyon protokolü (iddia 790'ın takifilaksi ayağı hâlâ doğrudan-ölçümsüz).
- **Arama provenansı (T462, 2026-11-07):** Europe PMC REST (resultType=core): `GLP-1 vagal afferent nodose electrophysiology` (72 hit), `GLP-1R nodose ganglion meal` (123 hit), `TITLE_ABS:"vagal afferent" AND TITLE_ABS:"GLP-1"` (58 hit, eskiden-yeniye sıralı — Bucinskaite 19453518 + Gaisano 20003076 buradan), `GLP-1 vagal afferent OPEN_ACCESS:Y` / `"vagal afferent" GLP-1 OPEN_ACCESS:Y` (OA eleme — Brierley PMC7116821 seçildi). Web araması kota-dışıydı (402), kanıt yükü Europe PMC + PMC tam-metindir. YASAK-PMID'lerle çakışma yok.
