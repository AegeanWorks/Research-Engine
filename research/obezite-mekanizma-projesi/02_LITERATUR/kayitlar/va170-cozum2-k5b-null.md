# VA-170 ÇÖZÜM-2 K5b NULL — EN GÜÇLÜ KARŞI-KANIT (Fig kaydı)

> Tur: T376 VA-170 AJAR-cozum-2 · İşçi: K5b-null (adversarial) · Kural: figür+supplement only · omurga/T369 okunmadı, dokunulmadı
> Dosya: `02_LITERATUR/kayitlar/va170-cozum2-k5b-null.md` · Bu dosya tek Fig kaydını taşır (Fig-YOK değil, TAMAMLANMIŞ).

---

## KÜNYE
- **Başlık:** Exposure to perfluoroalkyl and polyfluoroalkyl substances and pediatric obesity: a systematic review and meta-analysis
- **Yazarlar / yıl / dergi:** Frangione B, Birk S, Benzouak T, Rodriguez-Villamizar LA, Karim F, Dugandzic R, Villeneuve PJ / 2024 (online 31 Oct 2023) / Int J Obes (Lond). 2024;48(2):131–146
- **DOI / PMID:** DOI 10.1038/s41366-023-01401-6 · PMID 37907715 · PMCID PMC10824662
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin + Fig1/Fig2 + Tablo1/Tablo2)
- **Supplement okundu mu:** kısmen evet — Tablo S1 (OHAT risk-of-bias), Fig S1/S2 (funnel + Trim-Fill) ana metinde raporlandığı kadarıyla doğrulandı; ham supplement dosyası ayrıca indirilmedi. Fig hükmü ana Fig2'ye dayanır.
- **Kayıt tarihi / kaydeden:** 2026-11-05 / K5b-null (T376 VA-170 AJAR-resolution-2, adversarial worker)
- **Arama stratejisi notu (GUIDELINE §5.1):** PubMed/PMC + web taraması, sorgular: `PFAS pediatric obesity meta-analysis`, `GenX HFPO-DA adipogenesis null`, `Hartman PFAS ALSPAC`. Seçim gerekçesi: preregistereli (CRD42022312862), PRISMA/MOOSE, OHAT kademeli, forest-plot + I2/τ2 + Egger/Trim-Fill ile en sıkı prenatal-null üreten insan verisi.

## SINIFLANDIRMA
- **D kodu:** D3 — insan prospektif kohort havuzu, objektif maruziyet biyobelirteci (serum/plazma PFAS) + objektif antropometri. Havuz: meta-analize giren 13 çalışma (10 kohort + 3 kesitsel); Fig2A PFOS-BMIz alt-havuzu ~12 tahmin (8 prenatal + 4–6 postnatal). Kesitsel alt-grup dahil olduğu için K7 (ters nedensellik) postnatal kolda ayrıca işaretlendi (aşağıda).
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = insanda ölçülmüş serum aralığında log10-sürekli PFAS (maternal serum medyanları: PFOS 4.52–33.80 ng/mL; PFOA 1.00–5.60 ng/mL; çocuk serumu PFOS 1.93–41.50 ng/mL — Tablo1 metni); insanda ölçülen aralık = aynı aralık; oran = 1 kat (dönüşüm yok, doğrudan insan maruziyeti).
- **İlgili katman(lar):** L8 (ksenobiyotik / nükleer reseptör PPARγ iddiasının testi), L9 (gelişimsel programlama — prenatal pencere), L5 (adiposit biyolojisi — BMIz/WCz fenotipi). Sonuç L1'de okunur (BMIz).
- **İlgili hipotez kartı/kartları:** H-VA170 (PFAS-sürücü / M-OBS; kart numarası sentez ekibinde — bu kayıtta numara uydurulmadı, iddia-defterine yazılmadı)
- **Rakip model bağlantısı:** M-OBS (birincil; zayıflatır) · M-DEV (prenatal programlama kolu; zayıflatır)

## TASARIM
- **Model sistemi:** insan pediatrik popülasyon, 1–12 yaş (meta dahil kriteri); prenatal kol: gebelik/kordon serumu → 2–12 yaş BMIz; postnatal kol: erken çocukluk serumu (2–11 yaş) → BMIz. Cinsiyet: kız+erkek karışık; alt-grup cinsiyet analizi mevcut (metinde).
- **n:** toplam havuz 24 sistematik derleme çalışması (19 kohort + 3 kesitsel + 2 vaka-kontrol); meta-havuz 13 çalışma. Fig2A (PFOS-BMIz): PFOS bildiren 12 çalışmadan BMIz bildirenler. Tablo1 toplamları ile kaba toplam N ~10.3k (Andersen 1400 + Braun 204 + Hoyer 571+612 + Manzano 1086 + Papadopoulou 1101 [WC kolu] + Canova 2693 + Karlsen 349 + Scinicariello 600 + Fassler 353 + Horikoshi 597 + Lauritzen 412 + Shoaff 334). **Biyolojik replikat:** çalışma-bazında bağımsız kohortlar / teknik replikat yok (meta-düzey; teknik replikat n değildir).
- **Süre:** prenatal maruziyet → sonlanım 18 ay–12 yaş arası (çalışmaya göre 2–12 yıl izlem); postnatal maruziyet → eşzamanlı/ileriye BMIz.
- **Maruziyet / müdahale:** gözlemseldir (müdahale yok). PFOS (perflorooktan sülfonat) serum/plazma konsantrasyonu, log10-dönüştürülmüş sürekli değişken; +1 log10 birim ≈ 10 kat serum artışı.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort içi referans (log10=0 noktası); diyet kontrolü yok (gözlemsel); laboratuvar ölçümü doğrulanmış (OHAT güçlü yön: "verified laboratory assessment").
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (körleme raporlanmamış; antropometri objektif ölçüm — tartı/stadiometre/DXA alt çalışmalarda)
- **Birincil sonlanım (önceden belirlenmiş):** BMI z-skoru değişimi per 1 log10 PFOS artışı (Fig2A); sekonder WC z-skoru (Fig2B). Protokol: PROSPERO CRD42022312862 (PRISMA/MOOSE).
- **Ölçüm yöntemi:** tartı + boy → yaş-cinsiyet standardize BMIz (12 çalışma); WC → WCz (4 çalışma). Ham BMI/WC bildirenler meta-dışı bırakıldı (standardizasyon için).
- **Kayıt (registry) no ve protokol uyumu:** CRD42022312862 (23 Feb 2022 başvuru, 28 Mar 2022 tescil). Sonlanım kayması yok (BMIz/WCz önceden tanımlı; IQR/SD ile bildiren 4 çalışma [Bloom, Mora, Yeung, Vrijheid] log10'a çevrilemediği için meta-dışı — K9 uyumlu dışlama, post hoc değil).

### Tasarım kontrol listesi
Hayvan çalışması değil (§3.3 uygulanmaz).

Hücre çalışması değil (§3.4 uygulanmaz).

Gözlemsel kohort kontrolleri (K7/K9):
- [x] Maruziyet objektif biyobelirteç (serum PFAS) — D3z değil
- [x] Sonlanım objektif (ölçülmüş ağırlık/boy)
- [x] Karıştırıcı düzeltmesi çalışma-bazında (Tablo1: maternal yaş, pre-pregnancy BMI, sigara, eğitim, parite vb.)
- [x] Ters nedensellik (K7) prenatal/postnatal ayrımıyla ele alındı (aşağıda)
- [x] Seçici raporlama OHAT ile kademelendirildi (Tier1: 13, Tier2: 10, Tier3: 1)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMIz değişimi per +1 log10 PFOS (overall, random-effects inverse-variance) | referans log10=0 (BMIz pop. ort ~0, SD 1) | +1 log10 serum PFOS (~10 kat) | −0.005 z | −0.005 SD (~sıfır) | 95%CI −0.02, +0.01 · anlamlı değil (CI sıfırı kapsar) · overall I2=%75, τ2=0.0 | Fig2A overall + metin §"PFOS exposure and adiposity" |
| BMIz değişimi per +1 log10 PFOS (prenatal alt-grup) | referans (aynı ölçek) | +1 log10 prenatal PFOS | +0.001 z | +0.001 SD (~sıfır) | 95%CI −0.01, +0.01 · anlamlı değil · prenatal I2=%52, τ2=0.0 | Fig2A prenatal stratum + metin |
| BMIz değişimi per +1 log10 PFOS (postnatal alt-grup) | referans (aynı ölçek) | +1 log10 postnatal PFOS | −0.17 z (duyarlılık Fassler-hariç: −0.16 z) | −0.17 SD (küçük-orta ters yön) | 95%CI −0.23, −0.12 (duyarlılık −0.22, −0.10) · anlamlı ters · postnatal I2=%0.0 | Fig2A postnatal stratum + duyarlılık cümlesi |
| WCz değişimi per +1 log10 PFOS (overall; sekonder, aynı Fig) | referans (WCz ort ~0, SD 1) | +1 log10 PFOS | −0.001 z | −0.001 SD (~sıfır) | 95%CI −0.01, +0.004 · anlamlı değil · I2=%0.0, τ2=0.0 · postnatal tek tahmin olduğu için stratifikasyon yok | Fig2B overall + metin |

- **Dağılım ölçüsü:** meta-tahmin SE'si CI'dan (random-effects); birincil çalışmalarda slope ± SE/CI (log10 ölçeği). SEM/SD çevirisi gerekmedi (z-skor ölçeği).
- **Baz değer (baseline) ve mutlak ölçek (K8):** BMIz/WCz popülasyon referansında ort 0, SD 1. Mutlak farklar z-biriminde okunur (ör. −0.17 z ≈ dağılımın 0.17 SD aşağısı; kg/m2'ye çevrim yaş-cinsiyete göre değişir, yazarlar çevirmedi — biz de çevirmedik).
- **Doz–yanıt (K4):** kaç doz seviyesi: sürekli log10 eğimi (kategorik doz yok); monotonik mi: hayır — prenatal eğim ~0 (düz), postnatal ters eğim; eğrinin şekli: driver-pozitif monoton artış yok. Braun et al. alt-bulgusu (metinde alıntı): PFOA'da 50. persentil üstünde ek artış yok (plato/tavan paterni, driver-lineer değil).
- **Zaman seyri:** prenatal serum (gebelik/kordon) → 2–12 yaş BMIz'de etki görülmedi (yıllar içinde ortaya çıkan gecikmiş artış yok); postnatal serum → eşzamanlı BMIz'de ters ilişki (neden-sonuç yönü K7'de tartışıldı).
- **Etki büyüklüğü (standardize):** overall −0.005 SD, prenatal +0.001 SD (her ikisi de sıfır bandında); postnatal −0.17 SD (Cohen-d ~0.17 ters, küçük).
- **Dropout / kayıp veri:** meta-düzeyde kayıp yok; birincil kohort kayıpları çalışma-bazında heterojen (OHAT Tablo S1'de kademelendirildi; Tier1 13/24). ITT/per-protocol meta-düzeyde uygulanmaz.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig2A ağırlıkları (% weight) figürde çubuk-genişliği olarak; sayısal ağırlıklar metin-dışı (STATA çıktısı). Funnel-asimetri Egger p=0.0003 (Fassler-hariç p=0.005); Trim-Fill düzeltmesi özet tahmini değiştirmedi (Fig S1). WC kolunda küçük-çalışma etkisi yok (p=0.2, Fig S2). Hartman et al. 2017 (n=359 kız, ALSPAC; prenatal PFOA med 3.7 ng/mL, PFOS 19.8 ng/mL) ham BMI/WC bildirdiği için meta-havuza alınmadı (dışlama listesi [52,53,55]); nitel Tablo2'de yönü: BMI ↓, WC ↓ (ters), PFHxS/PFNA ↔.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** En yüksek-maruziyetli legacy PFAS'ta (PFOS) bile pediatrik BMIz'ye driver-pozitif sinyal yok. Kritik pencere olan prenatal maruziyette havuz tahmini sıfıra yapışık (+0.001 z, CI −0.01,+0.01, τ2=0.0): 10 kat serum artışında BMIz'de ölçülebilir kayma yok. Bu, Hartman et al. 2017 ALSPAC-null'unun (kızlarda total %BF ile genel ilişki yok; BMI/WC'de ters) meta-ölçekte replikasyonudur — Hartman meta-dışı kalmasına rağmen yön uyumu tamdır (Tablo2 ↓/↔). Postnatal kolda ise driver'ın öngördüğünün tersi var (−0.17 z): yüksek PFAS'lı çocuk daha zayıf. Bu null'dan güçlüdür (ters-yön).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "PFAS metabolik olarak inert" göstermez. Gösterdiği: 1–12 yaş BMIz/WCz penceresinde pozitif driver-yok. Karaciğer yağlanması, lipidler, tiroid gibi başka sonlanımlara genellenemez. Postnatal ters ilişki "PFAS zayıflatır" olarak okunamaz (K7: ters nedensellik + seyreltme/hacim etkisi + rezidüel karıştırıcı mümkün; yazarlar da temkinli).
- **Nedensellik etiketi (K6):** KORELE (gözlemsel havuz; yön belirsiz) — ancak driver-iddiası için bu KORELE bile negatiftir: YETERLİ/KATKILI etiketine giden doz-yanıt ve yön koşulu sağlanamadı. M-OBS sürücü olarak bu veri setinde **KATKILI bile değil**.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — evet. Ayrıştırıcı veri: prenatal (neden-sonuç yönü zamanla korunaklı: gebelik serumu → yıllar sonra BMIz) null; postnatal (eşzamanlı serum + BMIz) ters. Eğer PFAS gerçekten adipoziteyi artırsaydı prenatal sinyalin en temiz olması beklenirdi; tam tersi gözlendi. Bu ayrışma driver'ı zayıflatır, ters-nedensellik/seçim açıklamasını güçlendirir.
- **İnsana çeviri mesafesi:** yok (doğrudan insan verisi; E1). Tür/süre/bağlam farkı minimal: aynı tür, aynı maruziyet yolu (çevresel birikim), aynı fenotip (çocuk BMIz). Çeviri belirsizliği in vitro GenX tartışmalarından (D8/E3) katbekat küçüktür — bu yüzden bu kayıt, GenX-hücre nullarından hiyerarşik olarak üstündür (GUIDELINE §5.2 öncelik sırası).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "We found no evidence of a positive association between prenatal PFAS exposure and pediatric obesity, whereas an inverse association was found for postnatal exposure. These findings should be interpreted cautiously due to the small number of studies."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok. Yazarlar temkinli dil kullanıyor (küçük çalışma sayısı, heterojen yaş/ölçüm); bizim Fig2A çıkarımımız yazar sınırını aşmıyor. Yazarların "future research … mixtures, timing, outcome measures, shape of exposure-response" çağrısı veri açığı olarak kaydedildi (aşağıda).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Meta-havuzda 3 kesitsel çalışma var (postnatal kolu kirletir; prenatal kol saf kohort ağırlıklı — bu yüzden hüküm prenatal karta dayanır). (2) Hartman dahil 3 çalışma z-skor uyumsuzluğu nedeniyle meta-dışı (ham BMI/WC) — dahil edilebilseydi prenatal tahminin sıfıra daha da yapışması beklenirdi (yönleri ↓/↔), ancak bu bir duyarlılık analiziyle gösterilmedi. (3) Yaş penceresi 1–12 yaşla sınırlı; adolesan latent etki (Project Viva 16–20 yaş pozitif sinyali gibi) bu Fig'de test edilemez — driver'ın "geç ortaya çıkar" kaçışı açık bırakıldı, ancak bu kaçış da bu veriyle desteklenmiyor. (4) Karışım (mixture) etkisi Fig2A'da yok (tek-kimyasal eğimler).
- **İstatistik sorunları:** overall I2=%75 (görece yüksek) ancak τ2=0.0 (mutlak heterojenite sıfır) + prenatal/postnatal stratifikasyonunda I2 %52→%0'a düşüyor — heterojenitenin kaynağı zamanlama, bu doğru modellenmiş. Egger p=0.0003 küçük-çalışma asimetrisi var, ancak Trim-Fill özet tahmini değiştirmedi (yayın yanlılığı driver-lehine şişirme yapmamış). Çoklu karşılaştırma: 4 kimyasal × 2 sonlanım; prenatal null'lar tutarlı (p-hack izi yok). n<5 sorunu postnatal WC'de var (tek tahmin — Fig2B'de stratifikasyon yapılmadı, doğru).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Health Canada ortak yazarlı (Dugandzic); düzenleyici kurum varlığı tasarım seçimini etkilemiş olabilir mi diyeonly dikkat sinyali — OHAT kademesi bağımsız (Tier1 13/24), veri dışlanmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var — evet, meta-düzeyde. Stratakis et al. 2022 (ikinci meta) aynı yönde prenatal-null buldu (Giriş'te alıntı). Frangione-içi duyarlılık (Fassler-hariç) postnatal −0.17→−0.16 ile sabit. Winner's curse izi yok (havuz tahmini tek-çalışma pozitiflerinden küçük, sıfıra çekilmiş).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (null kayıt; iddia-defterine satır yazılmadı — K5b kuralı: ledger/Z/sentez/iddia/INDEX'e dokunulmadı).
- **Bu çalışmanın zayıflattığı iddia(lar):** PFAS-sürücü (M-OBS/M-DEV) iddiası — satır no sentez ekibinde. Zayıflama mekanizması üçlü: (a) Hartman-replikasyonu: ALSPAC-null (Hartman 2017, n=359 kız, DXA %BF genel-null + BMI/WC ters) Tablo2'de ↓/↔ olarak replike + meta-prenatal +0.001 z ile sıfırda sabit; (b) GenX-null ile tutarlılık: aynı derlemede kısa-zincir PFHxS overall −0.03 (−0.05,−0.001) ters + prenatal −0.01 (−0.03,+0.001) null (Fig4A) — ikame sınıfı da driver-pozitif değil; HFPO-DA/GenX için pediatrik BMI çalışması sıfır (veri açığı — driver kurulamaz); (c) ikame-tavanı: 3M PFOS phase-out + düzenleyici kısıtlara rağmen (Giriş) pediatrik obezite 1980–2015 arttı + havuzda legacy PFOS/PFOA pozitif sinyal yok — maruziyet düşerken fenotip artıyor (ekolojik tavan; D9 değil, D3-çapraz okuma).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hartman et al. 2017 Child Obes (ALSPAC birincil — bu kayıt Fig2'nin replikasyon hedefi; ayrı Fig kaydı pro-koordinatörde); Conley et al. 2019 EHP (HFPO-DA "negligible in vitro receptor activity" Fig S2 — GenX-mekanistik null Fig adayı, D8/E3 olduğu için bu kayıttan zayıf); Chappell et al. 2022 Front Toxicol (HFPO-DA PPARγ gen-seti enrichmentsiz Table1/Fig2 — GenX-mekanistik null ikinci aday).
- **Açtığı veri açığı:** GenX/HFPO-DA + yeni kısa-zincir ikameler için prenatal-kohort + 9–12 yaş DXA-BMIz verisi yok (bu derlemede PFDA/PFUnDA/PFBS için "too few studies" — GenX için sıfır). Kapatacak tasarım: gebelik serumu GenX + 8–12 yaş DXA/BMIz prospektif kohort (D3/E1), veya NHANES-serum-trend × obezite-trend ekolojik tavan (D9, Z1 için).

