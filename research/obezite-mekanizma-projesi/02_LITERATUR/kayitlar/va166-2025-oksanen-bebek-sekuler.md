# ÇALIŞMA KAYDI — va166-2025-oksanen-bebek-sekuler

## KÜNYE
- **Başlık:** Changes in Healthy Infant Gut Microbiota over the Past Decades
- **Yazarlar / yıl / dergi:** Oksanen T, Baizán-Urgell M, Collado MC, Rautava S, Isolauri E / 2025 (epub 2 Eki 2025) / Neonatology 123(1):36–45 (2026 basılı)
- **DOI / PMID:** 10.1159/000548421 / PMID 41037505 (Europe PMC doğrulandı 2026-11-04) · PMCID PMC12885500
- **Tam metne erişildi mi:** evet (PMC açık erişim CC BY-NC; Fig 1–3 + Table 1 + Methods okundu)
- **Supplement okundu mu:** hayır (PMC kaydında ek dosya yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / lit-arama altotur (va166)

## SINIFLANDIRMA
- **D kodu:** D9 (ekolojik / zaman-serisi korelasyonu — 3 doğum kohortu seri-kesitsel; nedensellik için değil, seküler trend kanıtı için)
- **E kodu:** E4 · **Gerekçe:** maruziyet dozu yok; gözlemsel kohort karşılaştırması, insanda ölçülen maruziyet aralığıyla oran kurulamadı
- **İlgili katman(lar):** L7 (gastrointestinal ve mikrobiyota) + L9 (gelişimsel programlama — erken bebeklik kolonizasyonu, maternal BMI)
- **İlgili hipotez kartı/kartları:** H18 (mikrobiyota kartı — içerik bu turda yeniden okunmadı, ana oturum eşleştirir)
- **Rakip model bağlantısı:** M-MB

## TASARIM
- **Model sistemi:** insan bebekleri, Turku Üniversitesi Hastanesi (Finlandiya), tek merkez; 1–3 aylık, term, anne sütü alan bebekler (pro­biyotik verilenler ve ilk haftalarda antibiyotik alanlar dışlanmış)
- **n:** toplam 48 ; grup başına TP1 (1997–2001) 11, TP2 (2005–2009) 18, TP3 (2015–2022) 19 ; **biyolojik replikat** 48 / teknik replikat belirtilmemiş
- **Süre:** 25 yıllık doğum-dönemi açıklığı (seri-kesitsel; aynı bebeklerin takibi değil)
- **Maruziyet / müdahale:** yok (gözlemsel; "dönem" = takvim zamanı vekili)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** dönemler birbirinin karşılaştırması; DNA ekstraksiyon + PCR negatif kontrolleri sekanslanmış
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** belirtilmemiş (keşifsel; kompozisyon + perinatal kovaryetler)
- **Ölçüm yöntemi:** 16S rRNA V3–V4 amplikon (Illumina 2×300, FISABIO Valencia); DADA2 ASV + SILVA v138.1; alfa: Shannon/Chao1 (phyloseq); beta: weighted UniFrac PCoA + CLR-Aitchison PERMANOVA (adonis2); diferansiyel: ANCOM-BC2 (q<0,005)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel arşiv kullanımı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz
Hücre çalışması ise (§3.4): uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Dışkı yaşı (seri tarihi) | TP1 doğum 1997–2001 (n=11) | TP2 2005–2009 (n=18); TP3 2015–2022 (n=19) | — | — | — | Table 1 + Fig 1 |
| Platform eşliği | tek merkez, tek toplama protokolü; DNA ekstraksiyonu + sekanslama TÜM dönemler için aynı anda, aynı protokol/cihaz (Maxwell RSC; Illumina 2×300) | — | — | — | depolama süresi değişken (−80 °C; etkisizliği için ref B43 atıflı) | Methods §2.2–2.3 |
| Chao1 zenginlik | TP1 (referans) | TP3 < TP1, p=0,0513; TP3 < TP2, p=0,051 (ANOVA + emmeans, BH düzeltmeli) | — | — | p=0,0513 / 0,051 | Fig 2c |
| Beta-diversite (weighted UniFrac) | TP1+TP2 kümesi | TP3 ayrı; PERMANOVA R²=0,195, p=0,001 | — | — | R²=0,195; p=0,001 | Fig 2b |
| Dönem etkisi (Aitchison PERMANOVA) | diğer 12 kovaryet | dönem en güçlü sürücü: R²=1,2496 (?), p=0,068; gebelikte antibiyotik R²=1,2989 (?), p=0,088 | — | — | baskıda R²>1 — F istatistiği yanlış etiketli olabilir, UYARI | Fig 2a + Results §3.3 |
| Bifidobacterium görece bolluk (%) | TP1 %23,5 (0,03–59,2); TP2 %36,2 (0,13–86,1) | TP3 %9,2 (0,02–54,0) | TP1→TP3 −14,3 puan | −%61 | — | Table 1 |
| Zaman–Bifidobacterium korelasyonu | — | Spearman R²=−0,47 (!), p=5,035e−04 (işaretli R² → rho olabilir, UYARI) | — | — | p=5,035e−04 | Results §3.4 |
| Takson LFC (ANCOM-BC2) | TP1 referans | B. breve −4,14 (TP1→TP2) / −2,53 (TP1→TP3); B. longum −2,31/−2,13; B. catenulatum −3,46/−2,71; Enterococcus/E. faecalis −2,01; Staphylococcus −2,47; Veillonella −2,43; Streptococcus −1,78; Lacticaseibacillus −3,02; Proteobacteria +3,54; Klebsiella +3,61/+2,39 | — | — | q<0,005 | Fig 3c |
| Maternal pre-pregnancy BMI (ort, aralık) | TP1 21,5 (20,0–24,2) | TP2 24,4 (20,3–28,2); TP3 25,1 (20,2–32,2) | +3,6 kg/m² | +%17 | sonuç değil, kovaryet | Table 1 |
| Sezaryen sıklığı | TP1 6/11 | TP2 8/18; TP3 9/19 (dönemler arası benzer) | — | — | — | Table 1 |

- **Dağılım ölçüsü:** aralık (range) — Table 1'de ort (aralık) verilmiş; SEM/SD yok
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bebek 1–3 ay dışkısı; % görece bolluk + Chao1; mutlak bakteri yükü ölçülmemiş (kompozisyonel veri)
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli — (uygulanmaz; dönem kategorik; Bifidobacterium TP1→TP2 artıp TP3'te düşmüş — monotonik DEĞİL)
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü — (uygulanmaz; kohortlar arası ~on yıllar)
- **Etki büyüklüğü (standardize):** hesaplanmadı (n=11–19/grup; yazar "etki büyüklükleri görece düşük" diyor — Discussion)
- **Dropout / kayıp veri:** dışlama tasarım gereği (probiyotik/antibiyotikli bebekler); kayıp veri analizi yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Chao1 mutlak değerleri, UniFrac eksen skorları, Fig 3a–b filum/cins yüzdeleri yalnızca figürde

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı merkez+protokolde, 1997→2022 arasında 1–3 aylık bebek dışkısında zenginlik düştü (Chao1 TP3<diğerleri, sınırda p) ve kompozisyon kaydı (TP3 ayrışması R²=0,195); Bifidobacterium %23,5→%9,2 geriledi; maternal BMI aynı pencerede 21,5→25,1 yükseldi. Seküler mikrobiyota trendi + platform-eşli arşiv seri tasarımının VAR OLDUĞUNU gösterir (yetişkin değil, bebek).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** bebek BMI/adipozite sonucu yok (maternal BMI yalnızca kovaryet); "Bifidobacterium kaybı obezite yaptı" göstermez; TP1→TP2 Bifidobacterium ARTIŞI (%23,5→%36,2) monotonik-kayıp anlatısını bozar; R²>1 ve işaretli R² raporlama anomalileri etki yorumunu zayıflatır; n küçük (11–19/grup).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** seri-kesitsel ekolojik tasarım, karıştırıcılar (antibiyotik, maternal BMI, sezaryen) modele girmiş ama rezidüel karıştırma + küçük n.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet = takvim zamanı) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** doğrudan insan verisi; ancak 1–3 aylık anne-sütü bebeğinden yetişkin obezite mekanizmasına mesafe büyük; 16S cins-düzeyi çözünürlük

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Bebek barsak mikrobiyotasının zenginlik/diversite kaybı ve Bifidobacterium seçici azalması, NCD (alerji+obezite) salgınlarına paralel gerçekleşti; kaybolan mikrobiyota hipotezini destekler; maternal sağlık (25 yılda gebe mikrobiyotasında da kayıp, ref B39) anahtar olabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** paralellik (Fig 2–3, Table 1) var ama nedensellik yok (yazar da "zamanlama nedensellik kanıtı değildir" diyor — Discussion); "etki düşük" uyarısı yazarın kendisi.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** n=11–19/dönem, tek merkez; 16S cins-düzeyi (tür-altı yok); mutlak yük yok; TP1 örnekleri ~25 yıl −80 °C'de (tek ref ile etkisizlik savunulmuş); okuma derinliği/eşikleme detayı (1000 okuma eşiği) düşük.
- **İstatistik sorunları:** Fig 2a R² değerleri >1 (1,2496 / 1,2989) — R² olarak imkânsız, muhtemelen F; §3.4'te "R²=−0,47" (negatif R² imkânsız, Spearman rho olmalı); Chao1 p'leri 0,051 ile eşikte; küçük n + çok kovaryetli PERMANOVA (13 değişken, n=48).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Finlandiya Kültür Vakfı, Research Council of Finland vb.; "çıkar çatışması yok" beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok ; veri açık: BioProject PRJNA124664647 (metinde ikinci ID PRJNA844901 de geçiyor — tutarsızlık UYARISI, ana oturum doğrular).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yazarların gebelerde 25-yıllık kayıp çalışması (ref B39 — ana oturum kimliği doğrular); Vangay P ve ark. 2018 Cell (PMID 30388453) — yetişkin kuşaksal kontrast adayı.
- **Açtığı veri açığı:** yetişkin arşiv-dışkı + BMI serisi hâlâ yok (bkz va166 yokluk kaydı); T250 omurgasına ek: "1997–2022 bebek seküler düşüşü (platform-eşli)" düğümü — T250 YENİDEN YAZILMADI, yalnızca atıf.
