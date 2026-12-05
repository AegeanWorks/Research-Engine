# VA-177 — 2024–2026 emülgatör-adipozite güncelleme (tek pencere-taraması)

## KÜNYE
- Tarih: 2026-11-04 / VA-177 güncelleme (yeni-pencere: 2024–2026)
- Verbatim sorgu: `(emulsifier OR carrageenan OR carboxymethylcellulose OR polysorbate) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Uç: `https://www.ebi.ac.uk/europepmc/webservices/rest/search` (`resultType=lite`, `pageSize=25`, `format=json`)
- Verbatim isabet: `hitCount=4735` (2026-11-04 çekimi). İlk 25 kayıt gıda-teknolojisi ağırlıklı, doğrudan adipozite RCT'si yok.
- PMID doğrulama: Europe PMC REST `query="<PMID>"` + `resultType=core`; `isRetracted/hasRetraction/hasCorrection/hasUpdate` alanları kontrol edildi.
- Omurga yeniden okunmadı (görev kısıtı). Chassaing-sonrası-insan-izlemi notu aşağıdadır.

## SINIFLANDIRMA
- Tür: pencere-taraması / güncelleme kaydı (VA-177 alturumu)
- Alan: emülgatör → adipozite / metabolik izlem (insan verisi öncelikli)
- Kapsam: 2024–2026; Chassaing FRESH (2022, pencere-dışı) kök kabul, yeniden okunmadı
- Sonuç sınıfı: doğrudan adipozite Fig-düzeyi aday **bulunamadı**; dolaylı 3 kayıt (aşağıda)

## TASARIM
- Adım 1 (verbatim): yukarıdaki dize aynen çalıştırıldı, `hitCount` + ilk 25 başlık kaydedildi.
- Adım 2 (hedefli tamamlayıcı, özgüllük için): `TITLE_ABS:emulsifier AND PUB_YEAR:[2024 TO 2026]`, `carrageenan AND obesity AND PUB_YEAR:[2024 TO 2026]`, DOI/PMID tekil çekimleri.
- Adım 3 (doğrulama): her aday PMID Europe PMC `core` kaydıyla başlık-dergi-yıl-DOI eşleştirildi; geri çekilme/düzeltme bayrakları okundu.
- Fig-düzeyi kuralı: yalnızca insan verisinde kilo/BMI/adipozite ya da doğrudan mekanik köprü (SCFA, mukus-içeri-sızma, geçirgenlik) figürü sayıldı.

## VERİ
- Verbatim sorgu-izi: `hitCount=4735`. Örnek ilk satırlar: `PMID 42829538` (hyaluronik-asit dondurma reolojisi), `PMID 42956873` (karragenan/CMC ambalaj filmi), `PMID 42833316` (polisakkarit nanokompozit). Neden: ilk küme alan-kısıtsız tam-metne düşüyor, `TITLE_ABS` yalnızca ikinci kümeye uygulanıyor → özgüllük düşük. Bu nedenle verbatim dize Fig-taramasına elverişsiz kaldı (sorgu-iz burada sabittir).
- Doğrulanmış kayıt 1: PMID `38663950` — Salame ve ark., Lancet Diabetes Endocrinol. 2024 May;12(5). DOI `10.1016/S2213-8587(24)00086-X`. Europe PMC `citedBy=46`; `isRetracted/hasRetraction/hasCorrection/hasUpdate` yok (boş).
- Doğrulanmış kayıt 2: PMID `40816342` — Wellens ve ark. (FOAM), Clin Gastroenterol Hepatol. 2026 Apr;24(4) (çevrimiçi 2025-08-13). DOI `10.1016/j.cgh.2025.08.005`. `Randomized Controlled Trial`; `citedBy=3`; geri çekilme/düzeltme bayrağı yok.
- Doğrulanmış kayıt 3: PMID `39870396` — Rytter ve ark., Gut. 2025 Apr;74(5). DOI `10.1136/gutjnl-2024-333925`. PMCID `PMC12013555`. `citedBy=16`; geri çekilme/düzeltme bayrağı yok.
- Chassaing-sonrası-insan-izlemi notu: FRESH CMC kontrollü-beslenme çalışması pencere-dışında (2022) bırakıldı, yeniden okunmadı. Pencere-içinde insan hattı: FOAM 5-emülgatör plasebo-kontrollü RCT (2024 ECCO DOP86 ön-bildiri → 2025/2026 tam metin) + MBRA in-vitro duyarlılık modeli (Gut 2025). NutriNet-Santé hattı metabolik uçla (T2D 2024) sürüyor; doğrudan obezite-insidansı emülgatör kaydı bu pencerede Fig-düzeyinde yakalanmadı.

## VERİDEN ÇIKARDIĞIMIZ
- Doğrudan iddia (adipozite): **bulunamadı**. Verbatim + hedefli taramada 2024–2026 insan verisinde emülgatör → kilo/BMI/obezite birincil-sonlanımlı Fig-düzeyi RCT/kohort figürü yok.
- Dolaylı 1 (FOAM, n=60, analiz n=58): 2-hafta emülgatörsüz diyet sonrası kolesterol düşüşü (`p=.00006`); 4-hafta eklemede plaseboya karşı CMC grubunda tüm kısa-zincirli yağ asitleri daha düşük, karragenanda taban çizgisine karşı transsellüler geçirgenlik artışı (`p=.04`); fekal kalprotektin/CRP/LBP ve metabolik panelde grup farkı yok; medyan kilo değişimi `-0,1 kg`.
- Dolaylı 2 (NutriNet-Santé, n=104139, 1056 T2D, ~6,8 yıl): toplam karragenan `HR 1,03 [1,01–1,05]` /100 mg-gün; guar gam `HR 1,11 [1,06–1,17]` /500 mg-gün; ksantan `HR 1,08 [1,02–1,14]` /500 mg-gün (çok-değişkenli Cox, BMI dahil ayarlı).
- Dolaylı 3 (MBRA/Gut 2025): CMC duyarlılığı bazal metagenom imzasıyla öngörülebildi; MBRA-duyarlı insan mikrobiyotası `IL-10-/-` germ-free farede CMC ile kolit yaptı, dirençli yapmadı.

## YAZAR İDDİASI
- Wellens ve ark.: emülgatörler SCFA'yı düşürdü; inflamasyon/metabolik uçlarda fark yok; emülgatör-kısıtlaması bağırsak açısından yararlı olabilir, ileri araştırma gerekir.
- Salame ve ark.: çeşitli emülgatörlerle T2D riski arasında doğrudan ilişki; düzenleyici yeniden-değerlendirme için ek araştırma gerekir.
- Rytter ve ark.: bireysel emülgatör duyarlılığı bazal mikrobiyotanın sonucudur ve öngörülebilir; kişiselleştirilmiş-beslenmeye yol açar.

## ZAYIFLIKLAR
- Verbatim dize özgüllüğü düşük (`4735` isabet); Fig-hükmü hedefli tekil-kayıt doğrulamasına dayanır, tam pencere-el taraması değildir.
- FOAM: kısa süre (4 hafta ekleme), küçük kollar (~10/kol), keşifsel; kilo birincil değil, ağırlık değişimi klinik olarak anlamsız düzeyde.
- Salame: gözlemsel; kalıntı-karıştırma ve ölçüm-hatası dışlanamaz; sonlanım T2D, adipozite değil (BMI yalnızca kovaryat).
- Rytter: duyarlılık imzasının klinik kilo-sonlanımına köprüsü yok; fare-transplant nedensellik köprüsü sınırlı genellenebilirlik taşır.
- Geri çekilme taraması çekim-anlıktır (2026-11-04); kayıt bayrakları değişebilir.

## BAĞLANTILAR
- Verbatim REST (lite, 25): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%28emulsifier%20OR%20carrageenan%20OR%20carboxymethylcellulose%20OR%20polysorbate%29%20AND%20TITLE_ABS%3A%28weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity%29%20AND%20PUB_YEAR%3A%5B2024%20TO%202026%5D&format=json&pageSize=25&resultType=lite`
- PMID çekimleri (`query="<PMID>"`, `resultType=core`): `38663950`, `40816342`, `39870396` (üçü de Europe PMC'de başlık-dergi-yıl-DOI eşleşti).
- DOI'lar: `10.1016/S2213-8587(24)00086-X`; `10.1016/j.cgh.2025.08.005`; `10.1136/gutjnl-2024-333925`.
