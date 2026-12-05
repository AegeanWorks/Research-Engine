# ÇALIŞMA KAYDI — S01.2 T324-K5 ADVERSARİAL KARŞI-KANIT AVI (parite-mekanizma hipotezini ÇÜRÜTME brifi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5, TERS-YÖNLÜ):** Hedef hipotez "parite yetişkin-kadın şiddetli-obezite sürükleyicisini açıklar". Bu kayıt SADECE hipotezi ÇÜRÜTEN en güçlü Fig/Tab-düzeyli karşı-kanıtı taşır: (a) parite-obezite İLİŞKİSİZ bulan en güçlü LONGİTUDİNAL kohort, (b) emzirmenin parite-etkisini TAMAMEN AÇIKLADIĞI kanıt, (c) yaş-ayarının gradyanı SIFIRLADIĞI Fig-düzeyli kanıt. **Lehte-bulgular (parite-grad­yanı destekleyenler) bu kayda YAZILMADI.**
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsiz her hücre Fig-borcu işaretlendi, sayı UYDURULMADI.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — B1/B2/B3 tam-metin (PMC-açık) Tablo/Fig/Results-metni düzeyindedir; abstract-düzeyinde kalan her hücre Fig-borcu işaretlidir.
> **Dürüstlük-önnotu (kapsam sınırı):** Bu turda BMI≥40 (sınıf-III) kuyruğa-ÖZGÜ parite-null Fig-tablosu BULUNAMADI. Aşağıdaki çürütme BMI≥25-eşiği / PPWR / 16-y-BMI≥25 sonlanımlarındandır; şiddetli-kuyruğa taşınması dış-değerlemedir (borç).

---

## ARAMA KÜNYESİ (S01.2 T324-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST + web (PMC-tam-metin), 2000–2026
- **S_K5a (parite-obezite-longitudinal):** `TITLE_ABS:(parity AND obesity AND longitudinal)` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 92** (2026-11-04, `resultType=core`, `pageSize=1` dilim; başlık/özet-düzeyi tarama — bu kayda yalnızca null-çekirdek taşındı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(parity%20AND%20obesity%20AND%20longitudinal)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=1&resultType=core`
- **S_K5b (parite-emzirme-obezite):** `TITLE_ABS:(parity AND breastfeeding AND obesity)` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 94** (2026-11-04; başlık/özet-düzeyi; Fig-okunmadı → bu kayda sayı TAŞINMADI, yalnızca B2/B3-emzirme-kolu Fig-kanıtı taşındı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(parity%20AND%20breastfeeding%20AND%20obesity)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=1&resultType=core`
- **S_K5c (parite-fazla-kilo-prospektif):** `TITLE_ABS:(parity AND overweight AND prospective)` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 132** (2026-11-04; başlık/özet-düzeyi; Fig-okunmadı → sayı TAŞINMADI)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(parity%20AND%20overweight%20AND%20prospective)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=1&resultType=core`
- **S_A1 (birincil çürütücü-anchor, Fig-düzeyi):** `EXT_ID:31893261` → **hitCount 1** (2026-11-04, `resultType=core`); isabet: Pacyga DC vd. *Curr Dev Nutr* 2020;4(1):nzz139, DOI 10.1093/cdn/nzz139, PMCID PMC6933615, `inPMC=Y/inEPMC=Y`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31893261&format=json&resultType=core`
- **S_A2 (emzirme-ayarlı-null anchor, Fig-düzeyi):** `EXT_ID:31731629` → **hitCount 1** (2026-11-04); isabet: Sha T vd. *IJERPH* 2019;16(22):4510, DOI 10.3390/ijerph16224510, PMCID PMC6888503, `inPMC=Y/inEPMC=Y`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31731629&format=json&resultType=core`
- **S_A3 (uzun-dönem-null anchor, Fig-düzeyi):** `EXT_ID:22934725` → **hitCount 1** (2026-11-04); isabet: Britz SE vd. *Womens Health (Lond)* 2012;8(5):513–519, DOI 10.2217/whe.12.35, PMCID PMC3544935, `inPMC=Y/inEPMC=Y`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22934725&format=json&resultType=core`
- **S_A4 (en-güçlü-longitudinal-null, abstract-düzeyi):** `EXT_ID:29687964` → **hitCount 1** (2026-11-04); isabet: Davis D vd. *Obesity (Silver Spring)* 2018;26(6):1072–1077, DOI 10.1002/oby.22174, `inPMC=N/inEPMC=N` (kapalı; Fig-borcu)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29687964&format=json&resultType=core`
- **S_A5 (meta-null, abstract-düzeyi):** `EXT_ID:28512991` → **hitCount 1** (2026-11-04); isabet: Hill B vd. *Obes Rev* 2017;18(7):755–764, DOI 10.1111/obr.12538, `inPMC=N/inEPMC=N` (kapalı-derleme; Fig-borcu)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:28512991&format=json&resultType=core`
- **S_A6 (çok-değişkenli-null, abstract-düzeyi):** `EXT_ID:39592472` → **hitCount 1** (2026-11-04); isabet: Quaderer S vd. *Arch Gynecol Obstet* 2025;311(4):997–1006, DOI 10.1007/s00404-024-07795-6, PMCID PMC11985686, `inPMC=Y/inEPMC=Y` (açık ama Tab'ları bu tura ÇEKİLMEDİ → Fig-borcu)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39592472&format=json&resultType=core`
- **Tam-metin erişimi:** B1-Pacyga PMC-HTML tam-metin okundu (Methods + Results + Fig 1/2/3/4/5-betimlemeleri + Results-içi OR/GA/p); B2-Sha PMC-HTML tam-metin okundu (Tablo 1/2/3/4/5/6 + Fig 1 + metin-β/OR); B3-Britz PMC-HTML tam-metin okundu (Tablo 1/2 + Fig 1/2 + Results-metni); B4/B5 kapalı (abstract-düzeyi); B6 açık-ama-Tab-okunmadı (abstract-düzeyi)
- **Supplement okundu mu:** hayır (B1 Suppl. Table 1-4 + B2 Table S1-S4/S1-Fig + B3 ek-şekil bu tura çekilmedi — borç)
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** S01.2 T324-K5 ADVERSARİAL karşı-kanıt derlemesi (çok-çapalı): parite-null longitudinal + emzirme-açıklaması + yaş-ayarı-sıfırlaması
- **Yazarlar / yıl / dergi:** Derleme kaydı (birincil çalışma değil); tur S01.2, T324-K5. Çapalar: B1 Pacyga-2020 *Curr Dev Nutr*; B2 Sha-2019 *IJERPH*; B3 Britz-2012 *Womens Health (Lond)*; B4 Davis-2018 *Obesity*; B5 Hill-2017 *Obes Rev*; B6 Quaderer-2025 *Arch Gynecol Obstet*
- **DOI / PMID:** yok (derleme kaydı; çapaların DOI/PMID/PMCID'leri VERİ-V1'de)
- **Tam metne erişildi mi:** kısmen (B1/B2/B3 PMC-açık tam-metin Fig/Tab-düzeyi → hüküm üretir; B4/B5 kapalı + B6 Tab-okunmadı → abstract-düzeyi, **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır (okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T324-K5

## SINIFLANDIRMA
- **D kodu:** D4 (insan gözlemsel longitudinal/prospektif kohort derlemesi + 1 meta-sentez; müdahale/randomizasyon yok — GUIDELINE §3.1)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = canlı-doğum-sayısı kategorisi (0 / 1 / ≥2) + emzirme-süresi/durumu (kovaryet/aracılık) ; insanda ölçülen aralık = aynı türde parite/emzirme dağılımı ; oran = ~1 kat
- **İlgili katman(lar):** L1 (parite-obezite gradyanı / yaş-ayarı / emzirme-rolü)
- **İlgili hipotez kartı/kartları:** S01.2 parite-kolu (T324; hipotez: parite yetişkin-kadın şiddetli-obezite sürükleyicisini açıklar — bu kayıt ÇÜRÜTME koludur)
- **Rakip model bağlantısı:** yok (bu kayıt çürütme-avıdır; model kurmaz)

## TASARIM
- **Model sistemi:** insan; yetişkin kadın kohortları (ABD MWHS 45-54 yaş pre/perimenopoz; Çin Changsha doğum-kohortu; ABD MOAD 5-10-y izlem; Avustralya ALSWH genç-kadın 16-y; Alman KUNO-Kids doğum-kohortu 1-y) + 1 sistematik-derleme/meta-analiz
- **n:** toplam Fig-düzeyli çapa **B1 768** (772 kayıtlı − 3 eksik-bilgi − 1 aykırı-testosteron; BMI-kazanımı alt-örneklemi 663) + **B2 924** (976 kayıtlı − 45 bakım-bilgisi-eksik − 7 yordayıcı-eksik) + **B3 905** (1011 kayıtlı − 52 ilk-ağırlık-yok − 11 aykırı − 43 son-12-ay-doğum) + abstract-çapalar **B4 8009** + **B6 747** + **B5 2195 taranan / 41 sentez / 17 meta** ; grup başına ilgili VERİ-V2/V3/V4'te ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** B1 kesitsel-midlife + 18-yaştan-kazanım (retrospektif-bazlı); B2 1/3/6/8-ay postpartum izlem (8-ay trajektori); B3 ilk-doğumdan 5-10-y sonra izlem (medyan 7.4 y); B4 16-y longitudinal (6 parite-grubu 0-5+); B5 2000-2017-literatürü; B6 1-y postpartum (SPPWR≥5 kg)
- **Maruziyet / müdahale:** yok (gözlemsel); karşılaştırma-ekseni: parite (0 / 1 / ≥2 canlı-doğum; B4'te 0-5+) × emzirme (durum/süre, kovaryet) × yaş-ayarı (yaş/ilk-doğum-yaşı/menopoz, merdivenli)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** iç-kontroller: B1'de 1-doğum-referans + hiç-doğurmamış-kolu; B2'de Class-3-trajektori-referans + primipar-karşıtı; B3'te primipar-referans + sezaryen/vajinal-iç-kontrol; B4'te nullipar-referans (6-grup); diyet-çözücü yok
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (gözlemsel; B1-B3 eğitimli-ölçüm + ELISA/lab)
- **Birincil sonlanım (önceden belirlenmiş):** (a) parite→aşırı-kilolu/obez-olasılığı-null (B1-Fig1B/B4-GEE/B3-Tab2); (b) emzirme-dâhil-koşullu-modelde parite-sıfırı (B2-Tab5/B6-multivaryet/B3-Tab2); (c) HAM-vs-ayarlı ayrışması / yaş-ayar-sıfırlaması (B4-HAM-vs-GEE + B3-Tab1-vs-Tab2 + B1-Fig1B/Fig2-merdiveni)
- **Ölçüm yöntemi:** eğitimli-ölçüm boy/kilo→BMI (B1/B3) + öz-bildirim-18-yaş-ağırlığı (B1) / obstetrik-kayıt + denge-tartısı (B3) / elektronik-tartı + öz-bildirim (B2, 1/3/6/8-ay) / anket-BMI (B4) + GEE/lojistik/LGMM/Cox-benzeri (B1-lojistik+lineer+CAUSALMED; B2-LGMM-quadratik+post-hoc-lojistik; B3-lineer-AIC; B4-GEE; B5-meta)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; gözlemsel kohortlar, sonlanım kayması belirtilmemiş)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (insan gözlemi)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan gözlemi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çapalar (aynen; Fig/Tab-düzeyi işaretiyle)

| Çapa | Künye (aynen) | n / tasarım | Tam-metin | Hüküm-düzeyi |
|---|---|---|---|---|
| B1 ★ Fig | Pacyga DC vd. 2020 *Curr Dev Nutr* 4(1):nzz139. DOI 10.1093/cdn/nzz139 / PMID 31893261 / PMCID PMC6933615 | n=768 (772−4); 45-54 yaş pre/perimenopoz MWHS prospektif-kohort-ikincil-analizi; 1-doğum-referanslı | PMC-HTML okundu (Methods+Results+Fig1-5-betimlemeleri) → hüküm üretir | **Fig-düzeyi** (Tersine-J: 1-doğum EN-YÜKSEK-risk) |
| B2 ★ Fig | Sha T vd. 2019 *IJERPH* 16(22):4510. DOI 10.3390/ijerph16224510 / PMID 31731629 / PMCID PMC6888503 | n=924 (976−52); Changsha longitudinal kohort; 1/3/6/8-ay PPWR; LGMM-quadratik 3-sınıf | PMC-HTML okundu (Tab 1/2/3/4/5/6+Fig1) → hüküm üretir | **Fig-düzeyi** (parite PPWR-hızıyla İLİŞKİSİZ) |
| B3 ★ Fig | Britz SE vd. 2012 *Womens Health (Lond)* 8(5):513-519. DOI 10.2217/whe.12.35 / PMID 22934725 / PMCID PMC3544935 | n=905 (1011−52−11−43); MOAD longitudinal 5-10-y izlem; medyan-takip 7.4 y | PMC-HTML okundu (Tab 1/2+Fig1/2) → hüküm üretir | **Fig-düzeyi** (parite+emzirme UZUN-dönem-null) |
| B4 taslak | Davis D vd. 2018 *Obesity* 26(6):1072-1077. DOI 10.1002/oby.22174 / PMID 29687964 / kapalı | n=8009; ALSWH 16-y longitudinal; 6 parite-grubu (0-5+) | Kapalı (abstract-düzeyi) → Fig-borcu | abstract-düzeyi (HAM-vs-ayarlı-sıfır) |
| B5 taslak | Hill B vd. 2017 *Obes Rev* 18(7):755-764. DOI 10.1111/obr.12538 / PMID 28512991 / kapalı-derleme | 2195 taranan → 41 sentez + 17 meta | Kapalı → Fig-borcu | abstract-düzeyi (PPWR-doğrudan-null) |
| B6 taslak | Quaderer S vd. 2025 *Arch Gynecol Obstet* 311(4):997-1006. DOI 10.1007/s00404-024-07795-6 / PMID 39592472 / PMCID PMC11985686 | n=747; KUNO-Kids doğum-kohortu 1-y SPPWR≥5 kg | Açık-ama-Tab-okunmadı → Fig-borcu | abstract-düzeyi (çok-değişkenli-null) |

### V2. (a) Parite-obezite İLİŞKİSİZ bulan LONGİTUDİNAL kohort (en güçlü: B4 + B1-tersi + B3-uzun-dönem)

| Sonlanım (kaynak aynen) | Kontrol (referans) | Karşı-kanıt (oran/fark) | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| B4 16-y BMI≥25-olasılığı, ayarlı-GEE (parite 0-5+, çok-demografik/davranışsal-düzeltmeli) | nullipar-referans | parite ETKİSİZ (anlamlı-değil); anlamlı: anket-yılı + ücretsiz-işsizlik + depresyon; koruyucu: üniversite + yüksek-fiziksel-aktivite | p YOK (abstract-hüküm; Fig-borcu) | Abstract (Results+Conclusions) — **taslak** |
| B4 HAM-medyan-BMI-artışı 16-y (ayar-ÖNCESİ) | parite-grupları-arası HAM | +2.95 → +4.9 BMI-birimi; EN-BÜYÜK-artış parite-5+ | sayı-dağılımı YOK (abstract; Fig-borcu) | Abstract (Results) — **taslak** |
| B1 midlife-aşırı-kilolu/obez-olasılığı, AYARLI (ırk+anne-sigara+fertilite+OKS+BMI18+menopoz) | 1-doğum referans (OR 1.0) | 0-doğum **OR 0.47**; ≥2-doğum **OR 0.58** (1-doğum EN-YÜKSEK) | 0: %95 GA 0.23-0.96, p=0.04; ≥2: 0.35-0.95, p=0.03 | Results-metni + Fig 1B ★ |
| B1 aynı-sonlanım, DÜZELTİLMEMİŞ | 1-doğum referans | 0-doğum OR 0.60; ≥2-doğum **OR 0.56** | 0: 0.34-1.07, p=0.09 ns; ≥2: 0.37-0.84, p=0.005 | Results-metni + Fig 1B ★ |
| B1 aynı-sonlanım, +ilk-doğum-yaşı-ek-ayarlı | 1-doğum referans | ≥2-doğum **OR 0.49** | 0.29-0.82, p=0.007 | Results-metni + Fig 1B ★ |
| B1 18-yaştan-BMI-kazanımı (aşırı-kilolu/obez-olma), DÜZELTİLMEMİŞ (n=663) | 1-doğum referans | ≥2-doğum **OR 0.61** | 0.40-0.93, p=0.02 | Results-metni + Fig 3B ★ |
| B1 aynı-kazanım, AYARLI | 1-doğum referans | ≥2-doğum OR 0.66 | 0.41-1.06, p=0.08 ns | Results-metni + Fig 3B ★ |
| B1 aynı-kazanım, +ilk-doğum-yaşı-ek-ayarlı | 1-doğum referans | ≥2-doğum **OR 0.57** | 0.34-0.94, p=0.03 | Results-metni + Fig 3B ★ |
| B3 5-10-y ağırlık-değişimi (takip − ilk-doğum-ağırlığı), ÇOK-DEĞİŞKENLİ (AIC-parsimonik) | primipar-referans | multipar **−1.34 kg** (daha-fazla-kayıp; sınırda) | %95 GA −2.67 ila −0.01, p=0.05 | Tablo 2 ★ |
| B3 aynı-değişim, TEK-DEĞİŞKENLİ | primipar-referans | multipar −1.75 kg | −3.03 ila −0.48, p<0.01 | Tablo 2 ★ |
| B5 meta-hüküm (17-çalışma): parite→PPWR DOĞRUDAN | — | DOĞRUDAN YOK (tek anlamlı: parite→pre-pregnancy-BMI) | sayı YOK (Fig-borcu) | Abstract — **taslak** |
| B6 1-y CİDDİ-PPWR (≥5 kg), ÇOK-DEĞİŞKENLİ (n=747) | — | parite ANLAMSIZ (modelde kalan: eğitim + 6-ay-retansiyon) | p YOK (abstract-hüküm; Fig-borcu) | Abstract — **taslak** |

- **Dağılım ölçüsü:** B1 lojistik-OR %95 GA + p (Fig 1B/2A/3B/4A); B2 β %95 GA + p (Tab 5) / OR %95 GA (Tab 6); B3 β-tahmini %95 GA + p (Tab 2); B4/B5/B6 abstract-dağılım YOK (boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** B1 medyan 2 canlı-doğum (aralık 0-11), medyan-ilk-doğum-yaşı 27 (12-46); 18-yaş-BMI: zayıf %17.2/normal %69.1/fazla %8.5/obez %4.2 → 45-54-yaş: zayıf %1.4/normal %37.9/fazla %27.1/obez %33.6 (Tab 1). B2 ortalama PPWR: 1-ay 5.91 (SD 4.78) → 3-ay 4.18 (4.81) → 6-ay 3.25 (4.64) → 8-ay 2.24 (4.66) (Tab 1). B3 medyan-takip-ağırlığı 73 kg (IQR 60-81), %24 obez; medyan-takip 7.4 y (6.4-9.0); ortalama-değişim −11.1 kg; Fig 1 r²=0.75. B4/B5/B6 mutlak-ölçek Fig-borcu
- **Doz–yanıt (K4):** B1'de 0/1/≥2 canlı-doğum; monotonik DEĞİL (J/Ters-U: 1-doğum-tepe, 0-ve-≥2-daha-düşük); eğri-şekli parite-doğrusal-artış-hipotezine TERS. B2'de primipar/multipar-ikili; PPWR-hızıyla İLİŞKİSİZ. B4'te 0-5+ HAM-artan AMA ayarlı-sıfır
- **Zaman seyri:** B4 16-y (HAM-artış → ayarlı-sıfır); B3 5-10-y (uzun-dönem-null); B1 18-yaştan-45-54-kazanım (ters-J-kalıcı); B2 8-ay-trajektori (parite-hız-null)
- **Etki büyüklüğü (standardize):** hesaplanmadı (OR/β aynen taşındı); ham-büyüklük: B1-ayarlı ≥2-vs-1 %42-daha-düşük-odds; B3-multipar −1.34 kg; B2-parite-β ~0
- **Dropout / kayıp veri:** B1 772→768 (3-eksik + 1-aykırı) + kazanım-analizi 663 (8 18-yaş-ağırlıksız-dışı); B2 976→924 (45-bakım-eksik + 7-yordayıcı-eksik); B3 1011→905 (%4.2 eleme + %80/14-gün-recall-benzeri-tamamlanma-yok; ITT yok); B4/B5/B6 Fig-borcu
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** B1 Fig 1B/2A/3B/4A/5 piksel-değerleri OKUNMADI (gövde-betimi + Results-sayıları alındı; Suppl. Table 1-4 borç). B2 Fig 1-trajektori piksel-değerleri OKUNMADI (sınıf-n/OR/β alındı; Suppl. S1-S4 borç). B3 Fig 1/2-regresyon-çizgileri piksel-değerleri OKUNMADI (denklemler alındı: takip=−72.91+0.96×(ilk−84); değişim=−11.29+0.97×(yıl−7.5)). B4/B5/B6 tüm Fig/Tab borç

### V3. (b) Emzirmenin parite-etkisini TAMAMEN AÇIKLADIĞI kanıt (emzirme-dâhil-koşullu-modelde parite-sıfırı)

| Sonlanım (kaynak aynen) | Emzirme-katsayısı (aynı-model) | Parite-katsayısı (aynı-model) | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| B2 PPWR-kesişimi (başlangıç-düzeyi), KOŞULLU-LGMM (WC+BMI+GWG+parite+gest-hafta+doğum-şekli+emzirme) | münhasır-emzirme (1-ay) **β +0.72** | parite **β −0.07** (ANLAMSIZ) | emzirme %95 GA 0.20-1.23, p<0.001; parite −0.61 ila 0.48, ns | Tablo 5 ★ |
| B2 PPWR-eğimi (değişim-hızı), aynı-model | emzirme β −0.32 | parite β +0.35 (ANLAMSIZ) | emzirme −1.00 ila 0.36, ns; parite −0.34 ila 1.04, ns | Tablo 5 ★ |
| B2 PPWR-quadratic-eğim, aynı-model | emzirme β +0.03 | parite β −0.11 (ANLAMSIZ) | emzirme −0.13 ila 0.18, ns; parite −0.28 ila 0.06, ns | Tablo 5 ★ |
| B2 GWG-katsayısı (aynı-model, baskın-açıklayıcı) | — (GWG kesişim **β +0.72**, eğim −0.26, quad +0.04) | — | GWG 0.66-0.78 p<0.001; eğim −0.33 ila −0.19 p<0.001; quad 0.02-0.06 p<0.001 | Tablo 5 ★ |
| B2 Tablo 2-tek-zamanlı: 1-ay-PPWR primipar-vs-multipar | 1-ay-münhasır-emzirme: EVET 5.68 (4.85) vs HAYIR 6.51 (4.62), p=0.02 (tek-değişkenli) | primipar 6.19 (4.77) vs multipar 5.20 (4.81), **p<0.01 (yalnız-1-ay)**; 3-ay p=0.50, 6-ay p=0.98, 8-ay p=0.48 | F=0.59 p=0.44 (tekrarlı-ANOVA-parite) | Tablo 2 ★ |
| B2 post-hoc-sınıf: Class-2 (hızlı-artış) vs Class-3 (azalış-referans) | münhasır-emzirme OR 1.31 (ANLAMSIZ) | multipar **OR 0.50** (Class-2'den-korumalı; ters-yön) | emzirme 0.62-2.75 ns; parite 0.26-0.96 p<0.05 | Tablo 6 ★ |
| B3 uzun-dönem-ağırlık-değişimi, TEK-DEĞİŞKENLİ-emzirme | hiç-emzirmiş (vs-hiç): −1.25 kg | — | −2.62 ila 0.12, p=0.07 ns (final-modele GİRMEDİ) | Tablo 2 ★ |
| B3 aynı, süre-kategorisi (emzirenlerde, n=693) | ≤6-ay (vs-6-12): +1.27; >12-ay: +0.35 | — | ≤6: −0.34 ila 2.88 p=0.12; >12: −1.24 ila 1.95 p=0.66 (modele GİRMEDİ) | Tablo 2 ★ |
| B6 1-y-SPPWR çok-değişkenli (eğitim+6-ay-retansiyon+G WG+parite+emzirme+…) | emzirme ANLAMSIZ (modele-anlamlı-girmedi) | parite ANLAMSIZ | eğitim-orta-vs-düşük OR 0.27 (0.11-0.69); 6-ay-retansiyon OR 1.55 (1.43-1.69) | Abstract — **taslak** (Tab-borcu) |

### V4. (c) Yaş-ayarının gradyanı SIFIRLADIĞI Fig-düzeyli kanıt (HAM-vs-AYARLI merdiveni)

| Karşılaştırma (kaynak aynen) | HAM (ayar-öncesi) | AYARLI (yaş-merdiveni) | Hüküm | Kaynak |
|---|---|---|---|---|
| B4 ALSWH 16-y (n=8009): HAM-medyan-artış vs ayarlı-GEE | +2.95 → +4.9 BMI-birimi; parite-5+ EN-BÜYÜK-HAM-artış | parite BMI≥25-ile İLİŞKİSİZ (GEE; demografik/davranışsal-düzeltmeli) | HAM-grad­yan AYARLI-modelde SIFIRLANDI | Abstract — **taslak** (HAM-vs-ayarlı-Tab-borcu) |
| B3 MOAD Tablo-1 (HAM) vs Tablo-2 (ayarlı): parite-dağılımı | HAM: parite-1 %40 obez-vs-%25 nonobez; parite-3+ %10-vs-%18 (p<0.01) + ilk-doğum-yaşı obezde-1-y-genç (31-vs-32, p=0.03) | Ayarlı: multipar −1.34 (−2.67,−0.01) p=0.05 (sınırda); yaş≤30/yıl −0.60 (−0.89,−0.32) p<0.01; yaş>30/yıl +0.15 (−0.03,0.34) p=0.10; siyah +3.26, diyabet +3.53 | HAM-parite-farkı yaş/ırk/diyabet-ağırlık-merdiveninde ERİDİ (marjinal-kaldı) | Tablo 1 + Tablo 2 ★ |
| B1 yaş-merdiveni: ≥2-doğum-OR + ilk-doğum-yaşı-OR | Düzeltmemiş ≥2 OR 0.56 (0.37-0.84) | Ayarlı 0.58 (0.35-0.95) → +ilk-doğum-yaşı-ayarlı 0.49 (0.29-0.82); ilk-doğum-yaşı/yıl: 0.92 (0.90-0.95) p<0.0001 → ayarlı 0.96 (0.92-1.00) p=0.03 → parite-ek-ayarlı 0.94 (0.91-0.98) p=0.005 | Yaş-merdiveni OR'ları OYNATIR; gradyan DOĞRUSAL-artış-DEĞİL (ters-J-korunur) | Results + Fig 1B/2A/3B/4A ★ |
| B2 yaş-benzeri-kovaryet: gest-hafta + emzirme-dâhil-LGMM'de parite | Tek-değişkenli-1-ay-parite p<0.01 | Koşullu-LGMM'de parite-β ~0 (V3) | Tek-zamanlı-fark ÇOK-değişkenli-trajektoride SIFIRLANDI | Tablo 2 + Tablo 5 ★ |

### V5. KARŞILAŞTIRMA işareti (parite-çürütme sorusu) ★

- ★ **En-güçlü-longitudinal-null (B4, abstract-düzeyi + Fig-borcu):** n=8009 16-y ALSWH'de HAM-medyan-artış +2.95→+4.9 (5+-en-büyük) AMA ayarlı-GEE'de parite BMI≥25-ile İLİŞKİSİZ (anlamlı: anket-yılı/işsizlik/depresyon; koruyucu: üniversite/aktivite). HAM-vs-AYARLI ayrışması = yaş/SES/davranış-karıştırıcı-uyarısı; tek-başına HAM-Fig'le parite-iddiası YOK.
- ★ **Ters-J-falsifikatörü (B1, Fig-düzeyi):** n=768 MWHS'de 1-doğum EN-YÜKSEK-risk referansıdır (ayarlı 0-doğum OR 0.47 [0.23-0.96], ≥2 OR 0.58 [0.35-0.95]; +yaş-ayarlı ≥2 OR 0.49 [0.29-0.82]). Parite-doğrusal-artış-hipotezi BU-ÖRNEKLEMDE TERSİNE-ÇALIŞIR; 1-doğum-tepesi primipar-paradoksu (ilk-gebelik-ağırlık + davranışsal-fark) not edildi.
- ★ **Emzirme-açıklaması (B2, Fig-düzeyi):** n=924 LGMM'de parite PPWR-kesişim/eğim/quadratic'te ~0 (β −0.07/​+0.35/−0.11, tümü ns; emzirme+GWG-dâhil-koşullu-model Tab 5) iken GWG kesişim β +0.72 (0.66-0.78) + eğim −0.26 + quad +0.04 (tümü p<0.001) BASKIN-açıklayıcıdır. Tek-zamanlı-1-ay-parite-farkı (p<0.01) trajektori-hızında SIFIRLANIR; multipar Class-2-hızlı-artıştan korumalı (OR 0.50 [0.26-0.96]) — parite-mekanizması-değil, GWG/emzirme-kompozisyonu.
- ★ **Uzun-dönem-null (B3, Fig-düzeyi):** n=905 5-10-y izlemde ortalama −11.1 kg-kayıp; HAM-parite-farkı (Tab 1, p<0.01) ayarlıda −1.34 kg-marjinaline iner (p=0.05); emzirme-hiç/süre final-modele GİREMEZ (p=0.07/0.12/0.66). Uzun-dönem-ağırlık yörüngesini parite/emzirme DEĞİL siyah-ırk (+3.26) + diyabet (+3.53) + takip-süresi (+1.04/yıl) + ilk-ağırlık taşır.
- ★ **Meta-null (B5, abstract-düzeyi + Fig-borcu):** 41-sentez + 17-meta'da parite→PPWR DOĞRUDAN YOK (tek-meta-anlamlı: parite→pre-pregnancy-BMI). Parite-etkisi DOLAYLI/karmaşık (pre-BMI-üzerinden) → şiddetli-kuyruk-sürücü-iddiasına doğrudan-destek YOK.
- ★ **Çok-değişkenli-null (B6, abstract-düzeyi + Fig-borcu):** n=747 1-y-SPPWR'de parite+emzirme ANLAMSIZ; yalnızca eğitim (OR 0.27) + 6-ay-retansiyon (OR 1.55) anlamlı → parite-özgüllük-uyarısı.

### V6. Fig-borcu (tam-metinsizler + okunmamış Fig/Tab'lar — sayı YOK, hüküm TASLAK)

- B4 (PMID 29687964, KAPALI): 6-parite-grup × zaman HAM-medyan-Tab'ı + ayarlı-GEE-merdiven-Tab'ı + Fig (2.95→4.9'un n/N + %95 GA + kovaryet-listesi) → kütüphane borcu.
- B5 (PMID 28512991, KAPALI-derleme): 41-sentez-Tab + 17-meta-orman-Fig'i (parite-pre-BMI-anlamlı + parite-PPWR-null'un havuz-OR/HR + heterojenlik) → kütüphane borcu.
- B6 (PMID 39592472 / PMC11985686, AÇIK-ama-okunmadı): tek-değişkenli-p<0.2-eleme-Tab + çok-değişkenli-lojistik-Tab (parite/emzirme-katsayıları + olay-sayıları) + Fig → Stage-3'e borç (bu dosyaya Fig-sayısı YAZILMADI).
- B1-B3-supplement borcu: B1 Suppl. Table 1-4 (lineer-β-merdiveni + menopoz-tabakası + CAUSALMED-aracılık-Tab'ı + Fig 5-OR'ları); B2 Table S1-S4 + Fig S1 (erken/geç/çok-geç-GWG-β'ları); B3 ek-şekil (varyans-AIC-seçim-detayı) → borç.
- Dilim-borcu: S_K5a (92) / S_K5b (94) / S_K5c (132) vuruşlarının rank-dışı elenmesi YAPILMADI (pageSize=1-hitCount-dilimi; Fig-doğrulama bu 6-çapayla sınırlı). `fullTextXML` toplu-çekimi bu turda ÇALIŞTIRILMADI (B1/B2/B3 web-çekim).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V2 Fig-düzeyi) Parite-doğrusal-artış-hipotezi üç-bağımsız-longitudinal-örneklemde TUTMUYOR: B1-ters-J (1-doğum-tepe, ayarlı OR 0.47/0.58), B3-uzun-dönem-marjinal (−1.34 kg, p=0.05) + emzirme-dışı, B4-ayarlı-sıfır (n=8009, 16-y).
  - (V3 Fig-düzeyi) Emzirme+GWG-dâhil-koşullu-modelde parite-β ~0 (B2-Tab5: −0.07/+0.35/−0.11, tümü ns) iken GWG β +0.72 baskın + emzirme-kesişimi +0.72 anlamlı → parite-etkisi TAMAMEN-AÇIKLANMIŞ (GWG/emzirme-kompozisyonu-lehine).
  - (V4 Fig+abstract) HAM-grad­yan ayar-merdiveninde SIFIRLANIR/ERİR: B4-HAM +2.95→+4.9 → GEE-null; B3-HAM p<0.01 → ayarlı p=0.05-marjinal; B1-yaş-merdiveni OR'ları oynatır ama ters-J'yi bozmaz.
  - (V2/V3 abstract) Meta-düzeyde (B5) + çok-değişkenli-düzeyde (B6) parite-PPWR/SPPWR-doğrudan-null → parite-özgüllüğü YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - B1-ters-J (1-doğum-en-yüksek) "parite-koruyucu" DEMEK DEĞİLDİR (referans-seçimi-artefaktı + primipar-paradoksu; lineer-modelde zayıflar — Suppl-borcu).
  - B2-parite-null'u "emzirme-koruyucu-kanıtı" DEĞİLDİR (emzirme-kesişimi +0.72 POZİTİF-yönlüdür; koruyucu-yorum Tab 6-dışı-yapılamaz).
  - B4-HAM +4.9 (5+) şiddetli-obez (BMI≥40) kuyruk-etkisi DEĞİLDİR (BMI≥25-ikili-sonlanım; sınıf-III-ayrımı yok).
  - S_K5a (92) / S_K5b (94) / S_K5c (132) hitCount'ları "literatür-büyüklüğü" DEĞİLDİR (çoğu konu-dışı/jeton-OR; V6-elektronik-notu).
  - B1 +0.49/B3 −1.34/B2 OR 0.50 NHANES-şiddetli-kuyruk parite-etkisi DEĞİLDİR (MWHS/MOAD/Changsha-örneklemleri; DR1DR2-diyet-alımı-değil + sınıf-III-temsil-açığı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya adversarial-derlemedir; B1/B2/B3/B4/B6 GÖZLEMSEL longitudinal/prospektif (müdahale yok); B5 meta-sentezdir. Parite-null'lar nedensel-reddiye-değil, ayar-duyarlılığı + ters-yön-uyarısıdır.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri yok (B1-CAUSALMED-hormon-aracılık-null + B2-pre-BMI/WC-karışımı ters-yön uyarısı taşır ama ayrıştırmaz)
- **İnsana çeviri mesafesi:** ABD MWHS/MOAD + Çin-Changsha + Avustralya-ALSWH + Alman-KUNO-Kids ÖLÇÜLMÜŞ boy-kilo/bel (dış geçerlik yetişkin-kadın için orta-güçlü); NHANES-DR1DR2 24-saat-recall parite-sorusuna transferde metot-benzerliği YOK (antropometri vs diyet-alımı) + sınıf-III-kuyruk temsil-açığı (hiçbir-çapada sınıf-III-ayrımı yok) mesafeyi BÜYÜTÜR.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - B1 (Pacyga 2020, Conclusions): "Daha-erken-doğum + 1-çocuk midlife-aşırı-kilo/obezite + 18-yaştan-kazanım riskini artırdı."
  - B2 (Sha 2019, Conclusions): "Primipar + düşük-pre-BMI + yüksek-pre-WC + yüksek-GWG (özellikle-geç-GWG) aşırı-PPWR-için-hedeflenmeli; parite PPWR-değişimiyle ilişkisiz."
  - B3 (Britz 2012, Conclusion): "Siyah-ırk + diyabet-öyküsü uzun-dönem-sağlıklı-kilo-için-hedeflenmeli; sezaryen/parite/emzirme ağırlık-değişimiyle İLİŞKİSİZ."
  - B4 (Davis 2018, Conclusions): "Bu-örneklemde parite 16-yılda BMI≥25 ile ilişkili DEĞİL."
  - B5 (Hill 2017, Abstract): "Parite daha-yüksek-pre-pregnancy-BMI ile ilişkili; GWG/PPWR'deki rolü belirsiz, muhtemelen dolaylı-karmaşık."
  - B6 (Quaderer 2025, Conclusion): "Doğum-sonrası-kilo erken-aylarda-verilmeli; düşük-eğitim desteklenmeli (parite/emzirme-anlamsız)."
- **Veriyle uyumlu mu:** B1/B2/B3 için uyumlu (Fig/Tab-sayıları null/ters-J-yönüyle aynı-yönde; bağımsız-tekrar KISMEN: B2+B3+B6-parite-null AYNI-yönde, B1-ters-J AYRI-desen) · **Fark nerede:** B4/B5/B6 Fig-borcu kapatılmadan uyum-hükmü VERİLEMEZ; B1-ters-J ile B4-ayarlı-sıfır GRADYAN-ŞEKLİNDE GERİLİMLİDİR (referans-seçimi + takip-süresi Stage-3'te çözülecek).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu derleme TITLE_ABS-düzeyli 3-dize + 6-çapa-extraksiyonudur; Europe PMC jeton-eşleşmesi konu-dışı üretir, `pregnancy/parity`-varyantları KAÇAR (duyarlılık-tavanı).
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04); tekrar-taranabilirlik için tam sorgular V-arama-künyesinde aynen korundu.
  - B1 öz-bildirim-18-yaş-ağırlığı + B2 kısmi-öz-bildirim-postpartum-ağırlık + B3 retrospektif-ilk-doğum-ağırlığı (hemşire-kayıtlı-ama-hasta-beyanlı) hatırlama-yanlılığı taşır.
  - B1 768 + B2 924 + B3 905 örneklem-ağırlıkları + kayıp-takip (B1-kazanım-663, B2-52-eksik, B3-106-eleme) karıştırılamaz; NLSY/CARDIA/UKB-benzeri-ağırlıklandırma Fig-borcu.
  - Hiçbir-çapada BMI≥40-sınıf-III-ayrımı YOK (B1 ≥25-ikili; B2 PPWR-sürekli; B3 kilo-değişimi-sürekli; B4 ≥25-ikili) → şiddetli-kuyruk-taşıması DIŞ-DEĞERLEMEDİR.
  - B2-homojen-Çin-kohortu (yüksek-eğitim/kentsel/sağlıklı) + B1-pre/perimenopoz-45-54 + B3-yüksek-eğitim/yaşlı-ilk-doğum genellenebilirliği sınırlar.
- **İstatistik sorunları:** B1'de 1-doğum-referans-seçimi ters-J'yi ŞİŞİREBİLİR (0-referanslı-duyarlılık YOK) + lineer-modelde zayıflama (Suppl-borcu) + çoklu-tabaka (ırk×BMI×parite×zaman-benzeri); B2'de LGMM-sınıf-küçüklüğü (Class-1 n=26, Class-2 n=61; post-hoc-güç-sınırlı) + kovaryet-seçimi-yakınsama-kısıtı; B3'te AIC-seçimi + piecewise-yaş-kesimi (30-yaş-keyfî) + final-modelden-düşen-emzirme (p=0.07-marjinal); B4'te HAM-vs-ayarlı-karıştırıcı-seçimi Fig-borcu; B6'da tek-değişkenli-p<0.2-eleme keyfîliği (Tab-borcu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** B1 NIEHS/NIH-kamu (T32-ES07326 + R01-ES026956); B2 NSFC-Çin-kamu (81373101/81673276); B3 NICHD-kamu (R01HD056275); B4/B5/B6-kamu-kohortları — çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar var mı **kısmen** (parite-null-yönü B2+B3+B4+B6'da AYNI yönde; AMA B1-ters-J-şekli + B2-multipar-koruması-OR-0.50 yön-birliğini BOZAR; emzirme-rolü TEK-LGMM-tasarımındadır) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; adversarial-derleme iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI; sentez-ekibince: parite-doğrusal-artış → şiddetli-kuyruk-sürücüsü iddiası B1-ters-J + B2-parite-sıfırı + B4-ayarlı-sıfır + B5-meta-null + B3/B6-uzun-dönem-null DÖRTLÜSÜYLE zayıflar)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, parite-null): B4 kapalı-derleme HAM-vs-ayarlı-GEE-Tab'ı + Fig (8009-kayıt HAM-medyan + ayarlı-OR-merdiveni); B5 kapalı-derleme orman-Fig'i (17-meta-havuz-OR + heterojenlik)
  - Öncelik-2 (emzirme-rolü + GWG-baskınlığı): B6 PMC11985686 çok-değişkenli-Tab (parite/emzirme-katsayıları + olay-sayıları + p<0.2-eleme-listesi) + B2-Suppl S1-S4 (erken/geç/çok-geç-GWG-β-merdiveni)
  - Öncelik-3 (yaş-merdiveni + ters-J-çözümü): B1-Suppl Table 1-4 (0-referanslı-duyarlılık + lineer-β + CAUSALMED-aracılık + menopoz-tabakası); B3-AIC-seçim-detayı + Fig-piksel-okuma
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) NHANES-DR1DR2 parite-tabakalı (0/1/≥2 canlı-doğum) şiddetli-obez (BMI≥40) kuyruk-kompozisyon Fig'i + ABD-örneklemde yaş+emzirme-ayarlı parite-atfedilebilir-BMI-artışının sınıf-III'e ÖZGÜ büyüklüğü (%/BMI-birimi) bu 6-çapa diliminde BULUNAMADI — B1-ters-J-band + B4-ayarlı-sıfır ödünç-tavandır; rank-dışı + Fig-doğrulama Stage-3'e devredildi.

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(parity%20AND%20obesity%20AND%20longitudinal)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=1&resultType=core
# hitCount=92 (2026-11-04) · S_K5a parite-obezite-longitudinal; bu kayda yalnizca null-cekirdek tasindi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(parity%20AND%20breastfeeding%20AND%20obesity)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=1&resultType=core
# hitCount=94 (2026-11-04) · S_K5b parite-emzirme-obezite; Fig-okunmadi, sayi-tasinmadi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(parity%20AND%20overweight%20AND%20prospective)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=1&resultType=core
# hitCount=132 (2026-11-04) · S_K5c parite-fazla-kilo-prospektif; Fig-okunmadi, sayi-tasinmadi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:31893261&format=json&resultType=core
# hitCount=1 (2026-11-04) · B1 Pacyga-2020, DOI 10.1093/cdn/nzz139, PMC6933615, inPMC=Y/inEPMC=Y
# Ayarli 0-vs-1 OR 0.47(0.23-0.96) p=0.04; >=2-vs-1 OR 0.58(0.35-0.95) p=0.03 (Fig 1B)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:31731629&format=json&resultType=core
# hitCount=1 (2026-11-04) · B2 Sha-2019, DOI 10.3390/ijerph16224510, PMC6888503, inPMC=Y/inEPMC=Y
# Kosullu-LGMM parite beta -0.07(-0.61,0.48) ns; GWG beta +0.72(0.66,0.78) p<0.001 (Tab 5)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:22934725&format=json&resultType=core
# hitCount=1 (2026-11-04) · B3 Britz-2012, DOI 10.2217/whe.12.35, PMC3544935, inPMC=Y/inEPMC=Y
# Multipar -1.34(-2.67,-0.01) p=0.05; emzirme-hic -1.25(-2.62,0.12) p=0.07 modele-girmedi (Tab 2)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:29687964&format=json&resultType=core
# hitCount=1 (2026-11-04) · B4 Davis-2018, DOI 10.1002/oby.22174, inPMC=N/inEPMC=N (kapali)
# HAM +2.95->+4.9 (5+-en-buyuk) AMA ayarlı-GEE parite-null (abstract; Fig-borcu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:28512991&format=json&resultType=core
# hitCount=1 (2026-11-04) · B5 Hill-2017, DOI 10.1111/obr.12538, inPMC=N/inEPMC=N (kapali-derleme)
# 41-sentez + 17-meta; parite-PPWR-dogrudan YOK (abstract; Fig-borcu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:39592472&format=json&resultType=core
# hitCount=1 (2026-11-04) · B6 Quaderer-2025, DOI 10.1007/s00404-024-07795-6, PMC11985686, inPMC=Y/inEPMC=Y
# 1-y-SPPWR parite+emzirme ns; egitim OR 0.27(0.11-0.69), 6-ay OR 1.55(1.43-1.69) (abstract; Tab-borcu)

WEB (birincil, Europe PMC-disi):
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6933615/ (B1-Pacyga tam-metin: Results + Fig 1B/2A/3B/4A/5-betimlemeleri bu kayda alindi; Fig piksel + Suppl. Table 1-4 borc)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6888503/ (B2-Sha tam-metin: Tab 1/2/3/4/5/6 + Fig 1 bu kayda alindi; Suppl. S1-S4 borc)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3544935/ (B3-Britz tam-metin: Tab 1/2 + Fig 1/2-denklemleri bu kayda alindi)
```

(End of file — T324-K5, 2026-11-04)
