# ÇALIŞMA KAYDI — Bond 2022, maternal pre-/erken-gebelik BMI → offspring adiposite: MV-pozitif / non-transmitted-PRS MR-null + DXA-FMI merdiveni (ALSPAC + Born in Bradford)

> Kural K1: VERİ bölümü Fig 1 + Fig 2 + Tablo 1–2 sayılarıyla dolduruldu (MV model-3 vs lassosum-MR merdiveni: BW → 1/4/10/15y BMI → 10–18y DXA-FMI; Pdiff z-testi).
> Sorgu damgası: 2026-11-05 · T370 VA-192 AJAR-resolution-2 K5b (Hawkins-replikasyon + validated-measurement null kolu) · PMC açık erişim.
> Omurga bağlamı (yeniden okunmadı, sayı alıntısı yok-hükmünde): Hawkins 2019 sibling-fixed-effects 4-maruziyet null'unun AÇIK BIRAKTIĞI kol maternal-BMI/GWG idi (prepregnancy-BMI verisi yoktu; Branum-tamamlayıcı BMI-vekilinde kaldı) — bu kayıt o boşluğu DXA-validasyonlu genetik-ayrıştırma ile kapatır; Deng 2025 maternal-ladder pro-kaydının (deri-kıvrımı trajektorisi, sibling/MR borcuyla) doğrudan karşı-kutbudur.

---

## KÜNYE
- **Başlık:** Exploring the causal effect of maternal pregnancy adiposity on offspring adiposity: Mendelian randomisation using polygenic risk scores
- **Yazarlar / yıl / dergi:** Bond TA, Richmond RC, Karhunen V, Cuellar-Partida G, Borges MC, Zuber V, Couto Alves A, Mason D, Yang TC, Gunter MJ, Dehghan A, Tzoulaki I, Sebert S, Evans DM, Lewin AM, O'Reilly PF, Lawlor DA, Järvelin M-R / 2022 / BMC Med 20:34
- **DOI / PMID:** 10.1186/s12916-021-02216-w / PMID 35101027 (PMCID PMC8805234; MR-STROBE uyumlu raporlama)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1–2 + Figür 1–4 + Sonuç/Yöntem tam metni okundu)
- **Supplement okundu mu:** kısmen (Additional file 1: S24 MV-tablosu + S32 etki-büyüklüğü-dağılımı + S33 Cochran-Q/MR-Egger sayıları ana-metin atıflarıyla alındı; ESM dosyası ayrıca açılmadı — hasSuppl Y)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / va192-cozum2-k5b (counter-evidence K5b alt-oturumu, T370)

## SINIFLANDIRMA
- **D kodu:** D4 (insan genetiği: maternal non-transmitted-allel PRS ile tek-örnek MR + konfounder-ayarlı MV triangülasyonu; D3-prospektif kohort zemininde)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = yok (gözlemsel + genetik enstrüman; doz uygulanmadı) ; maruziyet gözlenen pre-/erken-gebelik BMI aralığında (ALSPAC 23.0±3.8; BiB-WE 26.9±6.0; BiB-SA 25.8±5.5 kg/m²) ; oran = N/A kat
- **İlgili katman(lar):** L1 (fenotip: BW + 1/4/10/15y BMI + 10–18y DXA-FMI) + L9 (gelişimsel pencere: prekonsepsiyon/erken-gebelik → 18y)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: gelişimsel-aşırı-beslenme / intrauterin programlama — maternal adipositenin yavru adipositesine nedensel etkisi)

## TASARIM
- **Model sistemi:** insan popülasyonu; iki prospektif doğum kohortu — ALSPAC (İngiltere, %93 Beyaz-Avrupalı) + Born in Bradford (BiB Beyaz-Avrupalı + BiB Güney-Asyalı, meta-analizli; heterojenite kanıtı yok, S14); singleton canlı-doğumlar, sibling-çiftten biri dışlandı
- **n:** MR 2.659–5.085 (ALSPAC) / 1.566–2.262 (BiB-SA) / 1.339–1.992 (BiB-WE); sonlanıma göre meta-N: BW 9.339 / 1y+4y BMI 8.659–7.575 / 10y+15y BMI 4.476–4.112 / DXA-FMI 10–18y 2.659–3.855 (yalnızca ALSPAC); MV model-3 complete-case daha küçük (ALSPAC 1.884–3.265; BiB-SA 325–449; BiB-WE 442–604); **biyolojik replikat** yok (gözlemsel+MR) / teknik replikat yok (DXA tek-cihaz protokolü, S5)
- **Süre:** gebelik-öncesi/erken-gebelik maruziyeti → doğum → 1/4/10/15y BMI + 10/12/14/16/18y DXA-FMI (içsel standardizasyon: maternal BMI maternal-yaşa; yavru BW cinsiyete; BMI/FMI cinsiyet+aya göre z-skoru)
- **Maruziyet / müdahale:** maternal pre-/erken-gebelik BMI (ALSPAC: gebelikte retrospektif öz-bildirim, ilk-klinik ağırlıkla r=0.96; BiB: ilk-antenatal klinik ağırlığı, medyan 12. hf + öz-bildirim boy); müdahale yok — genetik enstrüman: maternal NON-TRANSMITTED allellerden lassosum PRS (~80.939 SNP ALSPAC / 79.101 BiB; UKB+GIANT baz GWAS n≤756.048; duoHMM/SHAPEIT fazlama)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** MV model-3 (maternal yaş/cinsiyet/yaş + parite + gebelikte-sigara + ebeveyn-mesleği + maternal/paternal eğitim + paternal BMI); MR'da 20 genetik PC; BW-pozitif-kontrol (enstrüman-validasyonu); GWS-SNP IV duyarlılıkları (FTO/Speliotes/Locke/Yengo) + MR-Egger + LMM-yapı + akrabalık-çıkarma
- **Randomizasyon:** yok (MR: Mendel randomizasyonu = genetik yarı-deney) · **Körleme:** DXA-klinik ölçüm standardize; analiz kör değil (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** 1 SD maternal BMI başına yavru adiposite SD-farkı merdiveni (BW → BMI → DXA-FMI) + MV-vs-MR fark-testi (z-testi, bootstrap-kovaryans)
- **Ölçüm yöntemi:** DXA ile tüm-vücut yağ-kütlesi → FMI (kg/m²) (ALSPAC, 10–18y) + araştırma-kliniği/rutin-kayıt boy-kilo → BMI + doğum-ağırlığı (BW z-skoru)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel kohort + MR; K9 UYARISI: ön-kayıt yok; ancak MR-STROBE izlendi, analiz-merdiveni yöntemde önceden tanımlı; S17'de paternal-BMI-kayıplı geniş-örnek MV-tekrarı seçim-yanlılığına karşı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu + MR)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu + MR)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım (per 1 SD maternal BMI → yavru SD) | MV model-3 (konfounder-ayarlı) | MR lassosum (non-transmitted PRS) | Pdiff (MV vs MR) | N (meta) | Kaynak |
|---|---|---|---|---|---|
| BW (doğum, z) | MV ≈ MR (pozitif, benzer) | 0.14 [0.05 – 0.23] | 0.84 (fark YOK — pozitif-kontrol tuttu) | 9.339 | Fig 1 + metin |
| 1y BMI | MV pozitif (merdiven içinde) | −0.02 [−0.11 – 0.07] (tam-null) | 0.10 | 8.659–7.575 bandı | Fig 1 + metin |
| 4y BMI | 0.07 [0.04 – 0.10] | 0.01 [−0.08 – 0.10] (null) | 1.3e-3 | 8.659–7.575 bandı | Fig 1 + metin |
| 10y BMI (ALSPAC) | ~0.3 bandı (15y-benzeri; metin: FMI-MV 15y-BMI-benzeri) | 0.10 [−0.01 – 0.21] | 1.4e-4 | 4.476 | Fig 1 + metin |
| 15y BMI (ALSPAC) | 0.32 [0.29 – 0.36] | 0.13 [0.01 – 0.24] | 1.0e-3 | 4.112 | Fig 1 + metin |
| DXA-FMI 10/12/14/16/18y (ALSPAC) | 15y-BMI-benzeri (~0.3 bandı) | 0.09 – 0.19 aralığı (yaşa göre) | 0.05 – 4.7e-4 aralığı | 2.659–3.855 | Fig 2 + metin |
| Enstrüman gücü (lassosum PRS) | R² maternal-BMI: %6.61 ALSPAC / %5.21 BiB-WE / %3.46 BiB-SA | F-istatistiği >75 (tüm modeller) | — | Tablo 2 | Tab 2 + metin |
| HAM taban (Tablo 1) | maternal obezite: ALSPAC %5.5 [4.9–6.1] / BiB-SA %20.5 [18.9–22.2] / BiB-WE %26.0 [24.1–28.0] | maternal BMI ort±SD: 23.0±3.8 / 25.8±5.5 / 26.9±6.0 | — | — | Tab 1 |

- **Dağılım ölçüsü:** içsel z-skoru SD-farkları, %95 GA (MV Wald; MR TSLS/oran-tahmin, Taylor-serisi SE); HAM prevalanslar %95 GA'lı
- **Baz değer (K8):** yavru 15y BMI MV-etkisi 0.32 SD (~orta); DXA-FMI MV-benzeri; MR-FMI 0.09–0.19 (nokta-pozitif AMA MV'den anlamlı-küçük ve yazarlarca pleiotropi-yönlü-yanlılıkla şişkin sayılan üst-sınır)
- **Doz–yanıt (K4):** sürekli-SD maruziyeti; doğrusallık-sapması YOK (artırılmış-parsiyel-artık + loess; cinsiyet-etkileşimi YOK) — monoton-merdiven MV'de var, MR'da çöktü
- **Zaman seyri:** doğumda MR=MV (intrauterin etki GERÇEK) → 1y'de tam-null → 4y+ null-küçük (zaman-özgül sönüm; programlama-kalıcılık iddiasını çürütür)
- **Etki büyüklüğü (standardize):** MV 0.07→0.32 SD merdiveni; MR −0.02→0.13 (15y MR-noktası bile MV'nin <%50'si, Pdiff=1.0e-3)
- **Dropout / kayıp veri:** MV complete-case MR'dan küçük (özellikle BiB paternal-BMI kaybı: SA 325–449 / WE 442–604); S17 geniş-örnek MV-tekrarı sonuç-değişmedi; DXA yalnızca ALSPAC (BiB-FMI yok); kriptik-akrabalık-çıkarma (%6.7–13.5) sonuç-değişmedi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1–2 eğri-noktaları yukarıda (P-değerleri: H0=etki-sıfır + Pdif=MR-MV-eşitliği); Fig 3–4 GWS-SNP IV merdiveni (az-SNP IV'ler geniş-GA'lı null-uyumlu; çok-SNP'e gidildikçe kesinlik↑ + MR-MV-farkı-güçlenir); S24 tam-MV-tablosu + S30/S31 non-transmitted-PRS lineer-ilişkisi (metin-özeti) + S32/S33 pleiotropi-analizleri (metin-özeti)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı kohortlarda MV merdiveni (0.07→0.32 SD + DXA-FMI-benzeri) MR'da çöküyor (1y −0.02, 4y 0.01, 10y 0.10, 15y 0.13; FMI 0.09–0.19; Pdiff 1.3e-3–4.7e-4). BW'de MR=MV (Pdiff=0.84) enstrümanın ÇALIŞTIĞINI kanıtlar → sonraki yaşlardaki çöküş enstrüman-zafiyeti DEĞİL, nedensel-sönümdür. DXA-FMI ile BMI-vekil-tavanı aşılıyor: etki DOĞRUDAN YAĞDA da yok. Hawkins'in sibling-FE deseninin (between-pozitif → within-null) genetik-triangülasyon eşdeğeridir; üstelik Hawkins'in VERİSİZLİKTEN kapatamadığı maternal-BMI kolunu kapatır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Maternal BMI'nın hiçbir etkisi yoktur" demiyor — 15y MR 0.13 [0.01–0.24] ve 14–18y FMI-MR nokta-pozitiflikleri küçük-orta nedensel etkiyi DIŞLAMAZ (yazarların kendi kaydı); lassosum-IV konfounder-korelasyonlu (Tablo 2: ebeveyn-mesleği/eğitimi/sigara/paternal-BMI ile ilişkili) → primer-MR sıfırdan-uzağa YANLI olabilir (muhafazakâr-yön: gerçek etki tahmin edilenden KÜÇÜK); non-transmitted-PRS'nin yavru adipositeyle lineer-ilişkisi (S30/S31) maternal-korelasyonlu BİR maruziyetin (pre/postnatal ayrışmamış — örn. yeme-davranışı) etkisine işaret edebilir; BiB-DXA yok, Güney-Asya-FMI genellenemez.
- **Nedensellik etiketi (K6):** KORELE (null-yönünde) · **Gerekçe:** genetik-enstrüman familial-kalıtımı ayıklayınca maternal-BMI etkisi sönüyor; doğum-sonrası MV-pozitifliği rezidüel-confounding ile açıklanıyor (Pdiff); RCT yok
- **Ters nedensellik kontrolü (K7):** uygulanabilir ve yapıldı — non-transmitted-allel MR ayrıştırıcı tasarım (kalıtılan-gen yolu blokeli; yavru/paternal genotip-ayarına gerek yok, collider-bias'tan kaçınık); zaman-önceliği var (maruziyet prekonsepsiyon/gebelik); paternal-BMI MV-ayıp-küçültmesi + negatif-paternal-kontrol literatürüyle (Background refs) yön-uyumlu
- **İnsana çeviri mesafesi:** doğrudan insan; evren 2 İngiliz kohortu (ALSPAC 1990'lar + BiB 2007–2010; WE+SA); erkek/kız birlikte (cinsiyet-etkileşimi yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Higher maternal pre-/early-pregnancy BMI is not a key driver of higher adiposity in the next generation … support interventions that target the whole population … rather than a specific focus on women of reproductive age."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "not a key driver" Fig 1–2 merdiveniyle uyumlu (MV-MR farkı + DXA-tekrarı); AMA "rather than women of reproductive age" politika-okuması Fig'in ötesine geçer — yazarların kendi "small-to-moderate effect cannot be ruled out" kaydı + BW'deki GERÇEK intrauterin etki (0.14) gebelik-dönemi müdahalelerini tümden dışlamaz

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ALSPAC pre-pregnancy kilo öz-bildirim (klinikle r=0.96, ama obezlerde düşük-bildirim eğilimi); BiB erken-gebelik BMI (prekonsepsiyon-değil); BiB paternal-BMI kaybı (MV-N çöküşü; S17 ile savunulu); DXA yalnızca ALSPAC-tek-merkez; WE+SA-dışı etnisite yok; S32 küçük-etkili-SNP'lerde MR-tahmin-yukarı-sapması (pleiotropi-şüphesi)
- **İstatistik sorunları:** lassosum-IV Tablo 2'de konfounder-korelasyonlu (ALSPAC'ta meslek/eğitim/sigara/paternal-BMI; pleiotropi-uyarısı); GWS-az-SNP IV'ler geniş-GA (null-uyumlu AMA MV-uyumlu da — kesinlik lassosum'a bağımlı); MR-Egger-intercept p≥0.023 + Cochran-Q p≥0.017 (40-test bağlamında zayıf-güvence); çoklu-sonlanım düzeltmesi yok (merdiven-tutarlılığı ile savunulu)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC/UKRI-tabanlı kohort altyapısı; 23andMe-bağlantılı yazar (Cuellar-Partida) + beyanlı roller; COI makalede beyanlı
- **Tekrarlanabilirlik (K10):** Richmond/Lawlor-tipi önceki MR null'larıyla yön-uyumlu (2017 pooled-MR 0.05 [−0.11–0.21], daha geniş-GA — bu kayıt ~80k-SNP ile kesinlik-artırımlı tekrar); paternal-negatif-kontrol literatürü (Background refs 12–18) + sibling-içi çalışmalar (refs 19–20) yön-uyumlu; PROBIT breastfeeding-RCT-null'u (emzirme-kolu) ortogonal-kol uyumu — bu kayıt maternal-BMI kolunu kapatır

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lawlor 2008 PLoS Med FTO-IV + parental-karşılaştırma (PMID 18336659-kontrolü, DXA-öncülü); MoBa-trio/SEM maternal-genetik-ayrıştırma (Deng-kaydındaki karşı-kutup notunun Fig-doğrulaması); Voerman IPD-meta (nüfus-etkisi PAF karşılaştırması); PROBIT 16y-izlem (PMCID PMC5576545, emzirme-kolu RCT-üçgenlemesi)
- **Açtığı veri açığı:** trio-tasarımda paternal-non-transmitted PRS + DXA-sibling-FE + bu-MR üçlü-triangülasyonu (aynı kohortta); prekonsepsiyonel-ölçülmüş (öz-bildirim-değil) maternal-BMI ile DXA-FMI MR-tekrarı; S30/S31 maternal-genetik-etki sinyalinin pre/postnatal ayrıştırması
