# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümlesi yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** PET/fMRI demonstrates that bariatric surgery may reverse striatal dopaminergic dysfunction in women with obesity.
- **Yazarlar / yıl / dergi:** Lapo Pais M, Crisóstomo J, Abrunhosa A, Castelo-Branco M / 2025 / Commun Med (Lond) 5:375.
- **DOI / PMID:** 10.1038/s43856-025-01079-z / **PMID 40877587** · PMCID PMC12394448 (açık erişim, CC BY-NC-ND).
- **Tam metne erişildi mi:** evet (PMC tam-metin + Fig 1–7 + Tab 1–3 okundu; 2026-11-04 doğrulandı).
- **Supplement okundu mu:** evet (Suppl Tab S1–S5, Suppl Fig S1–S7 + kaynak-veri xlsx; Europe PMC `hasSuppl:Y`).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5-aleyhte ajanı.
- **Europe PMC doğrulama:** `search?query=EXT_ID:40877587&format=json&resultType=core` → hitCount 1, PMID/DOI/PMCID birebir. Sorgu bağlamı: `TITLE_ABS:("food reward" OR dopamine OR "neural response") AND TITLE_ABS:(obesity) AND TITLE_ABS:(predisposition OR reverse OR bidirectional OR Mendelian)` (2026-11-04 damgası, hitCount 60) içinde **reverse-kolunun 10. vuruşu ve tek doğrudan "reverse"-başlıklı birincil çalışmasıdır**.

## SINIFLANDIRMA
- **D kodu:** D3 (insan, objektif ölçüm: [11C]raclopride-PET + fMRI; KESİTSEL — prospektif değil; bu yüzden D3'ün K7-zorunluluğunu kesitsel-sınırla karşılar, kohort-gücü taşımaz).
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = durum-karşılaştırması (obezite BKİ 36.97 ± 3.13 vs cerrahi-sonrası 26.94 ± 4.07, TWL %36.16 ± 6.52, izlem 1.99 ± 1.09 yıl) ; insanda ölçülen aralık = aynı klinik popülasyonun gerçek BKİ-bandında ; oran ≈ 1 kat (fizyolojik durum-farkı, farmakolojik doz yok).
- **İlgili katman(lar):** L3 (ödül ve davranış: ventral-striatum D2/3R BPND + gıda-ipucu BOLD) + L4'e köprü (cerrahi-sonrası hormonal bağlam; ölçülmedi, yalnızca tartışıldı).
- **İlgili hipotez kartı/kartları:** Food-reward ileri-ok hipotezi (kart yok — aleyhte veri; en yakın: H31).
- **Rakip model bağlantısı:** M-EBM ile uyumlu yön (kilo-durumu değişince ödül-fenotipi değişiyor); hiçbiriyle nedensel-kapanış yapmaz (kesitsel).

## TASARIM
- **Model sistemi:** insan; yalnızca-kadın (menstrüel-döngü + yaş kovaryat).
- **n:** toplam 48 ; grup başına pBSsuccess 19 / OB 12 / NW 17 (fMRI'da 18/11/17 — 2 katılımcıda MR yok) ; **biyolojik replikat** 48 / teknik replikat yok.
- **Süre:** kesitsel (cerrahi-sonrası grupta ameliyattan 1–5 yıl sonra tek-ölçüm; ameliyat-öncesi tarama YOK).
- **Maruziyet / müdahale:** başarılı bariatrik-cerrahi yanıtı (SG %57.89 / RYGB %42.11; başarı = 1. yılda >%50 EWL veya >%20 TWL + ölçüm-günü kriter-korunumu).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** OB (BKİ ≥30) + NW (BKİ 18.5–24.9); referans-bölge = serebellum (MRTM2); BS-tipi SG-vs-RYGB duyarlılık-kontrolü yapıldı.
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş; SPM/BrainVoyager standart boru-hattı).
- **Birincil sonlanım (önceden belirlenmiş):** striatal-alt-bölgelerde (ventral-striatum, putamen, kaudat) D2/3R BPND grup-farkı (ROI + voxel) + gıda-içeriği BOLD-yanıtı (Food > Non-food).
- **Ölçüm yöntemi:** 60-dk dinamik [11C]raclopride PET/CT (OSEM3D-TOF; MRTM2, serebellum-referanslı) + 3T fMRI blok-paradigma (CROCUFID: yüksek/düşük-kalorili vs non-food; RFX-GLM).
- **Kayıt (registry) no ve protokol uyumu:** protokol önceden-yayınlı (BMJ Open 2024, e080702); K9 — kesitsel olduğu için sonlanım-kayması değil, *tasarım-sınırı* (pre-post yokluğu) not edilir.

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan).
Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ventral-striatum D2/3R BPND ([11C]raclopride) | NW (n=17): 1.89 ± 0.23 (1.51–2.29) | OB (n=12): 2.25 ± 0.38 (1.69–2.85); pBSsuccess (n=19): 2.02 ± 0.30 (1.58–2.62) | OB−NW: +0.36 | +%19 | MANCOVA F(2,42)=3.286, p=0.046; post-hoc Bonferroni yalnızca OB-vs-NW p=0.04 (pBS-vs-NW fark YOK) | **Tab 3 + Fig 3** (ROI saçılımı) |
| Putamen BPND | NW: 3.27 ± 0.24 | OB (n=11, 1 aykırı çıkarıldı): 3.53 ± 0.24; pBS: 3.31 ± 0.32 | +0.26 | +%8 | F(2,42)=2.996, p=0.061 (ns) | Tab 3 + Fig 3 |
| Kaudat BPND | NW: 2.35 ± 0.27 | OB: 2.54 ± 0.39; pBS: 2.35 ± 0.30 | +0.19 | +%8 | F(2,42)=0.568, p=0.571 (ns) | Tab 3 + Fig 3 |
| Voxel-düzeyi striatum BPND (F-kontrast, tüm-gruplar) | — | — | — | — | FDR p<0.05, extent-eşik 226 voxel (anlamlı küme) | **Fig 4** |
| Voxel T-kontrastlar | — | OB > pBSsuccess kümesi; OB > NW kümesi | — | — | FDR p<0.05; extent 522 voxel (OB>pBS) / 489 voxel (OB>NW) | **Fig 5** |
| fMRI Food > Non-food (RFX-ANCOVA, tüm-beyin) | NW (n=17) + pBS (n=18) | OB (n=11) striatumda DAHA-YÜKSEK aktivasyon | — | — | p=0.05 (küme-düzeltmeli) | **Fig 6** |
| Ventral-striatum BPND ~ BKİ/yağ-% (yalnızca-OB) | — | negatif korelasyon | — | — | yağ-%: r=−0.615, p=0.033; BKİ: r=−0.609, p=0.035 (tüm-örneklem r=0.260 p=0.074 ns; pBS r=−0.173 p=0.478; NW r=−0.077 p=0.769) | **Fig 7** + Suppl Fig S2 |
| BPND ~ TEFQ-kontrolsüz-yeme (tüm-örneklem) | — | zayıf-pozitif | — | — | ventral r=0.388 p=0.006; putamen r=0.297 p=0.043; kaudat r=0.291 p=0.045 | Results-metin + Suppl Fig S3 |
| OB-kaudat BPND ~ kontrolsüz/duygusal-yeme | — | güçlü-pozitif (OB-içi) | — | — | kontrolsüz rs(10)=0.588 p=0.048; duygusal rs(10)=0.710 p=0.012 | Results-metin + Suppl Fig S3 |
| OB-striatum β (Food>Baseline) ~ ventral-BPND | — | pozitif (yalnızca-OB) | — | — | r=0.604, p=0.049 | Results-metin + Suppl Fig S4 |
| OB-putamen BPND ~ yüksek-kalorili-tercih | — | güçlü-pozitif (OB-içi) | — | — | yüksek-kalori r=0.803 p=0.006; yüksek/düşük-oran r=0.791 p=0.005 (tüm-örneklem ventral r=0.402 p=0.005) | Results-metin + Suppl Fig S7 |
| BS-tipi duyarlılık (SG vs RYGB) | — | fark YOK | — | — | ventral F(1,15)=0.718 p=0.410; putamen p=0.158; kaudat p=0.253 | Results-metin + Suppl Tab S5/Fig S1 |

- **Dağılım ölçüsü:** SD (Tab 2/Tab 3 "ort ± SD, aralık" başlıklı); korelasyonlarda r/rs + p.
- **Baz değer (baseline) ve mutlak ölçek (K8):** BKİ — pBS 26.94 ± 4.07 / OB 36.97 ± 3.13 / NW 22.13 ± 1.66 (H(2)=33.14, p=6.36×10⁻⁸); yağ-% — 40.12 ± 4.35 / 47.88 ± 1.85 / 36.18 ± 2.52; TWL %36.16 ± 6.52, EWL %77.89 ± 17.82.
- **Doz–yanıt (K4):** doz yok (durum-karşılaştırması); OB-içi BKİ-BPND negatif gradyanı var (r=−0.609) ama pBS/NW'de yok — monotonik-popülasyon-gradyanı YOK.
- **Zaman seyri:** tek-nokta (izlem-süresi değişkeni 1.07–4.86 yıl; pre-post eğrisi YOK).
- **Etki büyüklüğü (standardize):** ROI-eta² raporlanmamış; ham-fark OB-vs-NW ventralde +0.36 BPND (~+%19); korelasyonlar zayıf-orta (r 0.29–0.71).
- **Dropout / kayıp veri:** MR-verisi 2 katılımcıda yok (klaustrofobi + metal-implant); putamen-OB'de 1 aykırı-değer (IQR>3) çıkarıldı; diyet/davranış ölçümlerinde ITT-kavramı yok (kesitsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 ortalama-BPND haritaları (OB-sıcak, pBS≈NW); Fig 7 BKİ-BPND saçılımı (OB-turuncu-üçgenlerde düşüş-paterni, pBS-mavi ≈ NW-gri).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (a) Başarılı-kilo-vermiş-cerrahi grubu, normal-kilolu gruptan PET (üç ROI'de de post-hoc farksız) ve fMRI (Fig 6: OB > diğerleri) düzeyinde AYIRT-EDİLEMEZ. Ödül-fenotipi kilo-DURUMUNU takip ediyor; kalıcı bir "özellik" (trait) gibi durmuyor. (b) Yön-uyarısı: bu örneklemde OB'de BPND NW'den YÜKSEK (+%19, p=0.04) — klasik Wang-2001 "obezitede D2R-düşük" yönünün TERSİ. Yazarlar bunu düşük-dopaminerjik-tonun yer-değiştirme (displacement) etkisiyle yorumluyor. İşaret-tutarsızlığının kendisi, basit-ileri-ok ("düşük-D2R → obezite") anlatısını zayıflatır: alan, aynı reseptörde iki-yönlü sonuç üretiyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Cerrahinin ödülü "tersine-çevirdiğini" göstermez — ameliyat-ÖNCESİ tarama YOK (kesitsel). pBS≈NW paterni, seçim-yanlılığı (baştan ödül-sistemi-sağlam olanlar mı kilo-verdi?) veya BKİ-farkının kendisiyle de açıklanır; yazarlar da "BMI-matched cerrahisiz-grup + longitudinel-gereklilik" yazıyor. Başarısız-cerrahi grubu YOK (negatif-kontrol eksik).
- **Nedensellik etiketi (K6):** KORELE (kesitsel durum-bağımlılık) · **Gerekçe:** pre-post yok; ama üç-bağımsız-kanal (ROI-PET + voxel-PET + fMRI) aynı-yönde (pBS≈NW≠OB) ve BS-tipi-bağımsız — tek-kanal artefact olasılığını düşürür, nedensel-ok kurmaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir KISMEN; **ayrıştırıcı veri VAR (zayıf-güçlü):** kilo-durumu normale-dönen grupta hem moleküler (BPND) hem fonksiyonel (BOLD) hem davranışsal (TEFQ/EDE-Q/DASS: OB-en-kötü, pBS-ara/NW-benzeri; Suppl Tab S1/S4) fenotip birlikte NW-benzerine dönüyor. İleri-ok ("ödül-bozukluğu önsel ve kalıcıdır") pBS≈NW paternini ÖNGÖRMEZ; ters-ok/durum-bağımlılık ("bozukluk kilo-durumunun sonucudur") öngörür. Ayrıştırıcının gücü kesitsellikle sınırlı — pre-post kohort bu kaydı doğrulamalı veya çürütmelidir (veri-açığı).
- **İnsana çeviri mesafesi:** çeviri yok — doğrudan insan; ama yalnızca-kadın, n küçük (OB n=12), tek-merkez, [11C]raclopride endojen-dopamine duyarlı (reseptör-yoğunluğu ≠ doluluk ayrımı YOK — yazar-itirafı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Obezitedeki striatal-dopaminerjik moleküler+fonksiyonel bozulma, gıda-ipuçlarına insentif-saliyens yükleyip aşerme/kompulsiyonu sürüklüyor olabilir; BS bu bozulmayı TERSİNE-ÇEVİREBİLİR."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "sürüklüyor" (drive) fiili kesitsel-korelasyona dayanıyor (TEFQ/BOLD-BPND r'leri); "tersine-çevirebilir" (may reverse) kipi doğru-konulmuş ama pre-post-kanıtı yok — Fig 3/5/6 pBS≈NW paterni tersine-çevirmeyle UYUMLU, kanıtı DEĞİL.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kesitsel (pre-post yok; yazarların 1. sınırlılığı); BMI-eşli cerrahisiz-kontrol yok (yazarların 2. talebi); yalnızca-kadın + küçük-n (OB n=12; alt-grup korelasyonları n=12 üzerinden, örn. rs(10)); fMRI eşiği görece-liberal (p=0.05 RFX-ANCOVA); raclopride-yer-değiştirme konfoundu (yoğunluk/afinite/doluluk ayrımı yok).
- **İstatistik sorunları:** çok-sayıda korelasyon (TEFQ-alt-boyutları × 3 ROI × grup-içi/gruplar-arası; BOLD-β × ROI × 4 kontrast) — çoklu-karşılaştırma düzeltmesi korelasyon-ailesinde belirtilmemiş (şişkin-pozitif riski; özellikle OB-içi n=12 r'leri, ör. r=0.803/0.791, kırılgan); putamen p=0.061 sınırda-ns (güç-sınırı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** doktora-hibesi + Portekiz-kamu projeleri (2020.08144.BD, DSAIPA/DS/0041/2020, UIDB/UIDP/04950/2020, BIGDATIMAGE); yazar-çıkarı yok beyanı.
- **Tekrarlanabilirlik (K10):** SPECT-kesitsel-benzeri (atfî [72]) aynı-yönde; pre-post PET tekrarı YOK — Steele 2010 (n=5, pre-post D2-artışı; bu kaydın atıf-zinciri [30]) Fig-teyidi BORÇ.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — K5 aleyhte kaydı; ledger'a yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** food-reward ileri-ok hipotezi ("ödül-bozukluğu önsel/kalıcıdır; kilo-alımını başlatır"); "düşük-striatal-D2R obezitenin ayırt-edici-nedenidir" sürümü (bu örneklemde OB-BPND YÜKSEK bulundu).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Steele vd. 2010 Obes Surg (pre-post D2; PMID 19902317; Fig-teyidi BORÇ); Al-Alsheikh 2023 Obes Rev sistematik-derleme (PET/SPECT sentezi; PMCID PMC10909448); Stice 2010 + Johnson-Kenny 2010 (BU TURUN 1. ve 2. kayıtları — üçlü-paket).
- **Açtığı veri açığı:** pre-post (ameliyat-öncesi/sonrası aynı-hastada) PET+fMRI kohortu; başarısız-cerrahi (kilo-veremeyen/geri-alan) negatif-kontrol grubu; erkek-örneklem; BMI-eşli cerrahisiz-kontrol.
