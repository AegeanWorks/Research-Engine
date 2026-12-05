# VA-173 POP SERUM-TRENDİ — TEK ARAMA-DİZESİ KAYDI

## KÜNYE
- **Kayıt:** `va173-pop-serum-trend.md`
- **Tarih / tur:** 2026-11-04 / VA-173 trend (tek arama-dizesi görevi)
- **Kapsam:** POP serum-trendi + eklemli-seri varlığı taraması; defter/ledger/Z-skoru/senteze dokunulmadı
- **Atanmış sorgu (verbatim):** `TITLE_ABS:(POP OR "persistent organic pollutant" OR DDT OR DDE OR HCB OR chlordane) AND TITLE_ABS:(trend OR "time series" OR NHANES OR serum) AND TITLE_ABS:(decline OR decrease OR 2000 OR 2010)`
- **Kaynak:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), `resultType=core`, 2026-11-04 + web tamamlayıcı (MDPI açık-metni, CDC Fourth Report havuzu)
- **Dönen / isabit:** **402** (tam dize, `hitCount=402`); ilk 25 başlık/özet tarandı
- **Tam metne erişildi mi:** kısmi — REST özet + MDPI açık-metni websearch önbelleğinden erişildi; EuropePMC makale-HTML 403 → Fig.1 görsel-doğrulama açılmadı → ilgili bölüm **TASLAK + K12f** bayraklı
- **Supplement okundu mu:** hayır
- **Kaydeden:** VA-173 trend taraması

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/kayıt; bu dosya etki tahmini üretmez; trend sayıları alıntıdır)
- **E kodu:** E4 (insan-serumunda ≥2-noktalı POP/OCP serisi VAR — Li 2022, altı NHANES cycle; ancak aynı-popülasyonda POP×adipozite joint-trend-modeli YOK)
- **İlgili katman(lar):** L2 (maruziyet-trendi / serum biyomonitoring)
- **İlgili hipotez kartı/kartları:** H-kartı omurgası yeniden okunmadı (kilitli); zincir çakışırsa mevcut iddia-no'ya bağlanır, bu turda ikinci iddia yazılmadı
- **Rakip model bağlantısı:** yok (maruziyet-trend kaydı; model testi değil)
- **K1:** Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi

## TASARIM
- **Model sistemi:** Literatür taraması; NHANES-tipi serum POP/OCP zaman-serisi (DDT/DDE/HCB öncelikli) + aynı-popülasyonda POP×adipozite eklemli-analiz arandı.
- **n:** Tarama n = 402 başlık/özet (ilk 25 tarandı); Fig/Tab düzeyine inen serum-trend adayı = 1 (A1, aşağıda); hava-serisi AYRI aday = 1 (A2).
- **Süre / dönem:** Sorguda tarih filtresi yok; aday dönemleri 2005–2006 → 2015–2016 (A1, serum) ve ~2010–2020 hava-karşılaştırması (A2).
- **Maruziyet / müdahale:** yok (gözlemsel tarama).
- **Kontrol grubu:** yok.
- **Randomizasyon / körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** NHANES-tipi Fig-trend (DDT/DDE/HCB düşüş-% + dönem + n) + EKLEMLİ-analiz (aynı-popülasyonda POP×adipozite joint-model) var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması; adaylarda PMID `EXT_ID` doğrulama + retraction (`PUB_TYPE:"Retraction"`) taraması; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü.
- **Kayıt no / protokol uyumu:** VA-173; **OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı.**
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan trendlerin yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu (§VERİ son satır).

## VERİ
| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **402 isabet** | Europe PMC REST, 2026-11-04, `resultType=core` |
| İlk-pencere taraması | 25 başlık/özet | aynı gün |
| Fig/Tab düzeyine inen serum-trend adayı | **1** | aşağıda (A1) |
| Hava-matriksli trend (serum değil → AYRI) | **1** | aşağıda (A2) |
| Aynı-popülasyonda POP×adipozite joint-trend adayı | **0 (bulunamadı)** | ayrı-satır, eklemli≠ayrı kuralı |

**A1 — NHANES serum-OCP trendi (DDT/DDE/HCB omurgası):**
- **Künye:** Li M ve ark., Int J Environ Res Public Health. 2022;19(7):3862. **PMID 35409545**, PMCID PMC8997618, DOI 10.3390/ijerph19073862.
- **Doğrulama:** Europe PMC REST `EXT_ID:35409545 AND SRC:MED` → kayıt döndü (`inEPMC=Y`, `inPMC=Y`); `EXT_ID:35409545 AND PUB_TYPE:"Retraction"` → `hitCount=0` (geri-çekme yok).
- **Tasarım/n/dönem:** NHANES altı ardışık cycle 2005–2006 → 2015–2016; cycle-n'leri 1973 / 2070 / 2322 / 1910 / 2157 / 1989 (toplam **n=12.421**); havuzlanmış-serum lipid-ayarlı LSGM; survey-ağırlıklı çoklu-lineer-regresyon; Table 2 + Fig. 1 / Fig. S1. **[TASLAK + K12f: EuropePMC HTML 403 nedeniyle Fig.1 görsel-doğrulama yapılamadı; sayılar MDPI açık-metni websearch önbelleği + REST özetinden alıntıdır]**
- **K8 (mutlak + baz + dönem + n) [TASLAK + K12f]:** LSGM (ng/g lipid) 2005–2006 → 2015–2016: **p,p'-DDE 444,53 → 198,97** (2-yıllık-cycle %değişim **−%14,85**); **p,p'-DDT 6,36 → 2,96** (cycle **−%14,17**); **HCB 9,62 → 8,88** (cycle **−%1,57**); β-HCH 7,37 → 3,29 (cycle −%14,87); trans-nonachlor 13,65 → 8,64 (cycle −%8,74). Uç-uca düşüş: DDE ~−%55, DDT ~−%53 (K7 hesabı, yazarın cycle-eğiminden türetildi). Cinsiyet-etkileşimi yalnızca p,p'-DDT'de (p=0,034): kadın −%15,17 / erkek −%13,07.
- **Erişim:** REST özet erişildi; MDPI açık-metni websearch ile erişildi; Fig görseli açılmadı.

**A2 — Hava-matriksli POP trendi (chlordane-terimi karşılığı, serum değil → AYRI):**
- **Künye:** Fiedler H ve ark., Chemosphere. 2023;321:138299. **PMID 36871799**, DOI 10.1016/j.chemosphere.2023.138299.
- **Tasarım:** İki dönemli hava-ölçüm karşılaştırması (~10-yıllık pencere, aynı-ülkeler); serum-matriksi yok, NHANES yok → trend-dörtlüsünün matriks ayağı tutmaz → **AYRI**, eklemli sayılmaz.
- **Erişim:** Başlık/özet düzeyi; Fig/Tab açılmadı.

**EKLEMLİ-satır (ayrı tutulur):**
- Aynı-popülasyonda POP×adipozite joint-trend-modeli (aynı kohortta serum-POP-trendi + adipozite sonlanımını birlikte modelleyen, Fig/Tab-düzeyinde iki-serili analiz): **bu 25'lik pencerede 0 — bulunamadı.**
- Not (AYRI-karıştırma uyarısı): Elobeid 2010-tipi NHANES 1999–2002 POP-BMI kesitsel-assosiasyonu (n≈2.464) bu dizenin ilk-25'inde dönmedi; dönse bile zaman-serisi taşımadığı ve dönem-penceresi A1'den (2005–2016) farklı olduğu için eklemli-trend sayılmazdı → AYRI'da kalır.

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- **Ne gösteriyor:** Atanmış dize 402 dönüyor; Fig/Tab dörtlüsünü taşıyan **serum-trendi VAR**: A1 (2005–2006 → 2015–2016, toplam n=12.421; DDE 444,53→198,97 ng/g lipid, cycle −%14,85; DDT 6,36→2,96, cycle −%14,17; HCB 9,62→8,88, cycle −%1,57). Düşüş yönü beş OCP'de tutarlı; DDT/DDE düşüşü HCB'den hızlı.
- **Ne göstermiyor:** Aynı-popülasyonda POP×adipozite **eklemli-trend YOK** (bu pencerede bulunamadı); trend varlığı maruziyet-azalışıdır, adipozite-etkisi demek değildir.
- **Nedensellik etiketi (K6):** Trend için `tanımlayıcı-seri`; adipozite etkisi için `hüküm yok` (joint-analiz yokluğunda K6 işletilemez).
- **Ters nedensellik (K7):** Trend kaydında uygulanamaz; NHANES tekrarlı-kesitsel + havuzlanmış-serum tasarımı birey-içi boyuna-değişimi vermez; yaş/etnisite-altgrup farkları maruziyet-kohort etkisini dışlamaz — yazarlar da nedensellik kurmaz.
- **K7 hesabı (yazar-eğiminden türetilmiş, yorum değil):** Uç-uca 2005–2006 → 2015–2016 düşüşü DDE'de ~−%55, DDT'de ~−%53; HCB'de ~−%8 (yavaş düşüş).
- **İnsana çeviri mesafesi:** A1 yazarları havuzlama nedeniyle birey-düzeyi kovaryat (meslek/konut/genetik) kaybını ve kesitsellik sınırını açıkça yazar.

## YAZAR İDDİASI
- **A1 (Li 2022):** Yasaklardan ~30 yıl sonra OCP'ler hâlâ saptanabilir düzeyde; 2005–2016'da tüm serilerde anlamlı düşüş var; bu, düzenlemenin işlediğini gösterir; 60+ yaş, Meksika-kökenliler ve cinsiyete-göre-yüksek gruplar izlenmelidir.
- **A2 (Fiedler 2023):** Hava-POP karşılaştırması ~10-yıllık düşüş yönündedir (serum iddiası taşımaz).
- **Veriyle uyumlu mu:** A1 yönü (negatif cycle-eğimleri + LSGM serisi) özet düzeyinde uyumlu; tam Fig görsel-doğrulaması K12f nedeniyle TASLAK bırakıldı.

## ZAYIFLIKLAR
- **Metodolojik:** `TITLE_ABS` sorgusu tam-metinde geçen serileri kaçırır; ilk-25 dışı 377 kayıt açılmadı (kapsam-dışı, TASLAK değil); Fig/Tab yalnızca A1'de kontrol edildi; A1 Fig.1 görseli 403 engeliyle doğrulanamadı (**TASLAK + K12f**).
- **İstatistik:** `hitCount=402` sorgu-anlık izdir, gün-içi değişebilir; LSGM'ler havuzlanmış-serumdan survey-ağırlıklı modelle hesaplanır, aritmetik-havuz geometrik-ortalamadan yüksektir (CDC havuz-uyarısı); birey-düzeyi bilgi kaybı var.
- **Tasarım:** Tekrarlı-kesitsel + havuzlama → birey-içi trend ve nedensellik kurulamaz; HCB düşüşü çok yavaş (−%1,57/cycle), ölçüm-gürültüsüne duyarlı.
- **Finansman / çıkar çatışması (K11):** taranmadı (tek arama kaydı).
- **Tekrarlanabilirlik (K10):** Sorgu-dizesi + tarih + `hitCount` + PMID `EXT_ID` + retraction-`hitCount=0` verildi; Europe PMC REST ile tekrarlanabilir.
- **Omurga kilidi:** H-kartı omurgası yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (taslak tarama; trend alıntısı iddia üretmez; VA-173 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 35409545 (Li 2022, Table 2 / Fig. 1 / Fig. S1 + Table S3–S6 tam sayılar, K12f kalkınca Fig görsel-doğrula); CDC Fourth Report Updated Tables Mar-2021 Vol.3 (NHANES 2005–2016 havuz-serum ham-tabloları, A1'in kaynak-havuzu).
- **Açtığı veri açığı:** VA-173 falsifikatörüne not: serum-trendi VAR (makas: DDE cycle ~−%15 / uç-uca ~−%55; DDT cycle ~−%14 / uç-uca ~−%53; HCB cycle ~−%1,6; dönem 2005–2016, toplam n=12.421); aynı-popülasyonda POP×adipozite **eklemli-trend YOK** (sorgu-iz: 402 isabet / ilk-25 tarandı → bulunamadı). H-omurgasına dokunulmadı.
