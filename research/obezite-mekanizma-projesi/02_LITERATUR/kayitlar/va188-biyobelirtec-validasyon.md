# ÇALIŞMA KAYDI — VA-188 Fruktoz-spesifik biyobelirteç validasyonu (T351)

> TUR-351 VA-188 Fig-kaydı. TEK arama dizisi kullanıldı (aşağıda). figures+supplements-only kuralı → tam metin/figür doğrulanamadığı için kayıt **TASLAK**, iddia üretmez. Ledger/Z/sentez/iddia/INDEX'e dokunulmadı. Sayı uydurulmadı (K1).
> BİYOBELİRTEÇ-VALIDASYONU kuralı uygulandı: 24h-idrar altın (24uSF) vs spot tavan (D3z).

---

## KÜNYE
- **Başlık:** Development and validation of a UPLC-MS/MS method to quantify fructose in serum and urine (ana çapraz-kayıt) + tarama bağlamı: spot/overnight üriner şekerler + akut fruktoz→ürik-asit/FGF21 yanıtı
- **Yazarlar / yıl / dergi:** Buziau AM, Scheijen JLJM, Stehouwer CDA ve ark. / 2020 / J Chromatogr B 1155:122299 (analitik validasyon); bağlam: Tasevska ve ark. 2023 J Nutr (spot), Johansen/Malmö Offspring 2020 Front Nutr (overnight), Johnson ve ark. 2024 Hypertens Res (akut tuz/fruktoz)
- **DOI / PMID:** 10.1016/j.jchromb.2020.122299 / PMID 32829143 (Buziau); PMID 37030594 (Tasevska-2023-spot); PMID 34036321 (Tasevska-2021-24h); PMID 35314857 (Freedman-2022-taşınabilirlik)
- **Tam metne erişildi mi:** hayır → yalnızca özet/snippet → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (figür/supplement doğrulanmadı — figures+supplements-only kuralı gereği VERİ hücresi snippet-kaynaklı, Fig onayı YOK)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T351 Fig-worker (VA-188)

## SINIFLANDIRMA
- **D kodu:** D3 (insanda biyobelirteç validasyonu girişimi; analitik + spot/overnight taşıma) / spot kolu D3z (24h-altın karşısında tavan)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = normal/fizyolojik alım aralığı (15-gün gözlenen ~109 g/gün total şeker; Malmö serbest-yaşam; akut çalışmada tek-öğün fruktoz) ; insanda ölçülen aralık = aynı ; oran = ~1 kat (farmakolojik yükleme yok)
- **İlgili katman(lar):** L1 (alım ölçümü / ölçüm-hatası düzeltmesi)
- **İlgili hipotez kartı/kartları:** H03 (fruktoz–adipozite; ölçüm kolu — karta satır düşürmez)
- **Rakip model bağlantısı:** M-EBM (ölçüm-hatası düzeltilmiş enerji-dengesi testine zemin) / M-CIM'e özgül değil

## TASARIM
- **Model sistemi:** insan (serbest-yaşam + kontrollü-besleme kohortları + analitik matriks); yaş 18–70; kadın %54–56
- **n:** toplam anchoring: Buziau analitik (matriks validasyonu, n bildirimsiz-snippet); Tasevska-2021 n=98 (8×24h/katılımcı); Tasevska-2023-spot n=100 (2 spot-günü, 752 timed void); Malmö overnight n=775 (763 geçerli çift U-sükroz+U-fruktoz); akut tuz/fruktoz n=snippet-dışı (bu kayda alınmadı)
- **Süre:** analitik: gün-içi/günler-arası; 15-gün besleme; 3-gün vending (T287 bağlamı); akut 2-saat (120 dk)
- **Maruziyet / müdahale:** doz uygulanmadı (gözlemsel aralık); akut kolda tek-öğün tuz/fruktoz (±su)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (validasyon tasarımı); PABA idrar-tamlığı (24h kolu); kreatinin düzeltmesi (spot kolu)
- **Randomizasyon:** yok (spot günleri rastgele) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** fruktoz-spesifik biyobelirteç ↔ gerçek/usual alım ilişkisi (r + ICC + pencere) — serum fruktozu / idrar fruktozu / ürik-asit / FGF21 / ChREBP için ayrı ayrı
- **Ölçüm yöntemi:** UPLC-MS/MS (serum+idrar fruktozu, Buziau); enzimatik kolorimetrik uSF (Boehringer; LoD fruktoz 0.4 / sükroz 2 mg/L); Jaffe kreatinin; FGF21/ürik-asit otoanalizör (akut kol)
- **Kayıt (registry) no ve protokol uyumu:** (K9) klinik deney değil (validasyon); sonlanım-kayması değerlendirilemedi (tam metin YOK → açık)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (insan; fare FGF21–şeker R²=0.73 bu kayda VERİ sayılmadı — tür-dışı)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan; ChREBP hücre verisi bu kayda alınmadı)

## VERİ  ⟵ *sayılar buraya; yorum yok*

> TEK arama dizisi: `fructose-specific biomarker validation serum fructose urinary sugars uric acid FGF21 correlation ICC reliability` (web, deep, 8 sonuç, 2026-11-04). Aşağıdaki sayılar yalnızca arama-snippet'lerinden alınmıştır; Fig/Tab/supplement gözüyle doğrulanmadı → TASLAK.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Analitik validasyon (UPLC-MS/MS serum+idrar fruktozu): kalibrasyon doğrusallığı | — | r² > 0.99 (her iki matriks) | — | — | — | snippet (Buziau-2020 özet; Fig/Tab doğrulanmadı → TASLAK) |
| Analitik validasyon: gün-içi/günler-arası varyasyon + doğruluk | — | CV %0.3–5.1 ; doğruluk ~%98 | — | — | — | snippet (aynı; TASLAK) |
| 24h-altın (total şeker, fruktoz-spesifik DEĞİL — tavan referansı): 8-gün 24uSF ↔ 15-gün alım | — | r = 0.68 ; tek-gün r = 0.56 | — | — | p<0.05 | snippet (Tasevska-2021 abstract; T287'de Fig-onaylı, burada snippet → TASLAK) |
| Kalibre biyobelirteç ↔ usual alım (1 / 2 / 4 tekrar) | — | r = 0.59 / 0.67 / 0.74 (uzak-aralıklı-4: 0.76) | — | — | 5-kat CV 0.50/0.57/0.62 (T287) | snippet (aynı) |
| Spot tavan D3z (total şeker): PM/EVE ↔ 24uSF partial r ; spot-kalibre ↔ alım | — | 0.75 (PM/EVE→24uSF) ; 0.50 (spot-kalibre→alım, %95 CI 0.38–0.61) ; R²=0.36 | — | — | p<0.0001 (üçlü) | snippet (Tasevska-2023 abstract; TASLAK) |
| Overnight/gece-idrar tavanı (total): U-şekerler ↔ alım | — | r ≈ 0.2–0.3 (erkek+kadın, p<0.01); gece-kısmi r=0.21 (Malmö); random-spot r=0.23 (NZ Māori, T287 zinciri) | — | — | yukarıda | snippet (Malmö 2020; TASLAK) |
| Fruktoz-spesifik diyet-korelasyonu (serbest-yeme ayrıştırması): fruktoz-alt vs sükroz-alt | — | snippet-kapsamında fruktoz-spesifik r/ICC YOK (T287-Kayıt-3'te Fig-onaylı fruktoz r=0.31 / sükroz r=0.17 NS bu kayda VERİ sayılmadı — tek-aile dışı) | — | — | — | validation-YOK (bu arama) |
| Serum fruktozu ↔ usual fruktoz alımı (r + ICC + pencere) | — | validation-YOK (bu TEK aramada korelasyon/ICC/pencere sayısı dönmedi) | — | — | — | validation-YOK |
| Ürik-asit ↔ fruktoz alımı (validasyon anlamında r/ICC/pencere) | — | validation-YOK (akut 120-dk yükselme var ama alım-biyobelirteç korelasyonu/ICC/penceresi YOK) | — | — | p<0.001 (akut grup-farkı, snippet) | validation-YOK (akut yanıt ≠ validasyon) |
| FGF21 ↔ fruktoz alımı (validasyon anlamında r/ICC/pencere) | — | validation-YOK insanda (farede plazma-FGF21↔günlük-şeker R²=0.73 snippet-dışı-tür → VERİ sayılmadı; akut insanda 120-dk yükselme p<0.001 ama r/ICC/pencere YOK) | — | — | — | validation-YOK |
| ChREBP ↔ fruktoz alımı (r/ICC/pencere) | — | validation-YOK (bu aramada sayı dönmedi) | — | — | — | validation-YOK |
| Yarı-ömür / pencere (fruktoz-spesifik kinetik) | — | snippet-üstü: sükroz/fruktoz alımdan 2–9 saat sonra atılır; fruktoz ~6 saatte bazale, sükroz ~9 saatte (T287-Kayıt-2 Discussion zinciri; burada snippet → TASLAK) | — | — | — | snippet (TASLAK) |

- **Dağılım ölçüsü:** snippet-bazında medyan (IQR) / r / MSPE / CV; SEM/SD ayrımı Fig görülmeden yapılamadı
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bu kayda alınmadı — Fig/Tab görülmedi; referans: 15-gün total şeker medyan ~109 g/gün, 24uSF ~50.7 mg/gün (T287-Kayıt-1, buraya taşınmadı)
- **Doz–yanıt (K4):** yok — fruktoz-spesifik doz-gradyanı (örn. 0/25/50/75 g) bu aramada dönmedi
- **Zaman seyri:** akut 75-dk ozmolalite piki (~4 mOsm/L) + 120-dk ürik-asit/FGF21 yükselmesi (snippet); usual-alım penceresi (gün/hafta) için fruktoz-spesifik ICC YOK
- **Etki büyüklüğü (standardize):** fruktoz-spesifik kalibre-r hesaplanamadı (pay/payda YOK)
- **Dropout / kayıp veri:** bilinmiyor (tam metin YOK)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK — figür okunmadı (kural gereği boş bırakıldı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu TEK aramada fruktoz-spesifik (serum-fruktoz / idrar-fruktoz-fraksiyonu / ürik-asit / FGF21 / ChREBP) için normal-dozda **alım-korelasyonu + ICC + pencere** üçlüsünü birlikte veren validasyon sayısı dönmedi. Dönen sayılar ya (i) total-şeker 24uSF/spot tavanına aittir (fruktoz-spesifik değil), ya (ii) analitik-matrikse aittir (r²>0.99, CV %0.3–5.1 — diyet-korelasyonu değil), ya (iii) akut-yanıta aittir (120-dk yükselme — validasyon değil).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Analitik r²>0.99 ≠ diyet-validasyonu; akut ürik-asit/FGF21 yükselmesi (p<0.001) ≠ usual-alım biyobelirteci; total-şeker r=0.68/0.50 ≠ fruktoz-spesifik validasyon; fare FGF21 R²=0.73 insana taşınamaz.
- **Nedensellik etiketi (K6):** KORELE DEĞİL / DEĞERLENDİRİLEMEZ (validation-YOK) · **Gerekçe:** fruktoz-spesifik maruziyet atanmadı ve alım↔biyobelirteç korelasyonu bu aramada kurulamadı; analitik/akut sayılar nedensellik kurmaz
- **Ters nedensellik kontrolü (K7):** uygulanabilir DEĞİL (sonlanım validasyon-YOK); ayrıştırıcı veri YOK — T287-Kayıt-3'teki yağ%-negatifliği / tabaka-çöküşü bu kayda taşınmadı (tek-aile dışı, Fig-onaysız)
- **İnsana çeviri mesafesi:** doğrudan insan aralığı (normal doz) ama köprü YOK — çeviri kurulamadı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** (snippet-düzeyi) Buziau: yöntem klinik çalışmalarda fruktoz ölçümüne uygundur; Tasevska-2023: PM/EVE spot "may be used" (dış validasyon öncesi temkinli); akut çalışma: su, fruktoz/tuzun ozmolalite yanıtını bloke edebilir.
- **Veriyle uyumlu mu:** değerlendirilemedi (TASLAK) · **Fark nerede:** iddia Fig/supplement görülmeden VERİ sayılmadı; "uygundur/kullanılabilir" hükümleri bu kayda sayı olarak alınmadı

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tam metin + supplement okunmadı (en büyük sınır); fruktoz-spesifik fraksiyon kalibre edilmedi (total-şeker toplamı); endojen fruktoz + kompozisyon-tablosu ilişkili-hatası (T287 zinciri, buraya sayı taşınmadı); akut kol 2-saatliktir, usual-alım penceresi değildir
- **İstatistik sorunlar:** bu kayda CI/p taşınmadı (snippet p'leri VERİ sayılmadı); ICC YOK; güç/kayıp-veri bilinmiyor; çoklu-karşılaştırma değerlendirilemedi
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bilinmiyor (tam metin YOK)
- **Tekrarlanabilirlik (K10):** fruktoz-spesifik bağımsız tekrar bu aramada bulunamadı → validation-YOK

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK; iddia-defterine satır düşürmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (TEK-arama görevi; madencilik açılmadı — T287 zinciri: Freedman-2022-EPI-21-1293 taşınabilirlik, Ahern-2024 vending, Malmö-offspring gece-idrarı, Buziau-2020 tam-metni + eki)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı düşürmez — dokunulmadı) not: normal-dozda fruktoz-spesifik validasyon açığı — serum-fruktoz / idrar-fruktoz-fraksiyonu / ürik-asit / FGF21 / ChREBP için r + ICC + CI + pencere/yari-ömür veren 24h-altın-karşılaştırmalı çalışma
