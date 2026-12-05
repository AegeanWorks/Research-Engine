# ÇALIŞMA KAYDI — Fretes 2023, Şili LFLA okul-sonrası telafi (longitudinal)

> Arama künyesi (tek dize, aynen): TITLE_ABS:(advertising OR marketing) AND TITLE_ABS:(obesity OR weight) AND TITLE_ABS:(null OR longitudinal OR "no effect" OR compensation) · Endpoint: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>&format=json&pageSize=100&resultType=core · Tarih damgası: 2026-11-04 · hitCount: 504 (2026-11-04 çekildi) · Bu kayıt ilk 600 kaydın başlık + policy-filtreli (ban/restriction/law/Ofcom/Quebec/Chile/TfL) kürasyonundan Fig-düzeyine yükselen 3 çalışmadan biridir (K5-telafi).
> Akut-lab değildir: serbest-yaşam longitudinal politika değerlendirmesi; akut-etiket gerekmez.

---

## KÜNYE
- **Başlık:** Changes in children's and adolescents' dietary intake after the implementation of Chile's law of food labeling, advertising and sales in schools: a longitudinal study.
- **Yazarlar / yıl / dergi:** Fretes G, Corvalán C, Reyes M, Taillie LS, Economos CD, Wilson NLW, Cash SB / 2023 / Int J Behav Nutr Phys Act 20:40
- **DOI / PMID:** 10.1186/s12966-023-01445-x / PMID 37016430 · PMCID PMC10074676 (Europe PMC 2026-11-04 doğrulandı)
- **Tam metne erişildi mi:** evet (PMC OA tam-metin; Tablo 1–3 + Fig 1 okundu)
- **Supplement okundu mu:** evet (Ek Dosya 1 Tablo S1–S11; duyarlılık S6–S11 ana metinle birlikte okundu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5-aleyhte ajanı

## SINIFLANDIRMA
- **D kodu:** D9 (kontrolsüz pre-post longitudinal politika değerlendirmesi; okul-içi yasak + etiket + pazarlama paketi; kontrol birimi yok, fixed-effects)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gerçek popülasyon politikası (Şili LFLA faz 1–2, 2016–2019) ; insanda ölçülen aralık = kendisi (yapay doz yok) ; oran = 1.0 kat
- **İlgili katman(lar):** L1 (alım — 24-saat recall ile konum-bazlı enerji-%si)
- **İlgili hipotez kartı/kartları:** H01-adjacent (reklam-kısıtı → alım → kilo zinciri; alım basamağı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel politika değerlendirmesi; telafi/ikame testi)

## TASARIM
- **Model sistemi:** insan; Şili Santiago düşük-orta SES mahalleler; FECHIC çocuklar 4–6 yaş + GOCS adolesanlar 12–14 yaş
- **n:** toplam 643 (çocuk 349 + adolesan 294) ; grup başına aynı bireyler (within-subject fixed-effects) ; **biyolojik replikat** 643 / teknik replikat yok
- **Süre:** 2016 (pre) → 2017/2018 (+2019 çocuklar); yılda tek 24-saat recall (Ocak–Temmuz); faz 1 Haz-2016, faz 2 Haz-2018
- **Maruziyet / müdahale:** LFLA paketi: (a) "high-in" FOP uyarı etiketi, (b) <14 yaşa yönelik gıda reklam yasağı, (c) okul-içi satış/tanıtım/okul-yemeği yasağı (okul-çevresi hariç)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (kontrolsüz pre-post; her yıl 2016 bazala karşı; konum-kontrolleri: sonuç-dışı konum tüketimi kovaryat)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (diyetisyen görüşmeciler)
- **Birincil sonlanım (önceden belirlenmiş):** okulda tüketilen enerjinin toplam-şeker-%si, doymuş-yağ-%si, sodyum mg/100 kcal (OSF bhscu ön-kayıtlı); sekonder: ev + diğer-konum
- **Ölçüm yöntemi:** SER-24 yazılımı + USDA çok-aşamalı yöntem + USDA Kompozisyon DB (sabit DB → yalnızca davranış değişimi; reformülasyon yakalanmaz); konum: ev / okul / diğer (arkadaş-evi, restoran, sinema, sokak)
- **Kayıt (registry) no ve protokol uyumu:** OSF bhscu (hipotez + değişken + analiz ön-kayıtlı); K9 — sonlanım korunmuş

### Tasarım kontrol listesi
Hayvan/hücre değil — uygulanamaz. İnsan-politika notu: yaş-büyümeyle politika-etkisi ayrıştırılamaz (yazarın birinci sınırlılığı); tek-recall/gün; yalnızca hafta-içi duyarlılığı aynı sonuç.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (2016 bazal, ort [%95 CI]) | Müdahale (mutlak fark, pp veya mg/100 kcal [%95 CI]) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Çocuk okul toplam-şeker-%si (n=349) | 27.2 [24.5, 29.9] | 2017 −0.6 [−4.3, +3.2]; 2018 −4.5 [−8.0, −0.9]*; 2019 −11.8 [−15.4, −8.3]* | −11.8 pp (2019) | −%43 (27.2→~15.4) | *p<0.005 | Tab 2 (adj) |
| Çocuk okul doymuş-yağ-%si | 5.5 [4.9, 6.2] | 2019 −1.1 [−1.9, −0.2]* | −1.1 pp | −%20 | *p<0.005 | Tab 2 |
| Çocuk okul sodyum mg/100 kcal | 50.3 [44.8, 55.7] | 2019 −10.3 [−18.1, −2.5]* | −10.3 | −%20 | *p<0.005 | Tab 2 |
| Çocuk DİĞER-konum toplam-şeker-%si | 10.5 [8.5, 12.6] | 2017 +4.3 [+1.2, +7.4]*; 2018 +6.5 [+3.1, +9.8]*; 2019 +5.8 [+2.4, +9.2]* | +5.8 pp (2019) | +%55 | *p<0.005 | Tab 2 |
| Çocuk DİĞER-konum doymuş-yağ-%si | 3.6 [2.8, 4.3] | 2017 +1.7 [+0.6, +2.8]*; 2018 +1.3 [+0.3, +2.4]*; 2019 +1.2 [+0.2, +2.2]* | +1.2 pp | +%33 | *p<0.005 | Tab 2 |
| Çocuk DİĞER-konum sodyum | 34.1 [27.0, 41.2] | 2017 +16.4 [+5.5, +27.3]*; 2018 +19.7 [+8.7, +30.7]*; 2019 +20.8 [+9.7, +31.8]* | +20.8 | +%61 | *p<0.005 | Tab 2 |
| Çocuk TOPLAM-gün toplam-şeker-%si | 28.4 [27.6, 29.3] | 2019 −2.4 [−3.6, −1.2]* | −2.4 pp | −%8 | *p<0.005 | Tab 2 |
| Çocuk TOPLAM-gün doymuş-yağ-%si | 9.8 [9.5, 10.1] | 2019 +0.4 [−0.1, +0.9] (AD) | +0.4 pp | +%4 | AD | Tab 2 |
| Çocuk TOPLAM-gün sodyum | 118.8 [114.5, 123.1] | 2019 +5.4 [−0.9, +11.6] (AD) | +5.4 | +%5 | AD | Tab 2 |
| Adolesan okul toplam-şeker-%si (n=294) | 19.5 [17.3, 21.6] | 2018 −5.3 [−8.4, −2.2]* | −5.3 pp | −%27 | *p<0.005 | Tab 3 (adj) |
| Adolesan okul doymuş-yağ-%si | 7.6 [6.8, 8.4] | 2018 −1.5 [−2.7, −0.3]* | −1.5 pp | −%20 | *p<0.005 | Tab 3 |
| Adolesan DİĞER-konum toplam-şeker (2017) | 9.5 [7.3, 11.8] | 2017 +4.2 [+0.9, +7.6]*; 2018 +2.5 [−0.8, +5.8] (AD) | +4.2 pp | +%44 | *p<0.005 | Tab 3 |
| Adolesan DİĞER-konum sodyum | 31.2 [24.1, 38.4] | 2017 +20.7 [+9.8, +31.6]*; 2018 +20.2 [+7.9, +32.4]* | +20.2 | +%65 | *p<0.005 | Tab 3 |
| Adolesan TOPLAM-gün toplam-şeker | 21.6 [20.7, 22.7] | 2018 +0.4 [−1.0, +1.8] (AD) | +0.4 pp | +%2 | AD | Tab 3 |
| Adolesan TOPLAM-gün sodyum | 131.3 [126.0, 136.5] | 2018 +8.4 [+0.5, +16.3]* (ARTIŞ) | +8.4 | +%6 | *p<0.005 | Tab 3 |
| Konum-paylaşımı (enerji) | Fig 1: ev+okul payı düşer, diğer-konum payı artar (2016→2019) | — | — | — | betimsel | Fig 1 |

- **Dağılım ölçüsü:** ort [%95 CI] (fixed-effects marjinal); Tab 1'de SD ayrıca
- **Baz değer (baseline) ve mutlak ölçek:** okul günlük enerjinin %20.6 (çocuk) / %26.3 (adolesan); ev %69.3/%65.1; diğer %10.1/%8.6 (Tab 1 + Tab S2/S3); okul-kazanımı küçük havuzda, telafi büyük-dışı havuzda değil ama yön-ters
- **Doz–yanıt (K4):** tek politika, eşik-sıkılaşmasıyla okul-etkisi büyür (faz 2'de okul düşüşü derinleşir) ama diğer-konum artışı da sürer — gradyan okul-içi, net-günde yok
- **Zaman seyri:** okul düşüşü 2018'de başlar, 2019'da derinleşir; diğer-konum artışı 2017'den itibaren her yıl anlamlı (erken telafi)
- **Etki büyüklüğü (standardize):** raporlanmadı; ham: okul −11.8 pp'ye karşı diğer +5.8 pp + ev-değişimi → toplam-gün yalnızca −2.4 pp (çocuk-şeker), yağ/sodyum toplam-günde AD/artış
- **Dropout / kayıp veri:** tüm-dalga kısıtı (4/3 yıl eksiksiz); pooled-duyarlılık (S7) yönü değiştirmedi, yalnızca sodyum-anlamlılıkları oynadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 konum-paylaşımı (okul↓, diğer↑); Tab S6–S11 duyarlılık (aykırı-%99 hariç, hafta-içi-only, mixed-effects) hükmü değiştirmedi

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Okul-içi yasak hedef-konumda çalışıyor (çocuk-şeker −11.8 pp, 2019) ama aynı bireyler okul-dışında telafi ediyor (diğer-konum şeker +5.8 pp, yağ +1.2 pp, sodyum +20.8). Net-gün tablosu zinciri kırar: çocuk toplam-şeker yalnızca −2.4 pp (okul-kazanımının ~1/5'i), toplam-yağ AD (+0.4), toplam-sodyum AD (+5.4); adolesanda toplam-şeker AD (+0.4), toplam-sodyum ARTIŞ (+8.4, anlamlı). Yasak bir kanalı kapatır, alım başka kanala taşınır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Ağırlık/BMI ölçülmedi — kilo-hükmü vermez; yalnızca alım-telafisi üzerinden zincirin "yasak→net-alım" basamağını çürütür. Paket-bileşen (etiket vs reklam vs okul-satışı) ayrıştırılamaz; reklam-payına özgülenemez.
- **Nedensellik etiketi (K6):** KATKILI-reddi (net-alım için) · **Gerekçe:** within-subject fixed-effects + ön-kayıt + çoklu-duyarlılık tutarlılığı; ama kontrolsüz pre-post (yaş-büyümesi karıştırıcısı açık, KORELE'ye indirgenebilir)
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (politika→alım yönü açık; sorun yaş-karıştırıcısı, ters-nedensellik değil); konum-içi karşılaştırma kısmi ayrıştırıcı (okul↓ vs diğer↑ aynı bireyde)
- **İnsana çeviri mesafesi:** doğrudan hedef popülasyon (Şili düşük-orta SES); okul-çevresi muafiyeti telafiyi büyüten tasarım-özelliği — genelleme bu muafiyetle sınırlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Okulda düşüş var ama okul-dışı ortamlarda telafi-edici davranış kanıtı bulduk; okul-tek-başına genel diyeti iyileştirmeye yetmez, başka ortamlara da eylem gerekir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok (yazar telafiyi "kısmi" diye niteler; toplam-gün yağ/sodyum AD + adolesan-sodyum artışı bu nitelemeyi destekler)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kontrol grubu yok (DID imkânsız); tek 24-saat recall/yıl (grup-ortalaması için geçerli, bireysel-gün için değil); sabit USDA DB → reformülasyon katkısı dışlanır (yalnızca davranış); yaş-büyümesi + politika iç-içe (2–3 yıl izlem)
- **İstatistik sorunları:** çoklu konum×besin (şişme riski; yazar *p<0.005 eşiğiyle dizginler); kayıp-dalga dışlaması (seçim yanlılığı; S7 pooled aynı yön)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Bloomberg Philanthropies + Gates/IDRC/FONDECYT; çıkar beyanı yok
- **Tekrarlanabilirlik (K10):** okul-dışı telafi örüntüsü her iki kohortta + her üç besinde tekrarlandı (iç-tekrar); bağımsız tekrar yok

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** H01-adjacent "reklam/yasak→net-alım düşüşü" basamağı (okul-kazanımı net-güne taşınamaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Taillie satın-alma serisi (hane-satınalımı vs konum-telafisi); Macul okul-çevresi zonlama pilotu (yazarda atıf)
- **Açtığı veri açığı:** kontrol-bölgeli/DID tasarımlı yasak + ALIM + BMI üçlü-sonlanımlı değerlendirme yok (veri-aciklari'na aday)
