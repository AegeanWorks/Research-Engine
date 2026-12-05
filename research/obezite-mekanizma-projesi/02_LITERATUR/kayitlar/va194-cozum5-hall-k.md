# ÇALIŞMA KAYDI — Hall 2024, kilo-kaybı platosu fizyolojisi: k-%40-70 + EI-yükselişi-kapanması (Fig-düzeyi, VA-194 cozum5)

> T395 VA-194-cozum5 — tek görev: Hall-2024 plato-mekaniği Figür düzeyinde okuma.
> Kural: abstract yasak (abstract cümlesi VERİ değildir, YAZAR İDDİASI'na taşınmadı); ledger/Z/sentez yasak (dokunulmadı); chunk/INDEX/peer/trap dokunulmadı.
> Sayılar yalnızca tam-metin Methods/Results + Fig 1A-J lejantı + Tablo 1'den; abstract-özeti sayı olarak alınmadı.
> Bu kayıt model-fit kaydıdır (grup-ortalama eğri fitleri); bireysel ölçüm kaydı değildir.

---

## KÜNYE
- **Başlık:** Physiology of the weight-loss plateau in response to diet restriction, GLP-1 receptor agonism, and bariatric surgery
- **Yazarlar / yıl / dergi:** Hall KD / 2024 / Obesity (Silver Spring) 32(6):1163–1168
- **DOI / PMID:** 10.1002/oby.24027 / PMID 38644683 (PMCID PMC11132924; NIHMS1976886)
- **Tam metne erişildi mi:** evet (PMC tam-metin; Methods + Results + Fig 1A-J + Tablo 1 + Discussion-limitasyonlar okundu; 2026-11-05)
- **Supplement okundu mu:** yok (supplement yok)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T395 VA-194-cozum5

## SINIFLANDIRMA
- **D kodu:** D9 (deney-verisine fit edilmiş kantitatif enerji-denge modeli; grup-ortalama)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = model-P (830–3600 kcal/gün fit) ; insanda ölçülen aralık = CALERIE/DIETFITS + GLP-1RA RKÇ + RYGB kohort kilo/yağ ortalamaları ; oran = model-parametresi (deneysel doz-yanıt değil)
- **İlgili katman(lar):** L1 (enerji dengesi) + L10 (model)
- **İlgili hipotez kartı/kartları:** VA-194 (plato-mekaniği omurgası; kart ataması ana oturumda)
- **Rakip model bağlantısı:** — (mekanizma kaydı; model-karşılaştırması değil)

## TASARIM
- **Model sistemi:** insan grup-ortalama kilo/yağ eğrilerine fit edilen enerji-denge + Forbes yağ-dağılımı modeli; başlangıç antropometrisi yayın-ortalamalarından, serbest-yaşam PA=1.65 varsayımı
- **n:** toplam — (bireysel n bu kayda taşınmadı; eğriler deneme-grup ortalamaları) ; grup başına — ; **biyolojik replikat** yok (fit) / teknik replikat yok
- **Süre:** 12–24 ay model penceresi (CALERIE 24 ay; DIETFITS 12 ay; tirzepatid/semaglutid 72/68 hafta verisi → 24-ay simülasyon; RYGB 24 ay)
- **Maruziyet / müdahale:** enerji-alımına etki olarak modellendi: ΔI(t) = −P(t) − k·ΔW(t); bazal k=95 kcal/gün/kg (SGLT2-inhibisyon verisinden önceki tahmin); P(t) rejime göre sabit veya doz-eskalasyonlu
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (her rejim kendi bazal-dengesinden sapma olarak modellendi)
- **Randomizasyon:** yok (model-fit) · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** plato zamanlaması + büyüklüğü + iştah-geri-bildirim kazancı (k) + lineerleştirilmiş τ ve uzun-vade ΔW
- **Ölçüm yöntemi:** kilo = tartı (grup-ort); yağ = DXA (grup-ort, açık üçgen Fig 1A/C/E/G/I); EI = alım-dengesi (CALERIE Fig 1B açık elmas) / öz-bildirim-eğrisi (DIETFITS Fig 1D); TEE = DLW/oda-kalorimetresi (dolu daire Fig 1B/J, veri olan panellerde)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — model-fit; ön-kayıtlı sonlanım yok; plato post-hoc model-çıktısı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan grup-ortalama model-fit)
Hücre çalışması ise (§3.4): uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Model denklemi | bazal k=95 kcal/gün/kg (SGLT2 referansı) | fit k: 82 / 101 / 48 / 49 (ayarlı 31) / 58 | — | — | — | Methods + Results + Tab 1 |
| CALERIE yoğun-kısıtlama P | — | P=830 kcal/gün (sabit, t>0) | — | — | — | Tab 1 + Results Fig 1A-B |
| CALERIE k / τ / uzun-vade | — | k=82; ρ=9.6; ε=24; τ=91 gün; −7.8 kg; plato ~12 ay | — | k bazala göre −%13.7 | — | Tab 1 + Results |
| DIETFITS P (uyum-azalmali) | — | P0=1200; 0–3ay sabit → 6ayda 0.86×P0 → 12ayda 0.78×P0 | — | — | — | Methods + Tab 1 + Fig 1C-D |
| DIETFITS k / τ / uzun-vade | — | k=101; ρ=10.3; ε=21; τ=85 gün; −7.7 kg; 12-ay-içi plato | — | k bazala göre +%6.3 (zayıflama YOK) | — | Tab 1 + Results |
| Tirzepatid 10 mg P | — | P0=830 → Pmax=1560 (12-hafta eskalasyon, sonra sabit) | Pmax−P0=+730 | — | — | Results + Tab 1 Fig 1E-F |
| Tirzepatid k / τ / uzun-vade | — | k=48; ρ=10.9; ε=19; τ=162 gün; −23.2 kg; ~24 ay plato | — | k bazala göre −%49.5 | — | Tab 1 |
| Semaglutid 2.4 mg P (bazal-dağılım) | — | P0=610 → Pmax=1300 (16-hafta eskalasyon) | Pmax−P0=+690 | — | — | Results + Tab 1 Fig 1G-H |
| Semaglutid k / τ / uzun-vade (bazal-dağılım) | — | k=49; ρ=10.8; ε=19; τ=160 gün; −19.1 kg; ~24 ay | — | k bazala göre −%48.4 | — | Tab 1 |
| Semaglutid AYARLI-dağılım P/k | — | P0=535 → Pmax=1040; k=31; ρ=8.8*; ε=24*; τ=161 gün; −19.1 kg | — | k bazala göre −%67.4 | — | Results + Tab 1 dipnot* |
| RYGB P | — | P=3600 kcal/gün (sabit) | diyetin ~3-4×ü (3600 vs 830/1200) | — | — | Results + Tab 1 Fig 1I-J |
| RYGB k / τ / uzun-vade | — | k=58; ρ=11.3; ε=19; τ=147 gün; −47.2 kg; 24 ay plato | — | k bazala göre −%38.9 | — | Tab 1 |
| k-zayıflama aralığı (ilaç+cerrahi) | bazal 95 | fit 31–58 | −37 ile −64 kcal/gün/kg | **−%38.9 ile −%67.4 ≈ %40–70** | — | Discussion + Tab 1 (bizim % hesabı) |
| EI-yükselişi-kapanması (dinamik) | başlangıçta büyük EI-düşüşü | sonra ~üstel EI-yükselişi + hızlı TEE-düşüşü sonra yatay; EI TEE'ye yetişince plato | — | — | — | Fig 1B/D/F/H/J (kesikli-noktalı EI + noktalı TEE) |
| CALERIE EI/TEE uyumu | — | Fig 1B: EI-yükselişi alım-dengesi elmaslarıyla eşleşti; TEE model yatay-seyri veriyle makul uyumlu | — | — | — | Results Fig 1B |
| RYGB EI/TEE uyumu | — | Fig 1J: EI ameliyat-sonrası ~sıfır-alıma yakın düşüşten 24-ayda TEE'ye yükseliş; model TEE'si oda-verisinden ~150 kcal/gün daha fazla düşüş öngördü | +150 model-fazla-düşüş | — | — | Results Fig 1J |
| Tirzepatid/semaglutid EI/EE doğrulaması | — | Fig 1F/H: EI eskalasyonda derinleşip sonra TEE'ye yükselir (simülasyon); karşılaştırılacak EI/EE verisi YOK | — | — | — | Results (yazar-uyarısı) |
| Yağ-dağılımı uyumu (Fig 1A/C/E/I) | — | CALERIE simüle-yağ gözlenenden hafif yüksek; DIETFITS simüle-yağ-kaybı gözlenenden hafif fazla; tirzepatid gözlenen-yağ simülenden hafif yüksek; RYGB gözlenen-yağ simülenden hafif yüksek | — | — | — | Results Fig 1A/C/E/I |
| Semaglutid yağ-uyumsuzluğu (Fig 1G) | — | model gözlenenden belirgin DÜŞÜK yağ öngördü (beklenenden fazla yağsız-kütle-kaybı); Forbes parametresi ~3× ayarlanınca kilo+yağ birlikte fit oldu | ~3× dağılım-ayarı | — | — | Results Fig 1G + Tab 1* |

- **Dağılım ölçüsü:** grup-ortalamalar; SD/SEM/CI Fig/Tab'da verilmedi (belirtilmemiş) ← *(SEM ise SD'ye çevir kuralı uygulanamadı; dağılım YOK)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) grup-ortalamalar; ρ=9.6–11.3 kcal/g, ε=19–24 kcal/gün/kg (Tab 1 lineerleştirilmiş parametreler, bazal antropometri+PA'dan); uzun-vade ΔW=−P(∞)/(k+ε), τ=ρ/(k+ε) formülleriyle
- **Doz–yanıt (K4):** kaç doz seviyesi — (doz-eskalasyon P0→Pmax rampası var ama çok-doz eğrisi YOK) ; monotonik mi — ; eğrinin şekli EI(t) ~üstel-yükseliş (sabit-P sonrası), kilo(t) ~üstel-yaklaşım
- **Zaman seyri:** diyet platosu ~6–12 ay (CALERIE ~12 ay, DIETFITS 12-ay-içi); tirzepatid/semaglutid/RYGB ~24 ay; τ diyet 85–91 gün vs ilaç/cerrahi 147–162 gün (~1.7–1.9× uzama)
- **Etki büyüklüğü (standardize):** bildirilmedi (model-fit; CI/p YOK)
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış — (grup-ort fit; kayıp-veri yöntemi bu makalede YOK)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1B/D/F/H/J EI (kesikli-noktalı) + TEE (noktalı) seyir-şekilleri (üstel EI-yükselişi + erken TEE-düşüşü-sonra-yatay + EI=TEE kapanması); Fig 1A/C/E/G/I kilo (düz çizgi + dolu kare) + yağ (kesikli + açık üçgen) ayrışması; semaglutid Fig 1G yağ-açığı (~3× ayar gerekçesi)

### bireysel-k
- Bu makalede bireysel-k YOKTUR (Fig/Tab düzeyinde doğrulanmadı = 0).
- Tüm k değerleri (82 / 101 / 48 / 49 / ayarlı-31 / 58 + bazal-referans 95) grup-ortalama eğri-fitleridir; bireysel τ dağılımı, bireysel k dağılımı, bireysel plato-zamanı Fig/Tab'da verilmedi.
- Yazar Discussion-limitasyonda açık yazar: odak grup-ortalama yanıtlardır, tüm müdahalelerdeki belirgin bireysel değişkenlik göz ardı edildi; Guo 2018'e atıfla bireysel enerji-dengesi modellemesinde EE + vücut-kompozisyonu ölçüm-belirsizliği bireysel kısıt için yetersizdir → bireysel plato-mekaniği bu Fig-setiyle kurulamaz.
- Sonuç: VA-194 için bireysel-k Fig-kanıtı bu kayıtta SIFIRDIR (eksiklik olarak kaydedildi, uydurulmadı).

### grup-ortalama-notu
- Bu kayıttaki TÜM sayılar (P, k, ρ, ε, τ, uzun-vade kg, plato-ayları, EI/TEE seyir-şekilleri) grup-ORTALAMA fitleridir; bireysel plato-zamanlaması/derinliği olarak okunamaz.
- τ=P-dışıdır (sabit-P sonrası plato-süresi P büyüklüğüne değil k+ε'ye bağlıdır: τ=ρ/(k+ε)); uzun-vade kayıp −P(∞)/(k+ε) ile P'ye bağlıdır — bu ayrım grup-ortalama lineerleştirme içindir, bireye taşınamaz.
- DIETFITS uyum-azalması (0.86×/0.78×) öz-bildirim eğrisine bindirilmiş grup-düzeltmesidir; bireysel uyum-kanıtı değildir.
- EI=TEE kapanması grup-ortalama eğri-kesişimidir; bireysel kapanma-zamanı Fig'de YOKTUR.

### aleyhte-veri
- A1 (semaglutid yağ-uyumsuzluğu, Fig 1G): bazal-Forbes-dağılımıyla model gözlenenden belirgin DÜŞÜK yağ öngördü (yağsız-kütle-kaybı beklenenden fazla); ~3× dağılım-ayarı gerekti (P0 610→535, Pmax 1300→1040, k 49→31, ρ 10.8→8.8, ε 19→24). Dağılım-sabitliği varsayımını zayıflatır; yağsız-kütle işlevsel-anlamı açık soru olarak kaldı.
- A2 (RYGB TEE-uyumsuzluğu, Fig 1J): model TEE-düşüşü oda-kalorimetre verisinden ~150 kcal/gün daha derindir (cerrahi TEE-korur hipotezi veya oda-ölçümünün serbest-yaşamı yakalayamaması — ayrışmadı).
- A3 (CALERIE/DIETFITS/tirzepatid/RYGB küçük yağ-sapmaları, Fig 1A/C/E/I): simüle-yağ ile DXA-ortalamaları arasında her panelde hafif yönlü sapma (CALERIE simüle> gözlenen; DIETFITS simüle-kayıp> gözlenen; tirzepatid/RYGB gözlenen> simüle) — modelin yağ-dağılımı tam-kapanmıyor.
- A4 (ilaç EI/EE verisi YOK, Fig 1F/H): tirzepatid/semaglutid simüle EI/TEE eğrileri karşılaştırılacak ölçüm olmadan asılıdır (yazar-uyarısı); k-zayıflama hükmü ilaçlarda EE/EI-doğrulamasızdır.
- A5 (diyet k-zayıflaması YOK): CALERIE k=82 (−%13.7) + DIETFITS k=101 (+%6.3) bazal-95'e yakındır; %40–70 aralığı SADECE ilaç+cerrahiye aittir, diyete genellenemez.
- A6 (lineer-k + sabit-ε varsayımı): k lineer-geri-bildirim + ε sabit varsayıldı; moleküler-mekanizma ve yağ/yağsız-kütle-sinyal ayrımı modelde YOKTUR (yazar-limitasyon).
- A7 (geri-alım öngörülmüyor): sabit-P varsayımıyla model geç-dönemde geri-alım üretmez; geri-alımı açıklamak için uyum-azalması/taşiflaksi/çevre-değişimi ek-varsayımı gerekir (model-dışı).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Grup-ortalama Fig/Tab düzeyinde plato-mekaniği iki koldan kapanıyor: (i) kalıcı P-sapması (RYGB 3600 vs diyet 830/1200 vs ilaç Pmax 1040–1560) ve (ii) k-zayıflaması (ilaç+cerrahi 31–58 vs bazal 95 ≈ %40–70; diyet 82–101 ≈ zayıflama YOK). τ diyet 85–91 günden ilaç/cerrahi 147–162 güne uzuyor; diyet ~6–12 ayda, ilaç/cerrahi ~24 ayda EI=TEE kapanmasına varıyor (Fig 1B/D/F/H/J seyir-şekilleri + Tab 1).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel plato-zamanı GÖSTERMİYOR (grup-ortalama-notu); öznel-iştah-skoru ↔ k eşleşmesi GÖSTERMİYOR (ölçülmedi); GLP-1RA'da EI/EE-doğrulaması GÖSTERMİYOR (veri YOK — A4); semaglutid yağ-dağılımı GÖSTERMİYOR (A1 ayar-gerektirdi); geri-alım-mekaniği GÖSTERMİYOR (sabit-P'de geri-alım YOK — A7).
- **Nedensellik etiketi (K6):** KATKILI (mekanik model-fit) · **Gerekçe:** P+k birlikte kilo-eğrilerini kapatıyor ama bireysel nedensellik kurulmadı; ilaç-EI/EE-doğrulaması eksik; lineer-k varsayımsal
- **Ters nedensellik kontrolü (K7):** model-içi değil ; ayrıştırıcı veri yok (k-mekanizması moleküler-olarak ayrışmadı; yağ/yağsız-sinyal bilinmiyor)
- **İnsana çeviri mesafesi:** doğrudan insan deneme-ortalamaları (CALERIE/DIETFITS/RKÇ/RYGB-kohort); doz/tür/süre/bağlam farkı model-P'ye gömülü, bireye taşınamaz

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** abstract okunmadı (kural: abstract yasak — bu bölüme abstract cümlesi girilmedi).
- **Veriyle uyumlu mu:** değerlendirilemedi (abstract-düzeyi) · **Fark nerede:** Fig/Tab VERİ'si yukarıdadır; iddia-hükmü bu kayıtta verilmedi

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** grup-ortalama fitleri; bireysel değişkenlik yok (bireysel-k SIFIR); lineer-k + sabit-ε varsayımı; enerji-dağılım-parametresi semaglutidde ~3× ayar gerektirdi; RYGB TEE-sapması ~150 kcal/gün; ilaç EI/EE-verisi yok
- **İstatistik sorunları:** model-karşılaştırması, hipotez-testi değil; CI/p/belirsizlik-bandı Fig/Tab'da yok; n<5/çoklu-karşılaştırma değerlendirmesi uygulanamaz (fit)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH intramural; yazar çıkar-beyanı yok (tam-metin disclosures)
- **Tekrarlanabilirlik (K10):** Thomas-uyum-modeli tamamlayıcı (bu turda okunmadı); bağımsız-tekrar Fig-kanıtı bu kayda taşınmadı

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı; aleyhte-veri A1–A7 yukarıda Fig-düzeyli olarak duruyor)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Thomas et al. 2014 AJCN (uyum-modeli); Guo 2018 AJCN (bireysel-kısıt); Polidori 2016 (bazal-k=95 kaynağı) — bu turda okunmadı, öncelik-sırası DEĞİLDİR
- **Açtığı veri açığı:** VA-194 (bireysel-k + öznel-skor ↔ k eşleşmesi + ilaç EI/EE-doğrulaması + semaglutid yağsız-kütle-kompozisyonu)

(End of file — T395 VA-194-cozum5 Fig-kaydı; TASLAK DEĞİL Fig-doğrulanmış model-fit kaydı, bireysel-k SIFIR notuyla)
