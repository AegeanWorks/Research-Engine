# ÇALIŞMA KAYDI — VA-157: MCAS/mastositoz kohortlarında adipozite (BMI/DXA/yağ-kütlesi) TEK arama-dizesi görevi

## KÜNYE (2026-11-04 / VA-157 kohort)
- Kayıt: VA-157 kohort-adipozite TEK arama-dizesi taraması (kohort-tanımı + adipozite-ölçümü + karşılaştırıcı üçlüsü avı). T241 omurgası YENİDEN OKUNMADI (görev yasağı).
- Ana sorgu (Europe PMC REST, 2026-11-04): `TITLE_ABS:("mast cell activation" OR mastocytosis OR tryptase) AND TITLE_ABS:(BMI OR obesity OR "body weight" OR adiposity OR DXA)` — `format=json&pageSize=25&resultType=lite` → **hitCount = 113**.
- Alt sorgular (aynı gün, lite): `TITLE_ABS:(mastocytosis) AND TITLE_ABS:(BMI OR obesity OR adiposity)` → **hitCount = 10**; `TITLE_ABS:("mast cell activation" OR MCAS) AND TITLE_ABS:(BMI OR obesity OR "body weight" OR adiposity)` → **hitCount = 69**; `TITLE_ABS:(mastocytosis OR "mast cell") AND TITLE_ABS:(DXA OR "dual x-ray" OR "fat mass")` → **hitCount = 16**.
- Tam metne erişim: YOK (yalnızca Europe PMC lite/core üstverisi + abstract + web özetleri okundu; Fig/Tab düzeyinde çıkarım yapılmadı — K1/K12f).
- Kayıt dili: Türkçe. Kaydeden: 2026-11-04 / VA-157 altoturumu.

## SINIFLANDIRMA
- D kodu önerisi: **D4 (tavan)** — K12f gereği: erişilemeyen/Fig-düzeyinde doğrulanmayan tüm nicel bulgular D4 tavanını aşamaz. MCAS-satırında kohort + BMI üçlüsü abstract/metinsel düzeyde var, Fig/Tab doğrulanmadı → D4. Klonal-satır aynı şekilde D4 tavanında tutuldu, MCAS-satırına taşınmadı.
- E kodu önerisi: **E3 (tavan)** — maruziyet (adipozite) Fig-düzeyinde ölçülmedi/doğrulanmadı; doz/maruziyet karşılaştırması kurulamaz → E3.
- İlgili katman: L-kayıt (literatür-varlık taraması; L1-L10 biyoloji katmanına bulgu taşınmaz).
- Rakip model / kapsam notu: DXA-kemik (BMD/TBS/BSI) adipozite kanıtı sayılmaz; GLP-1RA endikasyon cümlesi (obezite) kohort-adipozite ölçümü sayılmaz.
- **KLONAL-AYRIM KURALI (görev):** Aşağıda "A. MCAS-satırı" ve "B. Klonal-satır (mastositoz/ISM/SM — MCAS-hükmüne TAŞINAMAZ)" kesin ayrı tutuldu.

## TASARIM
- Model sistemi: İn-saniye literatür-varlık taraması (deney değil). Kohort-tanımı + adipozite-ölçümü + karşılaştırıcı üçlüsünü taşıyan adaylar arandı; Fig/Tab düzeyi çıkarılmadı.
- n: Sorgu-hitCount'lar (113 / 10 / 69 / 16) + aday kayıtların bildirdiği kohort n'leri (VERİ'de).
- Maruziyet/müdahale: Yok (tarama). Aday çalışmaların kendi maruziyeti VERİ'de not edildi.
- Kontrol/karşılaştırıcı: Üçlü koşulu — adayda karşılaştırıcı varsa VERİ'de ayrı sütunda yazıldı (sağlıklı kontrol / eşleştirilmiş kontrol / küme-içi karşılaştırma / alt-grup AUC karşılaştırması).
- Randomizasyon/körleme: Yok (tarama düzeyi).
- Birincil sonlanım (bu taramanın): "MCAS-kohortunda Fig/Tab düzeyinde doğrulanmış adipozite (BMI/DXA/yağ-kütlesi) ölçümü + karşılaştırıcılı kohort var mı?" → **YOK (Fig/Tab düzeyinde doğrulanmış üçlü bulunamadı; yalnızca abstract/metinsel düzeyde adaylar)**.
- Ölçüm yöntemi (K1 uyumu): Europe PMC REST `search?query=...&format=json`, `hitCount` + `resultList.result[].pmid/title`; aday doğrulama `search?query=EXT_ID:<pmid>&format=json&resultType=core` (`publicationStatus`, `isRetraction`, `hasSuppl`, DOI/PMC). Geri çekilme notu için başlık + `publicationStatus`/`isRetraction` kontrolü. Tam metin/Fig okunmadı.
- Registry no + K9: Yok (registry sorgusu bu görevde yok).

## VERİ
K1 uyarısı: Aşağıdaki sayılar Europe PMC hitCount'u ve abstract-cümleleridir; abstract cümlesi VERİ değildir. Fig/Tab okunmadığı için tüm satırlar K12f → D4/E3 tavanında, iddia üretmez.

| # | Sonlanım / Aday | Kohort-tanımı (n) | Adipozite-ölçümü | Karşılaştırıcı | Mutlak + baz (K8) | Kaynak |
|---|---|---|---|---|---|---|
| A1 (MCAS) | MCAS-kohort + BMI tanımlayıcı | Häder vd. 2023, MCAS n=250 (son analizde tanımlı kohort) | BMI (ortalama + aralık, metinsel) | Küme-içi (yüksek/orta/düşük yanıt kümeleri; BMI karşılaştırıcısı DEĞİL) | BMI ort. **23,2 kg/m², aralık 12,4–46,2**; %86 kadın, yaş ort. 45 (18–84). SD/n-küme detayı yok (K8 eksik) | PMID **37029308** (EXT_ID doğrulandı: hit=1, status ppublish, retract yok), DOI 10.1007/s10620-023-07921-5, PMCID PMC10352424, suppl=Y |
| A2 (MCAS) | MCAS GLP-1RA vaka serisi — adipozite SONUCU yok | Afrin vd. 2025, refrakter MCAS n=47 (ort. yaş 39, %89 kadın) | YOK (kilo/BMI/DXA sonucu abstract'ta raporlanmamış; obezite yalnızca GLP-1RA endikasyon cümlesinde geçer) | YOK (tek kollu vaka serisi; %89 klinik yarar iddiası ağırlık-sonucu değil) | Ağırlık/BMI mutlak değişim: raporlanmamış → K8 kurulamaz | PMID **40675372** (EXT_ID: hit=1, ppublish, retract yok), DOI 10.1016/j.amjms.2025.07.006 |
| A3 (MCAS-web) | MCAS-kohort ölçüm-protokolü taraması | Molderings/Häder kohortu (n=250) + Afrin kohortu + 703 şüpheli (31 iMCAS + 13 klonal) + kılavuzlar | Protokolde rutin boy/kilo/DXA: **YOK**. Tanı-işaretleri: serum triptaz + idrar mediyatörleri + KIT D816V. Kilo yalnızca GLP-1RA/obezite bağlamında geçer | Sonuç raporu: BMI yalnızca A1'de tanımlayıcı; diğerlerinde adipozite-sonuç raporlanmamış | Protokol-varlık: boy/kilo/DXA rutin yok → sonuç-yok | PMC10352424 (PMID 37029308); PMC5341697 (Afrin MCAS karakterizasyonu); JACI-In-Practice 2024 iMCAS prevalans (703); AAAAI 2019 + Kanada 2025 kılavuz özetleri (web, 2026-11-04) |
| B1 (KLONAL-ayrı) | İndolen SM + BMI + kontrol | Harcęko-Zielińska vd. 2024, indolen SM n=47 + sağlıklı kontrol n=18 | BMI (benzer; abstract-sayısal değer yok) | Sağlıklı kontrol (üçlü abstract-düzeyinde VAR, Fig/Tab doğrulanmadı) | Mutlak BMI değerleri abstract'ta yok → K8 kurulamaz (metinsel "benzer") | PMID **38282197** (hit=1, ppublish, retract yok), DOI 10.1002/clt2.12310, PMC10787583, suppl=Y |
| B2 (KLONAL-ayrı) | SM + obezite-prevalans + KV-olay | SM n=50 + yaş/cinsiyet-eşli kontrol n=50 (Atherosclerosis 2018) | Obezite-prevalansı (gruplar arası "benzer"; sayı yok) | Eşli kontrol | KV-olay **%20'ye karşı %6 (p=0,04)**; multivaryat SM OR **7,0 (%95 GA 1,3–37,6)**; total-K **5,1±1,1'e karşı 5,9±0,9 mmol/l**. Obezite mutlak n yok → K8 eksik | PMID **29227868** (hit=1, ppublish, retract yok), DOI 10.1016/j.atherosclerosis.2017.11.030 |
| B3 (KLONAL-ayrı) | ISM-şüpheli + BMI-modifiye tanı-doğruluğu | ISM-şüpheli n=194 (112 ISM + 82 non-ISM; JACI 2015) | BMI (>25 eşiği; triptazı yükselten karıştırıcı) | Alt-grup: >50 yaş + BMI>25'te MIMA AUC **0,93'e karşı** triptaz **0,74 (p=0,011)** | Eşik-dışı mutlak triptaz/BMI dağılımı yok → K8 eksik | PMID **25129675** (hit=1, ppublish, retract yok), DOI 10.1016/j.jaci.2014.05.047 |
| B4 (KLONAL-ayrı) | Mastositoz + DXA-kemik (ADİPOZİTE DEĞİL) | Ulivieri vd. 2020, CM/SM n=96 | DXA-kemik (BMD/BSI/TBS/HSA); yağ-kütlesi YOK | CM'ye karşı SM + triptaz-korelasyon | Triptaz-LBMD r=**-0,232 (p=0,022)**; TBS r=**-0,280 (p=0,005)**; L-BSI r=**0,276 (p=0,006)**. Yağ-kütlesi yok → adipozite üçlüsü YOK | PMID **32839841** (hit=1, ppublish, retract yok) |
| C (nüfus-dışı) | Triptaz-obezite sinyali (mastositoz/MCAS-kohortu DEĞİL) | Sivander vd. 2025, BOLD-Upsala popülasyon n=498 (≥40 yaş) | Obezite (ikili; BMI sürekli-karıştırıcı) | Obez/hipertansif/CAL'ye karşı diğerleri | Obezlerde triptaz daha yüksek (abstract; mutlak ng/mL yok → K8 eksik); CAL-triptaz yaş+BMI düzeltmesi sonrası tutarsız | PMID **40940435** (hit=1, epublish, retract yok), DOI 10.1038/s41598-025-18398-9, PMC12432152 |

- Dağılım ölçüsü: B2'de total-K SD var (±1,1 / ±0,9); A1/B1/B3/C'de SD/SEM/IQR Fig-düzeyinde doğrulanmadı → yok sayıldı.
- Baz değer (K8): Yalnızca A1 (23,2 + aralık) ve B2 (KV-olay %, lipid ort±SD) kısmi baz verir; BMI-SD, grup-n, yağ-kütlesi bazı hiçbir adayda Fig-düzeyinde yok.
- Doz-yanıt (K4): Kurulamaz (adipozite-maruziyet eğrisi yok).
- Zaman seyri / Dropout / ITT: Yok (tarama; kohort-kayıp bilgisi Fig-düzeyinde çekilmedi).
- Figürden-okunan ek veriler: Yok (figür okunmadı — K1).
- Sorgu-izi: Ana sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount'lar geçerlidir, indeks zamanla değişir.
- Geri çekilme: Doğrulan 6 PMID'in (37029308, 38282197, 29227868, 25129675, 40675372, 40940435 + 32839841) hiçbirinde `isRetraction` / geri-çekilme notu görülmedi (`publicationStatus` ppublish/epublish).

## VERİDEN ÇIKARDIĞIMIZ (K6 + K7)
- Ne gösteriyor: 2026-11-04 itibarıyla **MCAS-kohortunda Fig/Tab düzeyinde doğrulanmış kohort + adipozite-ölçümü + karşılaştırıcı üçlüsü BULUNAMADI**. En yakın MCAS adayı (Häder n=250) BMI'yi yalnızca tanımlayıcı baz olarak verir (23,2; aralık 12,4–46,2); BMI'ye göre küme-karşılaştırması yoktur. MCAS protokollerinde rutin boy/kilo/DXA ve raporlanmış adipozite-sonucu yoktur. Klonal-mastositoz satırında BMI/obezite ölçümü + kontrollü kohort abstract-düzeyinde vardır (B1/B2/B3) ancak **MCAS-hükmüne taşınamaz**; DXA-kemik (B4) yağ-kütlesi değildir.
- Ne göstermiyor / aşırı-okuma uyarısı: Bu YOKLUK, MCAS-adipozite ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig/Tab-doğrulanmış üçlünün bu tek sorguda bulunamadığını gösterir. Abstract'taki "BMI benzer" / "obezlerde triptaz yüksek" cümlelerinden etki çıkarılamaz (K1). GLP-1RA %89 yarar (A2) ağırlık-yararı değildir.
- K6 nedensellik etiketi: **K6-uygulanamaz** (maruziyet-sonuç çifti Fig-düzeyinde yok; nedensellik kurulamaz).
- K7 ters-nedensellik: **Değerlendirilemez** (BMI→triptaz karıştırıcısı B3'te geçer ama klonal-tanı bağlamıdır, MCAS'a taşınmaz; MCAS-satırında yön testi yok).
- İnsana çeviri mesafesi: Çok uzak — MCAS-kohortunda doğrulanmış adipozite-karşılaştırması sıfırdır (Fig-düzeyi).

## YAZAR İDDİASI (ayrı bölüm; veriyle uyumu)
- Häder vd. (A1): Üç küme (yüksek/orta/düşük ısıl-yanıt) klinik-alt-tiplendirme için anlamlıdır; tetikleyici-sınıflama tanı/tedaviyi kişiselleştirebilir. BMI iddiası yoktur (tanımlayıcıdır). Uyum: Değerlendirilemez (tam metin/Fig okunmadı).
- Afrin vd. (A2): GLP-1RA'lar refrakter MCAS'ta geniş yarar sağlayabilir; RCT gerekir. Ağırlık-ididası yoktur. Uyum: Değerlendirilemez (tam metin yok).
- Harcęko-Zielińska vd. (B1): Beslenme/BMI genel-popülasyona benzer; GİS-semptomlar mikrobiyota-zenginliği/triptaz-korelatlarıyla ilişkili olabilir. Uyum: Değerlendirilemez (Fig okunmadı; klonal satır).
- Diğer klonal yazarlar (B2/B3/B4/C): KV-risk, tanı-doğruluğu, kemik-geometri iddiaları bu kaydın konusu dışındadır; uyum değerlendirmesi yapılmadı.

## ZAYIFLIKLAR
- Metodolojik: (1) Ana sorgu TITLE_ABS-kısıtlıdır; başlık/özette geçmeyen kohort-BMI verisini kaçırır. (2) İlk-25 lite dilimi + odak-alt-sorgularla tarandı; 113 isabetin tamamı tek-tek elenmedi. (3) MCAS tanı-kriteri heterojendir (konsensüs-1/2, klonal/idiopatik ayrımı); kohort-tanımları birbiriyle karşılaştırılamaz. (4) T241 omurgası bilerek okunmadı; zincir bağı kurulmadı. (5) Klonal/MCAS ayrımı abstract-düzeyinde yapıldı; yanlış-sınıflama riski sürer.
- İstatistik: hitCount'lar anlıktır; abstract-sayılarına CI/güç uygulanamaz. Sıfır Fig-bulgusu, yokluğun kanıtı değildir.
- K11 finansman: Geçersiz-kılma değerlendirmesi yapılamaz (fon beyanı çekilmedi).
- K10 tekrarlanabilirlik: Sorgu dizeleri + tarih + EXT_ID-doğrulamalar birebir verildi; aynı REST ile tekrarlanabilir. Ancak indeks değişir; hitCount'lar 2026-11-04 anlıktır.

## BAĞLANTILAR (942-943'e bağ + veri açığı)
- 942-943'e bağ: Bu kayıt yeni iddia üretmez; görev gereği 942-943'e **askıda-bağ** olarak işaretlenir — MCAS-adipozite Fig/Tab üçlüsü doğrulanana dek 942-943'e kanıt taşınmaz (klonal B1/B2/B3 bu bağa dahil DEĞİLDİR).
- Madencilikten çıkan okunacaklar: Yok (görev tek arama ile sınırlı; yeni okuma önerilmedi).
- Açtığı veri açığı: (1) MCAS-kohortunda baz-BMI + DXA/yağ-kütlesi + karşılaştırıcılı (küme-içi veya kontrollü) Fig/Tab tablosu yoktur — A1'in tam-metnindeki Tablo 1/Fig 1'de BMI-dağılımının Fig-düzeyinde doğrulanması ilk açık. (2) MCAS GLP-1RA serisinde (A2) ağırlık/BMI-sonucunun raporlanıp raporlanmadığı (tam-metinde sonuç-tablosu var mı?) ikinci açık. (3) Klonal BMI/obezite verisi MCAS'a genellenemez — ayrı-kohort ihtiyacı sürer.
