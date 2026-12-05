# VA-178 2024–2026 Güncelleme — Tek Pencere Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-178 güncelleme (bırakma-kilo yeni-pencere)
- Sorgu (verilen dizge, aynen): `(smoking cessation OR quit smoking OR vaping OR e-cigarette) AND TITLE_ABS:(weight OR BMI OR obesity) AND PUB_YEAR:[2024 TO 2026]`
- Kaynak: Europe PMC REST `search?resultType=core&format=json&pageSize=25`
- Sorgu-iz: ilk çağrı `hitCount=37135` döndü — ilk blok alan-kısıtsız olduğu için şişik; sıralama ilgililik varsayılanı. Daraltma yapılmadı, omurga yeniden okunmadı.
- Dönen/isabet: ilk 25 kayıt tarandı; Fig-düzeyi aday 6 kayıt seçildi, `EXT_ID` toplu sorgu ile doğrulandı (`hitCount=6/6`).
- Geri çekilme notu: 6 kaydın Europe PMC core kaydında `pubType` içinde retraction yok; `dateOfRevision` 2026-08/10 aralığında, geri çekilme bildirimi yok.
- Kapsam: yalnızca bu dosya yazıldı; defter/ledger/Z-skoru/sentez değişmedi.

## SINIFLANDIRMA
- VA-178: sigara bırakma → kilo alımı (nedensel altoturum, 2024–2026 yeni-pencere).
- Sınıf: güncelleme taraması; kanıt üretmez, yalnızca aday listeler.
- E-sigara-geçiş kohortları ayrı satırda tutuldu (aşağıda `E-GEÇİŞ` etiketli).

## TASARIM
- Tarama tipi: tek pencere-taraması, Fig-düzeyi aday avı.
- Dahil: 2024–2026, bırakma + kilo/BMI/obezite başlık-özet eşleşmesi, insan RCT/kohort/derleme.
- Hariç: omurga yeniden-okuma, eski pencere, hayvan/in-vitro.
- Doğrulama: PMID'ler Europe PMC `EXT_ID:... OR ...` ile tek tek isabet olarak teyit edildi.

## VERİ
1. Heshmati ve ark. 2026, Tob Induc Dis — PMID:42529623, PMCID:PMC13417961, DOI:10.18332/tid/219815. SRMA, 2 RCT (n=337). GLP-1 vs plasebo: bırakma OR=1.36 (%95 GA:0.55–3.35, p=0.51, I2=%66.9, çok-düşük kesinlik); kilo WMD=-4.14 kg (%95 GA:-7.22–-1.05, p=0.01); BMI WMD=-1.77 kg/m2.
2. Murphy ve ark. 2026, Nicotine Tob Res — PMID:42667650, DOI:10.1093/ntr/ntag189. PATH 6. dalga, n=2454 bırakma girişimi; 6 kol (Rx/NRT/EC/kombinasyon/yardımsız). Düzeltilmiş modelde EC ile bırakma daha düşük; başarılı bırakanlarda EC-özel kilo artışı yok, aromasız fark yok.
3. Lelièvre ve ark. 2025, IJERPH — PMID:41464453, PMCID:PMC12732817, DOI:10.3390/ijerph22121819. ZESCA+EVITA+E3 ikincil-analiz derlemesi. 52-hf: bırakanlar ZESCA +4.8 kg, EVITA +4.8 kg; E3 12-hf nikotinli e-sigara +2.7 kg / nikotinsiz +2.3 kg / danışma +2.1 kg. [E-GEÇİŞ]
4. Hendershot ve ark. 2026, JAMA Netw Open — PMID:42189538, PMCID:PMC13213524, NCT05530577. Faz-2a RCT, n=24 randomize (12 semaglutid/12 plasebo, 9 hf). Birincil laboratuvar direnç anlamlı değil; istek β=-0.11 (p=0.01), kilo β=-0.04 (p<0.001).
5. Rose ve ark. 2026, Drug Alcohol Depend — PMID:42849341, DOI:10.1016/j.drugalcdep.2026.113386. RCT, 3×60 (BUP/ZON vs BUP vs PLAC), ENDS'e geçiş 1–12. hf. BUP ve PLAC'ta kilo artışı; BUP/ZON'da kilo kaybı. [E-GEÇİŞ]
6. Oswald ve ark. 2026, Nicotine Tob Res — PMID:40401536, PMCID:PMC13396262, NCT03156660. Fit & Quit ikincil analizi (n=132, e-tartı günlük). İlk ay +0.0111 kg/gün; pik ~21. gün; ~70. günde plato; kol/cinsiyet farkı yok.
- E-GEÇİŞ ek not (Fig-dışı, kohort bağlamı): Adv Med Sci 2026 SR PMID:42887587 (ENDS metabolik belirteçler) ve Medicina 2026 KNHANES PMID:42195162 (konvansiyonel+e-sigara obezite kesitseli) başlık-özet düzeyinde eşleşti, Fig sayısal çıkarımına alınmadı.

## VERİDEN ÇIKARDIĞIMIZ
- Yeni-pencerede bırakma-kilo sayısal omurgayı tersine çevirecek ortak seri yok; en yakın ortak seri E3 (12 hf) ve ZESCA/EVITA (52 hf) ikincil-analizleri.
- Yön: bırakanlarda kilo artışı tüm kollarda pozitif (2–5 kg bandı); EC kolu yardımsızdan ayrı değil (PATH), nikotinli EC'de +0.4–0.6 kg fazla (E3, ham).
- İlaç sinyali: GLP-1/BUP-ZON kilo artışını baskılıyor ama bırakma etkisi kanıtı zayıf/küçük-n (2 RCT n=337; faz-2a n=24; pilot RCT 3×60).
- Zamanlama: ilk 30 gün en hızlı kazanç, ~70 günde plato (tek e-tartı kohortu).

## YAZAR İDDİASI
- Heshmati: GLP-1 bırakmada sonuçsuz, kilo/BMI düşüşünde yardımcı-aday.
- Murphy: gerçek-dünya bırakma girişimlerinde yardımcılar bırakmayı artırmadı, kilo artışını önlemedi.
- Lelièvre: bırakma sonrası kilo artışı tedaviden bağımsız; e-sigaranın uzun-dönem kilo etkisi belirsiz.
- Hendershot: semaglutid istek ve kiloyu azalttı; bırakma için büyük deneme gerekli.
- Rose: BUP/ZON uyum sağlanırsa bırakma indirimi + kilo-kazanç önleme vaat ediyor.
- Oswald: ilk ay kritik pencere; programlar ilk aya odaklanmalı.

## ZAYIFLIKLAR
- Sorgu ilk bloğu alan-kısıtsız olduğundan `hitCount` şişik (37135); tarama yalnızca ilk 25'e bakabildi — K12f tavanı gereği derin tarama yapılmadı.
- 6 adayın 3'ü küçük-n/pilot (n=24; 3×60; SRMA n=337, 2 RCT); kesinlik düşük/çok-düşük.
- PATH ve KNHANES gözlemsel; karıştırıcı düzeltmesine rağmen nedensellik yok.
- E3 12 hf, ZESCA/EVITA 52 hf — süre uyumsuz; doğrudan havuzlama yok.
- Geri çekilme taraması yalnızca Europe PMC core `pubType/revision` ile sınırlı; yayıncı düzeltme notları ayrıca taranmadı.

## BAĞLANTILAR
- Europe PMC sorgu (ham): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(smoking%20cessation%20OR%20quit%20smoking%20OR%20vaping%20OR%20e-cigarette)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20PUB_YEAR:[2024%20TO%202026]&format=json&pageSize=25&resultType=core`
- Doğrulama sorgusu: `EXT_ID:42529623 OR EXT_ID:41464453 OR EXT_ID:42667650 OR EXT_ID:42189538 OR EXT_ID:42849341 OR EXT_ID:40401536` → `hitCount=6`.
- DOI'lar VERİ bölümünde; tam-metin OA olanlar: PMC13417961, PMC12732817, PMC13213524, PMC13396262.
