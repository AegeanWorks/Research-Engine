# ÇALIŞMA KAYDI — va189-seri-avi (T431 VA-189: kesintisiz-PFAA-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (PFOA/PFOS/GenX × trend/NHANES/biyomonitoring × obezite/BMI).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/INDEX/chunk/peer/trap'a dokunulmadı; H-kartı/omurga yeniden okunmadı.

---

## KÜNYE
- **Başlık:** Kesintisiz PFAA-obezite zaman-serisi var mı? (Europe PMC + PubMed-web, 2026-11-06 damgalı; analit: PFOA/PFOS/GenX)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seriler VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** kısmi — en yakın seri (Lin ve ark. 2021, PMID 34333293) yazar-metin kopyası PMC8490287 üzerinden tam-metin-gövde + Tablo + Fig-açıklaması düzeyinde okundu (Fig-nokta-digitizasyonu yapılmadı); diğer tüm adaylar özet/başlık düzeyinde → **TASLAK, iddia üretmez**
- **Supplement okundu mu:** hayır (Lin 2021'de `hasSuppl:Y` bayrağı var, açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T431 VA-189 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig-noktası yeniden-digitize edilmedi; tüm sayılar gövde-tablo/Fig-yönü + özet-alıntı düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok (bu turda kurulmadı) ; oran = kurulamaz
- **İlgili katman(lar):** L2 (maruziyet-trendi / biyomonitoring) — kesin katman eşleşmesini ana oturum yapar
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (ekolojik/tekil-matriksli trendler insan-obezite-serisi SAYILMAZ, aşağıda ayrı tutuldu)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (`resultType=core`) + alt-sorgular + PubMed E-utilities tamamlayıcı + 1 tam-metin (PMC) Fig-kontrolü; damga tarihi 2026-11-06
- **n:** ana sorgu **69 isabet** (Europe PMC REST, core, `hitCount=69`); 69/69 başlık tek-tek tarandı (25 + 25 + 19, cursor-ile)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(PFAS OR PFOA OR PFOS OR GenX) AND TITLE_ABS:(trend OR NHANES OR biomonitoring) AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 34333293, 39319151, 30408670, 37561199, 36334774, 32315828, 34858347, 42202630, 39848516, 38787093) + retraction taraması (5/5 `hitCount=0`) + PubMed E-utilities (101 sonuç, en-yeni-10 başlık-kontrolü) + alt-sorgular (GenX-özel 0; NHANES×obezite 36)
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) PFAA/PFAS insan-dokusu (serum/plazma) ölçümü + ≥2 zaman-noktalı seri + obezite/BMI eş-zamanlı ölçümü (aynı popülasyon, ulusal-kayıt/kohort/sentinel; ≥2 nokta Fig/Tab), (b) K8 (mutlak + baz + payda + dönem + n) Fig/Tab/tam-metin-gövdeden, (c) süt/hava/ekolojik-tekil-matris + tek-noktalı kesit + derleme + BMI-yalnızca-kovaryat seri SAYILMAZ; GenX/yeni-nesil ayrı satırda izlenir
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması + PubMed E-utilities sayımı + 1 tam-metin Fig/Tab-dörtlü (matriks+yöntem+dönem+n) kontrolü (Lin 2021)
- **Kayıt (registry) no ve protokol uyumu:** uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | 69 kayıt (2026-11-06 Europe PMC REST, core, `hitCount=69`) — 69/69 başlık okundu (s.1: 1-25, s.2: 26-50, s.3: 51-69), üç-kavramı Fig/Tab düzeyinde birlikte taşıyan eklemli seri YOK | — | — | — | Europe PMC REST (hitCount=69, cursor `AoIIQE82jyg1Mzc3MzkyMQ==` → `AoIIP/E9uyg1MDE2MDczMA==`) |
| Uygun PFAA-obezite/BMI zaman-serisi (≥2 nokta + eş-ölçüm) | beklenen ≥1 | 0 (sıfır) | — | — | — | bu kayıt (tarama) |
| En yakın seri-1: DPP/DPPOS + NHANES aşırı-kilo/obez longitudinal-karşılaştırma [TAM-METİN OKUNDU, Fig-noktası digitize edilmedi] | — | Lin ve ark. Environ Int 2021;157:106789 (PMID 34333293, doğrulanmış; `inEPMC:Y/inPMC:Y`, PMCID PMC8490287 yazar-metin kopyası, `hasSuppl:Y` açılmadı, citedBy 53, retraction `hitCount=0`). DPP/DPPOS: n=957 prediyabetik erişkin (yaşam-tarzı 481 / plasebo 476; %65,3 kadın; BMI <25: 9, 25-29,9: 308, 30-34,9: 238, 35-39,9: 251, 40+: 151), 2689 ölçüm: 878 (1996-98) + 1134 (1999-2001) + 677 (2011-12). NHANES: 11.418 ≥25y, 8.854 BMI≥24, 8 cycle 1999-2000→2015-16 (cycle-n BMI≥24: 753/1037/1002/1243/1352/1035/1237/1195). Fig 1 yönü: PFOS, PFOA, PFHxS, EtFOSAA, MeFOSAA 2000-sonrası düşüş; PFNA 2000→2012 artış, NHANES'te 2012-sonrası düşüş. Tab 3 yarılanma-süresi: PFOS 7,23 (6,81-7,70), n-PFOS 6,71 (6,32-7,14), Sm-PFOS 8,48 (7,93-9,12), PFOA 10,19 (9,45-11,04), n-PFOA 12,38 (11,35-13,61), Sb-PFOA 3,85 (3,66-4,06), PFHxS 17,56 (14,67-21,86), EtFOSAA 3,39 (3,25-3,55), MeFOSAA 4,59 (4,34-4,88) yıl | — | — | Tab 3 %95 GA (yukarıda) | PMC8490287 tam-metin gövde (Tab 1/Tab 2/Tab 3 + Fig 1/Fig 2 açıklaması; nokta-değeri taşınmadı) |
| Seri-1'de obezite/BMI eş-seri kolu | beklenen ≥1 tabaka | 0 — BMI dahil-kriteri/kovaryattır, sonlanım-trend değildir: "NHANES BMI≥24 ortalamaları genel erişkin ortalamasından farksız" (gövde-beyanı); "tedavi-kolu ve bazal BMI PFAS ile ilişkisiz" (GEE, gövde-beyanı). Obezite-prevalans/BMI-ortalaması zaman-serisi YOK → eş-seri kriterine girmez | — | — | — | aynı tam-metin (SONUÇ gövdesi) |
| En yakın seri-2: erken-yaşam longitudinal PFAS [TASLAK — kapalı, özet-düzeyi] | — | Shanghai Doğum Kohortu (PMID 42202630, doğrulanmış; `inPMC:N`, kapalı): 3089 çocuk (1635'inde ≥2 ölçüm), kord-kanı + 2/4/7 yaş, 32 PFAS. Doğum→7y: PFCA/PFSA yılda ~%6-32 artış; 6:2 ve 8:2 Cl-PFESA yılda ~%7-15 düşüş. BMI-for-age birim-başına çoğu PFCA/PFSA'da %3-7 yükseklik (kesitsel kovaryat-beyanı, obezite-trend DEĞİL) | — | — | — | Europe PMC core özet (Fig/Tab açılmadı → TASLAK) |
| PFAS-tekil ulusal seriler (önceki-tur Fig-alıntısı, D4, hükme girmez) | — | Botelho 2025 CDC NHANES referansı (PMID 39848516, doğrulanmış): 1999-2000→2017-Mar2020 GM düşüş PFOS %87, PFOA %74, PFHxS %52; PFNA 1999-2000→2009-10 %130 artış, sonra %63 düşüş, net %16 düşüş. Pan 2024 (PMID 38787093, n=13.887, K12f-TASLAK): PFOA 4,5→1,4 ng/mL (AAPC −6,7; −9,0/−4,3), PFOS AAPC −8,8 (−10,8/−6,7). Yazar-beyanı: "asosiasyon analizi değildir"; BMI-grupları arası yarı-ömür farkı yok (atıf-düzeyi) | — | — | Pan AAPC %95 GA (yukarıda) | va170-pfas-serum-trend kaydı (bu turda yeniden-digitize edilmedi) |
| GenX / yeni-nesil kolu | beklenen ≥1 | 0 — `TITLE_ABS:(GenX OR HFPO-DA OR ADONA OR F-53B) AND TITLE_ABS:(trend OR NHANES OR biomonitoring) AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=0`** (2026-11-06). 69'luk listede GenX-başlıklı kayıt YOK. Tek istisna-işaret: Shanghai'da Cl-PFESA (F-53B-sınıfı) düşüşü (PFAS-tekil, obezite-eşli DEĞİL, TASLAK) | — | — | — | Europe PMC REST alt-sorgu + başlık-taraması |
| Kesitler (seri DEĞİL) | — | 39319151 Heliyon 2024 (doğrulanmış, açık): NHANES 2011-18, 1022 adolesan + 3274 erişkin, PFAS×lean-mass-kesiti + WQS-karışım (trend YOK). 30408670 Sci Total Environ 2019 (doğrulanmış, kapalı): NHANES 2005-14 N=3629, obezite-tabakalı PFAS×lipid regresyonu (tek-havuz, trend YOK). 36334774 Environ Pollut 2023 (doğrulanmış, kapalı): HBM4EU 9-ülke 1957 adolesan, PFAS×BMI-z-kesiti. 32315828 Environ Res 2020 (doğrulanmış): NHANES 2013-14 tek-cycle 3-11y PFAA-karışım×BMIZ-kesiti. 37561199 Eur J Pediatr 2023 (doğrulanmış, kapalı): NHANES 2015-18 adolesan PFAS×ağırlık/boy/BMI-kesiti. 42431848 (doğrulanmış, açık): konjener-spesifik PFAS×obezite-metabolik-fenotip multimodel (kesit) | — | — | — | özet/başlık (kesit; üçlüye giremez) |
| Derleme (seri DEĞİL) | — | Mohanto ve ark. Front Endocrinol 2021 (PMID 34858347, doğrulanmış; PMCID PMC8632231, açık): "Life-Time Environmental Chemical Exposure and Obesity" derlemesi; birincil seri değil | — | — | — | lite-meta (derleme) |
| Gebe-serisi (eş-seri DEĞİL) | — | Hokkaido 2003-11 gebe PFAS temporal-trendi (PMID 29758015, doğrulanmış, açık, n=2123): gebe-matrikli PFAS-tekil trend; obezite/BMI eş-serisi taşımaz | — | — | — | özet (AYRI) |
| PubMed serbest-metin tamamlayıcı | — | `(PFAS OR PFOA OR PFOS OR GenX) AND (trend OR NHANES OR biomonitoring) AND (obesity OR BMI)` → **E-utils `count=101`** (2026-11-06); en-yeni-10 başlık-kontrolü: 42431848 + 42372196 + 42275870 (itfaiyeci-mesleki) + 42202630 (Shanghai, yukarıda) + 41967749 (SWAN-metabolik-sendrom) + 41765665/41763473/41325715/41314137 (üreme/kardiyometabolik-kesitler). Eklemli seri web'de de YOK | — | — | — | NCBI E-utils esearch 2026-11-06 |
| PMID doğrulama | 10/10 bulundu | 34333293, 39319151, 30408670, 37561199, 36334774, 32315828, 34858347, 29758015, 42202630, 42431848 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (retraction-taraması 34333293/39319151/30408670/39848516/38787093'te `hitCount=0`) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanamaz (ortak seri yok; seri-1 oranlarına CI hesaplanmadı — Tab 3 GA'ları yazarın-kendi, iddia üretilmiyor)
- **Baz değer ve mutlak ölçek (K8):** Ortak (PFAS×obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). PFAS-tekil K8 Lin 2021'de tam (Tab 2 dönem+n dörtlüsü + Fig 1 GM-yönü + Tab 3 yarılanma); ancak obezite kolu olmadığı için üçlü-kritere girmez. Obezite-tekil K8 önceki-tur Fig-alıntısıdır (Zhang 2026 ABD-obezite: ~%15 [1976-80] → %42,4 [2017-18] → %40,3 [2021-23]) — bu turda yeniden-digitize edilmedi → D4 tavanında alıntı, hükme girmez.
- **Doz–yanıt (K4):** uygulanmaz (eklemli seri yok). NOT: Shanghai'da "BMI-for-age birim-başına %3-7" beyanı doz-yanıt DEĞİLDİR (kesitsel kovaryat, kapalı, TASLAK).
- **Zaman seyri:** ≥2 zaman-noktalı PFAA-obezite/BMI eş-serisi 69 + PubMed-101 taramasında YOK. PFAS-tekil seyir: legacy düşüş-2000-sonrası (Lin Fig 1 + Botelho/Pan alıntısı); PFNA 2000→2012 artış-sonrası-düşüş; Cl-PFESA erken-yaşam düşüşü (TASLAK); yeni-nesil ulusal-trend YOK.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 (69 ana-sorgu başlığı + PubMed en-yeni-10 + 10 PMID-doğrulama; tam-metin madenciliği Lin-dışı yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür-noktası taşınmadı kuralı gereği tablo-dışı sayı taşınmadı; özet-sayıları yukarıda TASLAK-işaretli satırlardadır; Lin-sayıları gövde-tablo düzeyindedir)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) PFAA-obezite/BMI eş-serisi YOK. En yakın kayıt (Lin 2021, DPP/DPPOS + NHANES) gerçek bir longitudinal + ulusal-tekrarlı-kesitsel PFAS karşılaştırmasıdır ancak BMI yalnızca dahil-kriteri/kovaryattır: NHANES BMI≥24 ortalamaları genel-erişkin ortalamasından farksızdır ve DPP'de bazal-BMI PFAS ile ilişkisizdir. Yani PFAS-düşüşü obezite-trendiyle eşlenmemiştir. GenX/yeni-nesil kolu tamamen boştur (alt-sorgu 0).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "PFAS-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Lin'deki yarılanma-süreleri (PFOS ~7,2y / PFOA ~10,2y / PFHxS ~17,6y) "içsel yarı-ömür" olarak OKUNAMAZ (yazarlar açıkça süregelen-maruziyet altında "görünür" yarılanma der; yukarı-yanlı). Shanghai'daki "%3-7/BMI-birimi" popülasyon-etki-kanıtı değildir (tek-kohort kesitsel-kovaryat, kapalı, TASLAK). SWAN-karşılaştırması (daha-kısa yarılanma, daha-düşük BMI-aralığı) farmakokinetik-tartışmadır, obezite-serisi değildir.
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: Lin-tartışmasındaki ek-karıştırıcılar (menstrüasyon/parite/emzirme-yoluyla atılım, menopozda-yüksek PFOA/PFNA) kesit-assosiasyonların yönünü bulandırır; veri olmadan yön iddia edilmez. Kod-varlığı/tanı-kararlılığı notu bu VA'da geçersizdir (biyomonitoring-serisi aranır).
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Lin ve ark.: PFOS-düşüşü ABD-üretici-fazout zamanlamasıyla uyumlu; erkeklerde ve Siyah-katılımcılarda PFOS/PFNA daha-yüksek (maruziyet-paterni/metabolizma/eliminasyon-farkı hipotezi); ulusal politika + endüstri-uyumu popülasyon-maruziyetini düşürdü ("başarı" çerçevesi). Shanghai (özet): erken-yaşam PFCA/PFSA-artışı + ailenin-eğitim/konut-tabakalanması. Pan/Botelho (önceki-tur): izleme-önceliklendirme çerçevesi, asosiasyon-kurulmadan.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Lin-yönü (düşüş + PFNA-istisnası) kendi-gövdesinde (Fig 1 + Tab 3 GA) tutarlıdır ancak obezite-kolu taşımadığı için eklemli-ölçekte okunamaz. Yazarların "politika-başarısı" çerçevesi ekolojik-okumadır, eklemli-kanıt değildir. Diğer iddialar kapalı-metindir (Fig-görülmedi) ve bu kayıtta hükme girmez.
- **Önceki-tur Fig-alıntısı (hükme girmez, D4 tavanı):** Botelho 2025 NHANES GM-serisi (PFOS %87 / PFOA %74 düşüş) + Pan 2024 AAPC-serisi (n=13.887) + Zhang-2026 obezite-makası (~%15→%42,4→%40,3). Makas (PFAS-düşüş × obezite-artış) önceki-turun ham-makasıdır; bu turda yeniden-iddia yazılmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Aleyhte-veri (dolu — makası/iddiaları zayıflatan her satır):**
  1. Lin-BMI-farksızlığı (tam-metin): NHANES BMI≥24 ortalamaları genel-erişkinle farksız + DPP'de bazal-BMI-ilişkisizliği — BMI-tabakalı-maruziyet-farkı beklentisini zayıflatır; ters-yön-kanıtı DEĞİL, eş-seri-YOK-kanıtıdır.
  2. Yarılanma-yukarı-yanlılığı (yazar-kabulü): süregelen-maruziyet + 2001-2010 ölçüm-boşluğu (pik kaçmış olabilir) → PFOA/PFHxS yarılanmaları olduğundan-uzun görünür; "kalıcılık-kanıtı" olarak okunamaz.
  3. PFNA-makası (tam-metin): PFNA 2000→2012 artarken PFOS/PFOA düştü — "tüm-PFAS-bitti" okumasını bozar; ikame-makasının ham-göstergesidir.
  4. Yeni-nesil-boşluğu: GenX-alt-sorgu 0 + 69-listede GenX-başlığı yok — legacy-düşüş yeni-nesil-güvenliğine genellenemez (ikame-tavanı).
  5. Önceki-tur makası (D4-alıntı, hükme girmez): legacy ~%52-87 düşüşe karşı obezite ~%15→%42,4 artışı — ekolojik-makas, eklemli-kanıt DEĞİL (matriks+ülke+dönem farklı; Pan açıkça asosiasyon-kurmaz).
  6. Shanghai-tavanı (TASLAK): %3-7/BMI-birimi tek-kohort kesitsel-kovaryattır; 3089-çocuk kohortu ulusal-obezite-serisi yerine konamaz.
  7. Atılım-karıştırıcı-tavanı: menstrüasyon/parite/emzirme/menopoz-efektleri (Lin-tartışması) — cinsiyet/parite-tabakalı kesit-farkları maruziyet-farkı olarak okunamaz.
  8. Irk-disparite-tavanı: Siyah-katılımcılarda-yüksek PFOS/PFNA maruziyet-paterni/konut-çevre-hipotezidir (yazar-hipotezi); eliminasyon-hız-farkı bulunamadı — biyolojik-fark olarak okunamaz.
  9. Kesit-derleme-tavanı: 6 kesit (lean-mass/lipid/BMI-z/BMIZ/ağırlık-boy/fenotip) + Mohanto-2021 derlemesi trend taşımaz; atıf-sayısı (Lin citedBy 53) kanıt-ağırlığı DEĞİLDİR.
  10. Pro-iddia-tavanı: konjener-spesifik-multimodel (42431848) kesitsel-fenotip-iddiasıdır; Fig-görülmeden pro-hüküm kurulamaz (TASLAK+K12f-benzeri).
  11. Hokkaido-matriks-tavanı: 2003-11 gebe-serumu PFAS-tekil trendi insan-obezite-serisi yerine konamaz (gebe-matrikstir).
  12. Atanmış-dize gürültüsü: `hitCount=69` kanıt-sayısı DEĞİLDİR; ilk-69'un çoğu kesit/kesitsel-altgrup/derleme/mesleki-kohort; `TITLE_ABS` tam-metindeki serileri kaçırır; PubMed-serbest-metin 101 ile Europe-PMC-TITLE_ABS 69 farkı indeks-kapsam-farkıdır.
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + PubMed E-utils + 1 PMC-tam-metin; Lin-dışı tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Lin-supplementi açılmadı (tabakalı-GM'ler eAppendix'te kaldı); websearch-API kotası dolu olduğundan genel-web tamamlayıcı yapılamadı (PubMed-E-utils ikamesi kullanıldı).
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); seri-1 oranlarına CI/güç hesaplanmadı (Tab 3 GA'ları yazarın-kendi, iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (tarama kaydı; Lin CDC-laboratuvar ölçümlü, NIH-destekli, detayı Fig-açılmadan taşınmadı).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + `hitCount=69` + sayfa-2/3 cursor-izleri + 10 PMID-doğrulama + 5 retraction-izi (`hitCount=0`) + PubMed-E-utils `count=101` bu kayıttadır; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).
- **Omurga kilidi:** H-kartı/iddia-defteri/ledger/Z/sentez/INDEX/chunk yeniden okunmadı/yazılmadı; önceki-tur Fig-sayıları (Botelho-2025/Pan-2024/Zhang-2026) bu turda yeniden-iddia olarak yazılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız popülasyon-prevalans tahminlerine karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lin PID ve ark. Environ Int 2021;157:106789 (PMID 34333293, PMCID PMC8490287 — supplement + eAppendix tabakalı-GM Fig-doğrulaması için ADAY); Shanghai 2026 longitudinal (PMID 42202630, kapalı — ≥2-ölçümlü 1635-çocuk BMI-tabakası Fig-doğrulaması için ADAY, TASLAK); 39319151 Heliyon 2024 (açık — lean-mass WQS-Tab için ADAY, kesit); 42431848 (açık — konjener-multimodel Tab için ADAY, kesit); Hokkaido 29758015 (açık — gebe-trend Fig için ADAY, vekil).
- **Açtığı veri açığı:** PFOA/PFOS/GenX insan-dokusu (serum/plazma) + obezite/BMI eş-ölçümlü, ≥2 zaman-noktalı, matriks+yöntem+dönem+n dörtlülü ulusal/kohort/sentinel eş-seri YOK (GenX kolu tamamen boş); bu açık kapatılmadan VA-189 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---
- **Birim:** tarama kaydı (Lin-gövde Fig-noktası-digitize-edilmedi → D4; diğerleri TASLAK; önceki-tur alıntıları D4 tavanı) · **Evren:** Europe PMC atanmış-dize 69 (69/69 başlık tarandı, 3 sayfa) + alt-sorgular (GenX 0 / NHANES×obezite 36) + PubMed-E-utils 101 (en-yeni-10 tarandı) + 10 PMID hedef-doğrulama · **Dönüm:** eklemli-seri YOK (D4/E3 tavanı, abstract-hüküm YOK)
- **Arama damgası:** TEK atanmış-sorgu (yukarıda verbatim) + s.2/s.3 cursor-izleri + 10 EXT_ID-doğrulama + 5 retraction-izi (`hitCount=0`) + E-utils-sayımı, 2026-11-06
- **Arama kaydı dosyada:** KÜNYE + TASARIM + VERİ (hitCount/cursor/URL-iz/E-utils-sayımı) + PubMed-101-iz bu dosyadadır; harici ledger/Z/sentez/INDEX'e yazılmadı

[Europe PMC tekrar-üretim URL'si (sayfa-1)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(PFAS%20OR%20PFOA%20OR%20PFOS%20OR%20GenX)%20AND%20TITLE_ABS:(trend%20OR%20NHANES%20OR%20biomonitoring)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=core)
