# ÇALIŞMA KAYDI — VA-161 H4-selektif ligand × kilo-ilişkili insan verisi taraması (TASLAK — Fig/Tab kilo verisi yok)

## KÜNYE
- **Başlık:** H4-selektif ligand adları (toreforant / "H4 antagonist" / "H4 agonist" / 4MH / ST-1006 / UR-63325 / JNJ-39758979 / ZPL-389) × kilo-ilişkili insan verisi taraması — Europe PMC + web program-durumu.
- **Yazarlar / yıl / dergi:** Yok (birincil çalışma değil; literatür/program tarama kaydı). Tarama tarihi: 2026-11-04.
- **DOI / PMID:** Yok (tarama kaydı). Doğrulanan harici ID'ler (Europe PMC REST `EXT_ID:<pmid>` ile 2026-11-04'te her biri hitCount=1): 27422891, 30124726, 30102965, 25491792, 29682796, 30414855, 28233185, 24549371, 24817035, 31550180 (T244 omurga kontrolü). Geri çekme bayrağı hiçbirinde görülmedi (sonuç kaydında retraction işareti yok).
- **Tam metne erişildi mi:** Hayır — makale tam metinlerine bu kayıtta erişilmedi; Europe PMC REST kayıtlarına (başlık/özet/meta) + web program kaynaklarına erişildi (evet). Bu nedenle bu kayıttaki tüm bulgular TASLAK etiketlidir, iddia üretmez.
- **Supplement okundu mu:** Hayır.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-161 ligand.
- **Kayıt dili:** Türkçe. Bu kayıt YALNIZCA verilen tek arama-dizesinin izi + program-durumu taramasıdır; T244 omurgası yeniden yorumlanmamıştır.
- **K1 uyarısı:** Aşağıdaki sayılar sorgu hitCount / registry-program durum sayımlarıdır; abstract cümlesi veri değildir. Fig/Tab okunmadan tabloya kilo sayısı girilmedi.

## SINIFLANDIRMA (D+E+katman+H37+rakip model)
- **D kodu:** Öneri yok — ana oturum atayacak (bu altoturum kapsamı dışı; tasarım: insan H4-ligand program taraması, Fig/Tab kilo sonlanımı yok). Geçici not: D-taslak (varlık taraması).
- **E kodu:** Öneri yok (taslak) · **Gerekçe:** kullanılan doz ___ ; insanda ölçülen aralık ___ ; oran ___ — ana oturum T244 omurgasına göre hesaplayacak. Bu kayıtta doz-maruziyet çıkarımı yapılmadı.
- **İlgili katman(lar):** Belirtilmedi — ana oturum atayacak (bakılan katman: insan klinik güvenlik/etkililik katmanı; mekanizma ölçümü yok).
- **İlgili hipotez kartı/kartları:** Belirtilmedi — ana oturum atayacak (T244 Ç-35 H4 agonist/antagonist yön sorusu + iddia-no 957-960 zinciriyle ilgili; H37 ataması ana oturumda).
- **Rakip model bağlantısı:** Belirtilmedi — ana oturum atayacak (aday: immün/inflamasyon konfounder modeli — H4 ligand programları dermatoloji/romatoloji/astım endikasyonludur, obezite endikasyonu yoktur).

## TASARIM
- **Model sistemi:** Europe PMC REST + web program-durumu taraması (insan çalışması varlık taraması; hayvan/hücre taranmadı).
- **n:** Yok (tarama kaydı; her birincil çalışmanın kendi n'i bu kayda veri olarak alınmadı).
- **Süre:** Yok (tarama kaydı).
- **Maruziyet / müdahale:** Toreforant, JNJ-39758979, ZPL-389 (adriforant/PF-3893787), ST-1006, UR-63325, 4MH — doz-yol-sıklık bu kayda çıkarılmadı (K1).
- **Kontrol grubu:** Yok (tarama kaydı).
- **Randomizasyon:** Yok (tarama kaydı).
- **Körleme:** Yok (tarama kaydı).
- **Birincil sonlanım (bu kaydın):** "Verilen ligand-adı ekseninde insan kilo-sonlanımlı (ağırlık/BMI/obezite) Fig/Tab verisi var mı; yoksa program-durumu + kilo advers-olay sinyali nedir?"
- **Ölçüm yöntemi:** Europe PMC TITLE_ABS hitCount/başlık/pubType + web program/etiket-derleme metni (Fig/Tab ölçümü yok).
- **Kayıt (registry) no ve protokol uyumu:** (K9) Yok — registry-protokol uyum hükmü yok.

### Sorgu dizeleri + tarihler + dönen/dahil
- **Europe PMC görev sorgusu (2026-11-04, `resultType=core`, `pageSize=25`):**
  `TITLE_ABS:(toreforant OR "H4 antagonist" OR "H4 agonist" OR 4MH OR ST-1006 OR UR-63325 OR JNJ-39758979 OR ZPL-389) AND TITLE_ABS:(weight OR BMI OR obesity OR "body weight")`
  - Dönen: **hitCount=11, returned=11** — tamamı ilgisiz isabet (4MH/ST-1006 token eşleşmesi + weight baskınlığı; örn. plantar basınç algoritması PMID 22294959, bremelanotid kilo PMID 35170192, leptin antikoru, melanokortin-4 vb.). Dahil (insan kilo-sonlanımlı H4-ligand Fig/Tab): **0**.
- **Per-ligand ağırlık-filtreli geçişler (2026-11-04):**
  - `TITLE_ABS:toreforant AND TITLE_ABS:(weight OR BMI OR obesity)` → hitCount=**0**.
  - `TITLE_ABS:JNJ-39758979 AND TITLE_ABS:(weight OR BMI OR obesity)` → hitCount=**0**.
  - `TITLE_ABS:ZPL-389 AND TITLE_ABS:(weight OR BMI OR obesity)` → hitCount=**0**.
  - `TITLE_ABS:ST-1006 AND TITLE_ABS:(weight OR BMI OR obesity)` → hitCount=**0**.
  - `TITLE_ABS:UR-63325 AND TITLE_ABS:(weight OR BMI OR obesity)` → hitCount=**0**.
  - `TITLE_ABS:4MH AND TITLE_ABS:(weight OR BMI OR obesity OR "body weight")` → hitCount=**1** (PMID 22294959 plantar basınç — yanlış-pozitif, dahil değil).
- **Ligand-evren kontrolü (ağırlıksız, 2026-11-04):** `TITLE_ABS:toreforant` → hitCount=**6** (RA, sedef, astım, derleme); `TITLE_ABS:JNJ-39758979` → hitCount=**9** (AD, astım, pruritus); `TITLE_ABS:ZPL-389` → başlık araması gürültülü (ZPL-389 bitki ısı-şok isabetleri karışır; insan programı web'den doğrulandı, aşağıda).
- **Web program-durumu geçişleri (2026-11-04):** toreforant faz/endikasyon/durdurma-nedeni; JNJ-39758979 agranülositoz; ZPL-389 faz-2 durum + kilo advers-olay sinyali + etiket/derleme. Kaynaklar VERİ'de.
- **PMID doğrulama (Europe PMC REST `EXT_ID`, 2026-11-04):** Yukarıdaki 10 PMID'in her biri hitCount=1 doğrulandı; geri çekme notu aramasında retraction bayrağı görülmedi (tam metin/retraction veritabanı taranmadı — TASLAK).

## VERİ ⟵ *Fig/Tab kilo sayısı yok; yalnızca sorgu-iz + program-durumu (TASLAK); yorum yok*
- **Dağılım ölçüsü:** Yok (etkililik verisi alınmadı; SD/SEM/IQR çevrimi yok).
- **Baz değer (baseline) ve mutlak ölçek (K8):** Yok — baz kilo/BMI ve mutlak kg farkı bu kayda alınmadı (K8 karşılanamadı; bu nedenle kilo-hükmü kurulamaz).
- **Doz–yanıt (K4):** Yok (tek doz seviyesi çıkarımı yapılmadı; monotonluk değerlendirilemez).
- **Zaman seyri:** Yok.
- **Etki büyüklüğü (standardize):** Hesaplanamaz (veri yok).
- **Dropout / kayıp veri:** Yok (tarama kaydı; ITT/per-protocol hükmü yok).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Yok (tam metin/Fig okunmadı).

### Europe PMC — sorgu-iz tablosu (TASLAK)
| Geçiş | Sorgu | Dönen/isabet | Dahil (Fig/Tab kilo) | Kaynak |
|---|---|---|---|---|
| G1 görev | Yukarıdaki 8-terim × 4-terim TITLE_ABS | hitCount=11 | 0 (tamamı ilgisiz) | Europe PMC REST 2026-11-04 — TASLAK |
| G2 toreforant×kilo | TITLE_ABS:toreforant AND TITLE_ABS:(weight OR BMI OR obesity) | 0 | 0 | Aynı — TASLAK |
| G3 JNJ×kilo | TITLE_ABS:JNJ-39758979 AND TITLE_ABS:(weight OR BMI OR obesity) | 0 | 0 | Aynı — TASLAK |
| G4 ZPL×kilo | TITLE_ABS:ZPL-389 AND TITLE_ABS:(weight OR BMI OR obesity) | 0 | 0 | Aynı — TASLAK |
| G5 ST-1006×kilo | TITLE_ABS:ST-1006 AND TITLE_ABS:(weight OR BMI OR obesity) | 0 | 0 | Aynı — TASLAK |
| G6 UR-63325×kilo | TITLE_ABS:UR-63325 AND TITLE_ABS:(weight OR BMI OR obesity) | 0 | 0 | Aynı — TASLAK |
| G7 4MH×kilo | TITLE_ABS:4MH AND TITLE_ABS:(weight OR BMI OR obesity OR "body weight") | 1 (PMID 22294959 yanlış-pozitif) | 0 | Aynı — TASLAK |

### Web — program-durumu tablosu (TASLAK, abstract/etiket-derleme düzeyi; Fig/Tab değil)
| Ligand | Faz | Endikasyon | Durdurma-nedeni / durum | Kaynak |
|---|---|---|---|---|
| Toreforant (JNJ-38518168) | Faz II | RA, plak sedef, eozinofilik astım | Geliştirme durduruldu / "no development reported" (AdisInsight 2021; Synapse Discontinued Phase 2). IIa RA erken sonlandı (fatal SAE, sekonder hemofagositik lenfohistiyoz); IIb RA'da DAS28-CRP yararı yok; sedefte başarı kriteri karşılanmadı; astımda terapötik yarar yok | Thurmond 2016 (PMID 27422891); Frankel 2018 (PMID 30124726); O'Brien/Kollmeier 2018 astım (PMID 30102965); Thurmond 2017 derleme (PMID 28233185); AdisInsight/Synapse — TASLAK |
| JNJ-39758979 | Faz II | Atopik dermatit (Japon), kontrolsüz astım, deneysel pruritus (sağlıklı) | Geliştirme durduruldu (Discontinued Phase 2) — 300 mg kolunda 2 ilaç-kaynaklı agranülositoz/nötropeni SAE; astım çalışması (NCT01493882) aynı gerekçeyle geri çekildi | Murata 2015 (PMID 25491792); Kollmeier 2018 astım (PMID 29682796); Kollmeier 2014 pruritus (PMID 24817035); Thurmond 2014 karakterizasyon (PMID 24549371); Thurmond 2017 — TASLAK |
| ZPL-389 / adriforant (PF-3893787) | Faz II (2a tamam, 2b ZEST + ekstansiyon) | Atopik dermatit (orta-şiddetli), plak sedef | Novartis Q2 2020 programı sonlandırdı — etkinlik yokluğu (ZEST ara-analizde başarısızlık olasılığı; $485m zarar). 2a'da EASI yararı vardı ama kaşıntı sonlanımı karşılanmadı | Werfel 2019 (PMID 30414855); GtoPdb/IUPHAR; AdisInsight; pharmaphorum 2020; Novartis boru hattı — TASLAK |

### Kilo advers-olay sinyali + etiket/derleme (TASLAK, sayı tabloya girmedi — K12f)
- Toreforant/JNJ-39758979/ZPL-389 abstract-derleme düzeyinde kilo/BMI/ağırlık advers-olay terimi **geçmiyor** (AE profili: nötropeni/agranülositoz, baş ağrısı, bulantı/nazofarenjit, kreatinin artışı; kilo satırı yok). Onaylı ürün olmadığı için **etiket yok** (SmPC/FDA etiketi bulunmaz).
- Derleme (Thurmond 2017 Handb Exp Pharmacol; Frontiers 2015): H4 antagonist yararını AD/pruritus ile sınırlar, kilo sinyali bildirmez — TASLAK (tam metin okunmadı).
- K12f gereği erişilemeyen bulgu sayıyla tabloya girmedi; yön "doğrulanmamış" tavanında bırakıldı (D4/E3 ataması ana oturumda).

### En güçlü 1-2 insan kilo-verisi adayı (TASLAK — abstract düzeyi, Fig/Tab doğrulanmadı)
1. **Werfel 2019 ZPL-3893787 AD Faz 2a (PMID 30414855):** n=98 (65 ilaç 30 mg QD / 33 plasebo), 8 hafta; EASI'de %50 vs %27 azalma, plasebo-ayarlı fark 5,1 (tek-yönlü p=0,01); SCORAD %41 vs %26 (ayarlı fark 10,0, p=0,004); kaşıntıda anlamlı fark yok (p=0,249); "iyi tolere edildi" (abstract). Kilo/BMI sonucu abstractta **yok** → Fig/Tab doğrulanmadan kilo sayısı çıkarılamaz — TASLAK.
2. **Murata 2015 JNJ-39758979 Japon AD Faz 2a (PMID 25491792):** 300 mg / 100 mg / plasebo QD 6 hafta; planlanan 105'in 88'i randomize (güvenlik nedeniyle erken durdurma); medyan EASI değişimi 100 mg −3,7 / 300 mg −3,0 / plasebo −1,3 (birincil karşılanmadı); 300 mg'da 2 ciddi nötropeni SAE; diğer AE'ler plaseboyla benzer; kilo sonucu abstractta **yok** → TASLAK.
- Yedek (ağırlık ölçümü geçen ama sonuç vermeyen): Kollmeier 2014 sağlıklı pruritus tek-doz 600 mg (PMID 24817035) — yöntemde boy/kilo ölçümü var, kilo değişimi raporlanmamış (abstract); baş ağrısı %9, bulantı %13 — TASLAK.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** Verilen ligand-adı ekseninde 2026-11-04 Europe PMC TITLE_ABS taramasında insan kilo-sonlanımlı Fig/Tab adayı **bulunamadı** (görev sorgusu 11 ilgisiz isabet; per-ligand kilo-filtreli 0 + 1 yanlış-pozitif). Üç ligandın programı da obezite-dışı endikasyonda Faz II'de durdurulmuş/ilerlememiştir; abstract-derleme düzeyinde kilo advers-olay sinyali görülmemiştir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu "bulunamadı" sonucu H4 mekanizmasının kilo üzerinde etkisiz olduğunu GÖSTERMEZ; yalnızca bu dizge + bu alan + bu tarihte erişilebilen kayıt düzeyinde yokluktur. MeSH/tam-metin, ICTRP/EU-CTR, şirket arşivi taranmadı. "İyi tolere edildi" cümlesinden kilo-nötrlüğü çıkarılamaz.
- **Nedensellik etiketi (K6):** Atanmadı (taslak) · **Gerekçe:** Etkililik/antropometri verisi yok; varlık taraması.
- **Ters nedensellik kontrolü (K7):** Uygulanamaz (RKÇ verisi bu kayda alınmadı; dermatoloji/romatoloji popülasyonlarında kilo, hastalık aktivitesi + eş-ilaçlarla karışır — ayrıştırma yapılmadı).
- **İnsana çeviri mesafesi:** Çok uzak — insan H4-ligand × kilo için Fig/Tab köprüsü bu taramada doğmadı; çeviri için önce kilo bildiren tam metin/Fig gerekir (TASLAK).

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Bu kayıt bir tarama kaydıdır; yazar iddiası yok.
- Harici yazar iddiaları (Werfel "H4 antagonizması yeni terapötik seçenek"; Murata "pruritusta yararlı olabilir, agranülositoz off-target"; Thurmond derleme "AD/pruritusta yarar, obezite RKÇ'si yok" — T244) veri olarak alınmadı; uyum değerlendirmesi yapılmadı (K1 — abstract cümlesi veri değildir).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) TITLE_ABS sınırlı; 4MH/ST-1006 gibi kısa tokenlar yanlış-pozitif üretir, ZPL-389 bitki literatürüyle karışır. (2) Yalnızca Europe PMC + web bakıldı; ClinicalTrials.gov/ICTRP/EU-CTIS sistematik taranmadı. (3) Tam metin/Fig/Supplement okunmadı — tüm sınıflamalar başlık/özet/program-özeti düzeyindedir (TASLAK). (4) Kilo AE için MedDRA PT taraması (örn. "weight increased") tam metin AE tablolarında yapılmadı.
- **İstatistik sorunları:** Güç/örneklem hesabı yok (varlık taraması). hitCount'lar küçük ve filtre-duyarlılığı test edilmedi; çoklu karşılaştırma düzeltmesi yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Sponsor bilgisi çıkarılmadı (Janssen/Ziarco/Novartis programları endüstri sponsorludur — tam metin beyanı okunmadı).
- **Tekrarlanabilirlik (K10):** Sorgu dizgeleri + URL + erişim tarihi (2026-11-04) yukarıda verildi; aynı REST çağrılarıyla tekrarlanabilir. Tam tekrar için AE-tablo madenciliği veri açığıdır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** Yok (taslak — iddia üretmez).
- **Bu çalışmanın zayıflattığı iddia(lar):** Yok (taslak).
- **T244 omurgası YENİDEN OKUMA notu (iddia-no 957-960'a bağ):** TUR-244 (§2.1 D1-D4, §2.2-2.4, §4 957-960) 2026-11-04'te yeniden okundu; 957 (H4 adipoz browning/lipoliz, tek çalışma), 958 (H4 immün, obezite fenotipi yok), 959 (klinikte mütevazı, obezite RKÇ'si yok), 960 (periferik düğüm, sürücü değil) zincirine bu kayıt yeni Fig/Tab eklemez, mevcut hükmü değiştirmez. VA-161 borcu (insan H4 adipoz fonksiyonu / H4 obezite RKÇ'si) bu taramada **açık kalır**; Ç-35 yön sorusuna insan kilo verisi taşınamaz.
- **Kaynak madenciliğinden çıkan, okunacak makaleler (tam metin Fig/Tab için adaylar, okunmadı):** Frankel 2018 toreforant sedef (PMID 30124726) AE tablosu; Thurmond 2016 toreforant RA (PMID 27422891) Tablo 1 AE; O'Brien/Kollmeier 2018 toreforant astım (PMID 30102965); Kollmeier 2018 JNJ astım (PMID 29682796) FEV1 + güvenlik; Thurmond 2014 JNJ karakterizasyon + Faz 1 (PMID 24549371) bulantı/kilo; Kollmeier 2014 pruritus (PMID 24817035) vital/AE; Werfel 2019 ZPL AD (PMID 30414855) güvenlik; ZEST NCT03517566 + ekstansiyon NCT03948334 sonuç özetleri.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) (1) AE tablolarında MedDRA "weight increased/decreased" satırı var mı (tam metin)? (2) ZEST/ZESTExt sonuç özetlerinde kilo/BMI satırı var mı? (3) ST-1006/UR-63325 insan programı gerçekten kiloyla kesişmiyor mu (şirket arşivi)?
