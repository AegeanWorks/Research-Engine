# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Chronic PET-Microplastic Exposure: Disruption of Gut-Liver Homeostasis and Risk of Hepatic Steatosis
- **Yazarlar / yıl / dergi:** Park S, Kim MJ, Shin JH, Kim E, Son M, Lee S / 2026 / Adv Sci (Weinh) 13(1):e12030
- **DOI / PMID:** 10.1002/advs.202512030 / PMID 41124673 / PMCID PMC12766997
- **Tam metne erişildi mi:** evet (PMC12766997 açık tam-metin: Results Fig 1-6 + Methods §5 gövdesi + Fig legendleri okundu; Abstract VERİ'ye alınmadı)
- **Supplement okundu mu:** hayır (ADVS-13-e12030-s001.docx açılmadı; Table S1 partikül-boyut + Table S3 Py-GC/MS + Fig S1-S3 gövde-atıflarından alındı, sayısal LOD-tablosu bu kayıtta eksik sayıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T470 VA-176-revival (düşük-doz-kronik-hayvan + standart-seri)

## SINIFLANDIRMA
- **D kodu:** D6 (randomize hayvan deneyi; C57BL/6N erkek, kontrol-karşılaştırmalı, 8 + 29 hafta iki-zamanlı)
- **E kodu:** E1 (insan-aralığına-yakın) · **Gerekçe:** kullanılan doz = 5 mg/hafta yemde (≈0,71 mg/gün; ~30 g farede ≈166 mg/kg/hafta ≈23,8 mg/kg/gün) ; insanda ölçülen aralık = GARMI 5 g/hafta (≈71,4 mg/kg/hafta ≈10,2 mg/kg/gün, 70 kg varsayımı; makalede insan/fare ağırlık-oranına göre ayarlandığı beyanlı) ; oran = ≈2,3 kat (fare/insan, ağırlık-normalize)
- **İlgili katman(lar):** L1 (adipozite-sonlanım: vücut-ağırlığı + DXA yağ-kütlesi) + L8 (ksenobiyotik — PET-MP) + L2 (maruziyet-trendi bağlamı değil, doz-tavanı için)
- **İlgili hipotez kartı/kartları:** H15 (MNP→adipozite)
- **Rakip model bağlantısı:** M-OBS (partikül-obezojen kolu)

## TASARIM
- **Model sistemi:** fare; C57BL/6N erkek; 4 haftalık başlangıç (ortalama başlangıç-ağırlığı 18–19 g); Samtako Bio-Korea; 7 gün aklimatizasyon
- **n:** toplam 33 (kontrol 17 / MP 16 başlangıç) ; grup başına 8 hafta: kontrol 8 / MP 8 sakrifiye; 29 hafta: kontrol 9 / MP 8 sakrifiye ; **biyolojik replikat** 33 fare / teknik replikat yok (tek-DXA + tek-histoloji; RNA-seq n=4/grup; sequencing QC ≥Q30)
- **Süre:** 29 hafta maruziyet (5–34 hafta yaş); ara-ölçüm 8 hafta + final 29 hafta (≥2-zaman-noktası Fig/Tab)
- **Maruziyet / müdahale:** PET-MP yemde 5 mg/hafta, 29 hafta; steril su-şişesinden (Samdasoo) mekanik öğütme + 500 µm elek-altı; düzensiz şekil/keskin-kenar/pürüzlü-yüzey (SEM Fig S3); lazer-difraksiyon: 10–200 µm çoğunluk, ≈%60 10–100 µm + %26 100–200 µm (Table S1); haftalık vücut-ağırlığı takibi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** MP-içermeyen aynı chow + steril su ad libitum; prosedürel blank: öğütme-öncesi şişe-triple-rinse + %70 etanol + UV-C + laminar-flow; çelik-değirmen deterjan-sonikasyon + etanol + UV-C; Py-GC/MS benzoik-asit hedefli karaciğer-negatifliği (Table S3)
- **Randomizasyon:** var (başlangıç-ağırlığı dengeli random atama) · **Körleme:** katılımcı — / uygulayıcı — / analiz kısmi (NAFLD-aktivite skoru deneyimli-patolog kör; LDIR-otomatik yok, CD68/RNA-seq körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** vücut-ağırlığı seyri + DXA yağ-kütlesi (adipozite-hanesi; karaciğer NAFLD/fibrozis ayrı-satır, adipoziteye taşınmaz)
- **Ölçüm yöntemi:** tartı (haftalık, n=33) + DXA InAlyzer (n=33; yağ kırmızı / yağsız mavi) + H&E NAFLD-aktivite-skoru 0–8 (steatoz 0–3 + lobüler-inflamasyon 0–3 + balonlaşma 0–2; NASH-CRN) + Oil Red O (10 µm kriyo) + MT-kollajen + α-SMA/PLIN2-IHC + CD68-IF + qRT-PCR (Tnf/Il6, GAPDH, 2-ΔΔCt) + RNA-seq (DNBSEQ-G400RS, HISAT2/GRCm39) + 16S V4 (MiSeq, QIIME2/DADA2/SILVA138) + Py-GC/MS (benzoik-asit)
- **Kayıt (registry) no ve protokol uyumu:** hayvan-etik PKNUIACUC-2024-45 (Pukyong National Univ.); ön-kayıt disiplini yok → K9 keşifsel-bayrağı (sonlanım-kayması denetlenemez)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — HAYIR (chow ad libitum; yağ-kaynağı/kompozisyonu + sükroz/nişasta-eşlemesi METİNDE YOK)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — HAYIR
- [ ] Sükroz/nişasta eşlenmiş — BELİRTİLMEMİŞ
- [x] Termonötralite belirtilmiş (25 ± 2 °C; %50 ± 5 nem) — EVET ama 25 °C kronik-soğuk-stresi tavanı (termoneutral ~30 °C değil)
- [x] Işık döngüsü / besleme zamanı belirtilmiş — ışık EVET (12 sa, 07:00–19:00); besleme-zamanı HAYIR (ad libitum)
- [ ] Barındırma (tekli/çoklu) belirtilmiş — HAYIR
- [ ] Her iki cinsiyet — HAYIR (yalnızca erkek; yazar-gerekçesi: over-siklus varyansını azaltma)

Hücre çalışması ise (§3.4):
- [ ] Besiyemi glukozu ___ mM · insülin ___ nM
- [ ] Serum tipi/konsantrasyonu ___
- [ ] O₂ gerilimi ___ %
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı
- [ ] Hücre hattı + pasaj no ___
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Başlangıç-ağırlığı (baz, K8) | 18–19 g (4 haftalık, n=33) | dengeli-random (fark yok beyanı) | — | — | — | Methods §5 (Mouse Husbandry) |
| Vücut-ağırlığı 8 hafta (adipozite) | kontrol eğrisi (Fig 1B) | MP eğrisi ile örtüşük, fark YOK | ~0 | ~%0 | ns (unpaired t, zaman-noktası-başına) | Fig 1A şema + Fig 1B (n=33 total; 8+8 o-noktada) |
| Vücut-ağırlığı 29 hafta (adipozite-birincil) | kontrol (Fig 1B) | MP > kontrol, anlamlı-yüksek | grafik-düzeyi (sayısal tablo YOK) | yön + (grafik) | *–*** eşiğinde anlamlı (unpaired two-tailed t, mean±SEM, ≥3 bağımsız-tekrar) | Fig 1B (n=9 kontrol + 8 MP o-noktada; sakrifiye-anı tartımı) |
| DXA yağsız-kütle 8 + 29 hafta | kontrol (Fig 1D) | MP = kontrol, fark YOK | ~0 | ~%0 | ns (aynı test) | Fig 1C-D (n=33; InAlyzer DXA) |
| DXA yağ-kütlesi 29 hafta (adipozite-birincil) | kontrol (Fig 1E, mavi/sarı-ağırlık) | MP > kontrol, kırmızı-alan-geniş (artmış yağ-yoğunluğu) | grafik-düzeyi (bar-sayı-etiketsiz) | yön + | *–*** (aynı test, mean±SEM) | Fig 1C-E (8 haftada fark YOK; 29 haftada artış) |
| Karaciğer-ağırlığı 29 hafta (ayrı-satır, adipozite DEĞİL) | kontrol (Fig 3B) | MP = kontrol, anlamlı-fark YOK | ~0 | ~%0 | ns (n=21 tartımı) | Fig 3B |
| NAFLD-aktivite-skoru 0–8 (steatoz+inflamasyon+balonlaşma) | kontrol-düşük (Fig 3D) | MP-yüksek (steatoz/inflamasyon/balonlaşma-yüksek) | grafik-düzeyi | yön + | *–*** (kör-patolog, NASH-CRN) | Fig 3C-D (H&E; Fig 3E Mallory-Denk + eozinofil) |
| Serum ALT 29 hafta (karaciğer-hasar, ayrı-satır) | kontrol (Fig 3F) | MP-yüksek (yalnızca 29 haftada) | grafik-düzeyi | yön + | *–*** (n=13) | Fig 3F |
| CD68-makrofaj + Tnf/Il6 mRNA (inflamasyon, ayrı-satır) | kontrol (Fig 3G-I) | MP-yüksek (oran/fold-artışı) | grafik-düzeyi | yön + | *–*** (qRT-PCR, GAPDH) | Fig 3G-I + Fig S2B-C |
| Oil Red O lipid-damla + PLIN2 (ektopik-yağ, ayrı-satır) | kontrol-düşük (Fig 5A-C) | MP-yüksek (en-belirgin 29 hafta) | grafik-düzeyi (ImageJ-kantifikasyon) | yön + | *–*** | Fig 5A-E (LD-genleri: 8 haftada Chka/Plin2/Ces1c-yüksek; 29 haftada geniş-panel-yüksek) |
| Fibrozis α-SMA + MT-kollajen + ECM-genleri (ayrı-satır) | kontrol-düşük (Fig 6A-C) | MP-yüksek (yalnızca 29 hafta; 8 haftada ECM-değişimi YOK) | grafik-düzeyi | yön + | *–*** | Fig 6A-E (RNA-seq: 8 haftada 13-down/15-up; 29 haftada 24-down/59-up; Apoa4/Mthfd1l-up) |
| Gut-mikrobiyota PCoA + Firmicutes/Bacteroidota (mekanizma, ayrı-satır) | kontrol-küme (Fig 2A-B) | MP-ayrı-küme; Firmicutes-artış + Bacteroidota-azalış; Bacteroides + Lachnospiraceae-azalış | Adonis R2 0,176 p=0,006 (8 hf); R2 0,114 p=0,028 (29 hf) | yön + disbiyoz | p-yukarıda (Bray-Curtis, vegan/phyloseq) | Fig 2A-C + Fig S2 (PAS-mukus-azalışı Fig 2D-F, 29 haftada-belirgin) |
| Py-GC/MS karaciğer-PET (kinetik-tavan) | kontrol-negatif | MP-negatif (benzoik-asit hedefli saptama YOK) | — | — | — | Results §2.3 + Table S3 (tek-nokta-doku-negatifi birikim-yokluğu DEĞİL) |

- **Dağılım ölçüsü:** mean ± SEM (tüm Fig legendleri) / medyan-IQR YOK ← *(SEM ise SD'ye çevir: SD = SEM × √n; bu kayıtta çevrim yapılmadı, Fig-bar SEM olduğu gibi alındı)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) başlangıç 18–19 g (4 haftalık erkek C57BL/6N, n=33); partikül-bazı <500 µm elek-altı, 10–200 µm çoğunluk (%60 10–100 µm, %26 100–200 µm; Table S1); doz-bazı 5 mg/hafta yemde (GARMI-oranlı); ölçek-bazı DXA yağ/yağsız + tartı + NAFLD 0–8 + ALT (n=13) + karaciğer-tartı (n=21)
- **Doz–yanıt (K4):** kaç doz seviyesi 1 (tek-doz 5 mg/hafta + kontrol) ; monotonik mi değerlendirilemez (tek-doz → eğri YOK) ; eğrinin şekli YOK — doz-etkisi DEĞİL, süre-etkisi (8-hafta-null → 29-hafta-pozitif) VAR
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü 8 haftada YOK (ağırlık + DXA + ECM-genleri null) → 29 haftada VAR (ağırlık + yağ-kütlesi + NAFLD + ALT + fibrozis + PLIN2) — kronik-eşik paterni (Fig 1-6 iki-zamanlı)
- **Etki büyüklüğü (standardize):** hesaplanamaz (Fig-bar sayısal-tablosuz; yön-büyüklüğü grafik-düzeyi; 8-hafta-null aynı-n'de güç-tavanını düşürür)
- **Dropout / kayıp veri:** %0 (33/33 tartı + DXA; 16/16 8-hafta-sakrifiye + 17/17 29-hafta-sakrifiye beyanı; seçim-kaybı raporlanmadı); ITT yok (hayvan-deneyi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1B ağırlık-eğrileri + Fig 1C DXA-görüntüleri (kırmızı-yağ/mavi-yağsız) + Fig 1D-E bar-dağılımları (sayı-etiketsiz); Fig 3A karaciğer-makro (beyaz-nokta) + Fig 3D NAFLD-barları; Fig 5B Oil-RedO-ImageJ-barları; Fig 6C MT-kollajen-barları (tümü yukarıdaki n/p ile)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Tek-doz kronik PET-MP (5 mg/hafta yemde, 29 hafta, düzensiz <500 µm, çevresel-mimetik) erkek C57BL/6N'de ZAMAN-BAĞIMLI adipozite üretiyor: 8 haftada ağırlık + DXA-null iken 29 haftada ağırlık-yüksek + yağ-kütlesi-yüksek + yağsız-kütle-değişmez (Fig 1B-E). Aynı-hayvanda karaciğer-ağırlığı-değişmezken (Fig 3B) NAFLD-skoru + ALT + CD68/Tnf/Il6 + Oil-RedO/PLIN2 + α-SMA/MT-fibrozis + lipid/ECM-transkriptomu 29-hafta-özgü-pozitif (Fig 3-6). Gut-ekseni aynı-yönde: Firmicutes-artış/Bacteroidota-azalış + Bacteroides/Lachnospiraceae-azalış + PAS-mukus-azalışı (Fig 2). Doz insan-aralığına-yakın (≈2,3 kat, E1) + süre-kronik (29 hafta) + polimer-çevresel (PET-şişe-öğütme) üçlüsünü aynı-deneyde taşıyan İLK Fig-düzey düşük-doz-kronik-adipozite kaydı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Doz-eğrisi GÖSTERMİYOR (tek-doz → monotoniklik/terapötik-pencere YOK); dişi-genellenebilirlik GÖSTERMİYOR (yalnızca erkek); chow-zemin-dışı GÖSTERMİYOR (sentetik-diyet-eşlemesi yok, yağ/sükroz tavanı); partikül-birikim-kanıtı GÖSTERMİYOR (karaciğer Py-GC/MS-negatif, Table S3 → etki doğrudan-birikimle taşınamaz, mobilite/fragmantasyon/degradasyon tavanı yazar-beyanlı); insan-obezite-BMI-insidansı GÖSTERMİYOR (fare-ağırlık/DXA → insan-BMI taşınamaz, çeviri-mesafesi büyük).
- **Nedensellik etiketi (K6):** KATKILI (kronik-maruziyet → geç-adipozite + eş-zamanlı gut-karaciğer-bozulması) · **Gerekçe:** randomize-atama + dengeli-başlangıç + 8-hafta-null-önceliği (ters-yönü zayıflatır) + iki-zamanlı-tutarlılık + transkriptom/histoloji-uyumu, AMA tek-doz + tek-cinsiyet + chow-tavanı + ön-kayıtsızlık nedeniyle GEREKLİ/YETERLİ denemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi EVET ; ayrıştırıcı veri KISMEN — randomizasyon + başlangıç-dengelemesi + 8-hafta-null → obezitenin dozu-artırması dışlanır (yem-ad-libitum ama doz yemde-sabit-haftalık); KAPATMAZ: yem-tüketimi-grup-başına raporlanmadı (iştah-aracılığı açık), tek-kafes/çoklu-kafes + enerji-harcaması + dışkı-PET-kütle-dengesi ölçülmedi.
- **İnsana çeviri mesafesi:** doz-mesafesi KÜÇÜK (E1, ≈2–3 kat; 10³–10⁶ supra DEĞİL); süre-mesafesi ORTA (29 hafta fare-ömrünün ~1/4'ü, insan-yıllarına lineer-taşınamaz); tür/cinsiyet/diyet-mesafesi BÜYÜK (erkek-C57BL/6N + chow + 25 °C-soğuk-stresi + tek-polimer-PET + 10 µm-altı-nano-körlük + insan-davranış/ambalaj-karışması yok).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Uzun-süreli çevresel-mimetik PET-MP alımı gut–karaciğer-aksını bozar, hepatomegali/steatoz/erken-fibrozis + Bacteroides/Lachnospiraceae-azalışı + safra-asidi/dışkı-rengi-değişimi yapar; yağ-enerji-metabolizması baskılanması + lipid-damla/fibrotik-yolak aktivasyonu ile NAFLD-riskini artırıyor olabilir; halk-sağlığı-riski yeniden-değerlendirilmeli.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazar "increased adiposity and obesity" + "hepatomegaly" dili kullanıyor; VERİ'de karaciğer-ağırlığı NS (Fig 3B, hepatomegali Fig-verisiyle uyumsuz) + vücut-ağırlığı/DXA sayısal-tablosuz (büyüklük iddiası Fig-grafikle sınırlı) + karaciğer-PET-negatifliği nedensel-birikim-iddiasını frenliyor (yazar da hazard-odaklı + kinetik-borçlu olduğunu Discussion'da beyan ediyor).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-doz (K4-körü); yalnızca-erkek; chow-zemin (sentetik-eşleşme yok, yağ/sükroz-karıştırıcısı); 25 °C barındırma (soğuk-stresi BAT-aktivasyonu şişirebilir); barındırma-şekli belirtilmemiş (kafes-etkisi/sosyallik); yem-tüketimi/enerji-harcaması/dışkı-PET-kütle-dengesi YOK; LDIR/Raman-boyut-körlüğü (10 µm-altı + nano-fraksiyon yok); karaciğer-PET-negatifi (tek-nokta, mobilite-tavanı); supplement-docx açılmadı (LOD/LOQ-tablosu borcu).
- **İstatistik sorunları:** zaman-noktası-başına düzeltmesiz unpaired-t (Fig 1-6 çoklu-sonlanım; FDR yok); Fig-barlar sayı-etiketsiz (mutlak-fark/%-fark hesaplanamaz); RNA-seq n=4/grup (küçük-n-transkriptom); SEM-kullanımı (SD-çevrimi yapılmadı); güç-analizi YOK (8-hafta-null güç-tavanlı olabilir).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Ottogi-Ham-Taiho-foundation + NRF (2022R1I1A1A01066045, 2022R1C1C1008799) + KBSI + RISE-Glocal-30 (2025-RISE-03-001); beyanlı-ticari-çıkar YOK (Conflict-of-Interest beyanı tarandı).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar KISMEN — aynı-hatta Zhao-2024 PS-boncuk 13-hafta adipoz-genişleme-pozitifi (TASLAK, PMID-doğrulanmadı) + Xu-2024 PS 14-hafta adipozite-null (PMID 39330511, Fig-düzeyli, ters-yönde DURUYOR → doz/boyut/süre-köprüsü heterojenite-sorusu); TAM-replikasyon YOK (PET-şişe-öğütme + 5-mg/hafta + 29-hafta + erkek-C57BL/6N + DXA-kombinasyonu bu-deneye-özgü); Europe PMC REST `EXT_ID:41124673` → `hitCount=1`, `inEPMC=Y`, `inPMC=Y`, `isOpenAccess=Y`, retraction-bayrağı YOK (2026-11-07 anlığı).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — T470 çözüm-ekibi yazar, bu kayıt yazmaz; düşük-doz-kronik-PET→geç-adipozite Fig-çekirdeği: Fig 1B-E 8-hafta-null/29-hafta-pozitif + E1 ≈2,3 kat)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 38291899 (Toxicol Sci 2024, PS-gut-liver-adipose 13 hafta, doz-tavanı Fig-borcu); PMID 40137498 (Toxics 2025, prenatal-PSNP BAT-beyazlaşması, doz-yanıt Fig-borcu); PMID 42811166 (Nat Metab 2026, KC-rezervuar + diyet-ilişkili-lipid, boyut-bağımlılık Fig-borcu); PMID 39330511 (Xu-2024, 80 mg/kg/gün tek-doz-null, karşıt-kutup); Table S1 (Mastersizer-dağılım) + Table S3 (Py-GC/MS-negatifliği) + Fig S1-S3 (dışkı-rengi/SEM) tam-sayıları için supplement-docx
- **Açtığı veri açığı:** dişi + sentetik-diyet-eşlemeli + yem-tüketimi/enerji-harcamalı + çok-dozlu (0,5/5/50 mg-hafta) + dışkı-PET-kütle-dengeli bağımsız-replikasyon + insan tekrarlı-MNP (kan/dışkı) × DXA-yağ prospektif-kohortu (VA-176 prospektif-adipozite borcu sürer; bu kayıt hayvan-kolu falsifikatörünü kapatır, insan-kolunu kapatmaz)

