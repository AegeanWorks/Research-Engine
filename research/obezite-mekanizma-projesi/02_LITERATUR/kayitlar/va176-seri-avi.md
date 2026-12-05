# ÇALIŞMA KAYDI — va176-seri-avi (T418 VA-176: kesintisiz-MNP-BMI-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (standart MNP biyomonitoringi + prospektif BMI, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen / Fig açılmayan bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).
> Kapsam: exactly ONE ana sorgu (aşağıdaki ARAMA bölümü) + tamamlayıcı web taraması. Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'e dokunulmadı. Omurga va176 kayıtları yeniden okunmadı.

---

## KÜNYE
- **Başlık:** Kesintisiz MNP-BMI zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T418 VA-176)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır (bu turda tam-metin Fig açılmadı; yalnızca Europe PMC REST core/lite başlık-özet + web özetleri) → **kayıt TASLAK, iddia üretmez**
- **Supplement okundu mu:** uygulanmaz (seri bulunamadı; aday suppl durumu Europe PMC core'dan: Castrogiovanni hasSuppl=Y ancak BMI kolu tek-zamanlı kesit, seri değil)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T418 VA-176 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; VA-176 MNP ekseni)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu 7 isabet (core); tamamlayıcı web ~10 tekil aday
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(microplastic OR nanoplastic OR MNP) AND TITLE_ABS:(trend OR biomonitoring OR urine OR blood) AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 42465169, 41604981, 42400059, 39342804, 34464809, 36969097) + başlık-özet üç-kavram eşleşme kontrolü + web (tamamlayıcı sorgular)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) standart MNP biyomonitoringi (idrar/kan tekrarlı ölçüm, matriks + yöntem + LOD bildirimi) + prospektif BMI (≥2 zaman noktası eş-ölçüm; ulusal-kayıt, kohort-izlem, sentinel-ağ Fig/Tab), (b) K8 (mutlak + baz + payda + dönem + n + yöntem/LOD) Fig/Tab/tam-metin-gövdeden, (c) KESİTSEL≠PROSPEKTİF: kohort-adı geçmesi prospektif sayılmaz, tek-zamanlı idrar+BMI = kesit; hayvan/preprint/derleme/bibliyometrik-sayım SERİ SAYILMAZ
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması; Fig açılmadı (figür düzeyi hüküm yok → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam) | — | 7 kayıt (2026-11-06 Europe PMC REST, resultType=core) — başlık listesi tek-tek okundu, üç-kavramı birden taşıyan kesintisiz seri YOK | — | — | — | Europe PMC REST (hitCount=7) |
| Uygun kesintisiz-MNP-BMI-serisi (standart biyomonitoring + prospektif BMI, ≥2 zaman noktası Fig/Tab) | beklenen ≥1 | 0 (sıfır) | − | — | — | bu kayıt (tarama) |
| #1 Vadher 2026 derleme (diyabet, seri DEĞİL) | — | Vadher ve ark. Cureus 2026;18:e110956 (PMID 42465169, PMCID PMC13374491, doğrulanmış; hasSuppl=N, hasPDF=Y, OA=Y): "Microplastics and Diabetes Mellitus" sistematik derleme; 1.239 kayıt → 6 çalışma; 2'si doğrudan ölçüm (gebe idrarı + kan serumu), 2'si proxy/anket, 2'si ekolojik; meta-analiz yapılamadı (heterojenite). Obezite/BMI zaman-serisi YOK | — | — | — | özet/başlık (tam-metin Fig açılmadı → TASLAK) |
| #2 Zhen 2026 kesit (kohort-çerçeveli kesit, seri DEĞİL) | — | Zhen ve ark. Environ Int 2026;208:110109 (PMID 41604981, doğrulanmış; hasSuppl=N, hasPDF=N): Ma'anshan Birth Cohort'tan 10 yaş n=1.080 tek-zamanlı ölçüm; idrar 19 MP tipi (LDIR), genel saptanma %91,1, en yüksek PTFE %49,9; BMI/BMI z eşzamanlı (izlem 0 yıl). Erkek PE/PAM/küçük-boyut OR'lar + kız PA/PE OR'lar özet-düzeyde (detay VERİ tablosunda değil, Fig açılmadı) | — | — | OR/β özet-düzeyde (Fig yok → TASLAK) | özet/başlık (kesit; prospektif insidans yok) |
| #3 Castrogiovanni 2026 kesit-null (seri DEĞİL, aleyhte) | — | Castrogiovanni ve ark. Part Fibre Toxicol 2026;23:42 (PMID 42400059, PMCID PMC13617907, doğrulanmış; hasSuppl=Y, hasPDF=Y, OA=Y): Kıbrıs ilkokul n=29 ilk-sabah idrarı; SEM/EDX (<10 µm) + Py-GC/MS (PE/PP baskın); MNP <10 µm tüm örneklerde: 393–8.050 parçacık/ml (medyan 1.217; IQR 800–2.030); çap 0,88–3,44 µm (medyan 1,69; IQR 1,25–2,25). BMI-for-age / el-ağız davranışı ile anlamlı ilişki YOK (özet beyanı; Fig2 BMI-kategori dağılımı + Fig5 Spearman matrisi tam-metin Figleri açılmadı → TASLAK) | — | — | anlamlı ilişki yok (beyan) | özet/başlık + tam-metin Fig listesi (Fig açılmadı) |
| #4 Makdissi preprint fare (insan biyomonitoringi DEĞİL) | — | Makdissi ve ark. 2025 preprint DOI:10.21203/rs.3.rs-6204281/v1 (PMID yok; hasSuppl=N): kronik plastik-maruziyet fare modeli; Kupffer-hücre rezervuarı + HFD'de hepatik lipid birikimi ağırlaşması / nanoplastikte sistemik glukoz bozulması. İnsan idrar/kan + BMI serisi YOK | — | — | — | özet/başlık (preprint; seri-kritere giremez) |
| #5 Zhang 2024 sperm-kesiti (BMI kovaryat, seri DEĞİL) | — | Zhang ve ark. EBioMedicine 2024 (PMID 39342804, PMCID PMC11663775, doğrulanmış; hasSuppl=Y): Çin çok-merkezli n=113 erkek kesiti; semen+idrar 8 MP tipi (Raman); sonlanım sperm kalitesi; BMI yalnızca kovaryat (düzeltme). BMI zaman-serisi YOK | — | — | — | özet/başlık (BMI sonlanım değil) |
| #6 Hu 2022 balık-deneyi (insan DEĞİL) | — | Hu ve ark. Sci Total Environ 2022;802:149736 (PMID 34464809, doğrulanmış; hasSuppl=N, hasPDF=N): crucian sazanı 30-gün yem PE-MP (6,38 / 12,18 / 22,33 mg/balık/gün); düşük/orta-dozda büyüme artışı, yüksek-dozda düşüş eğilimi + karaciğer hasarı + mikrobiyom değişimi (özet ipucu, VERİ'ye alınmadı). İnsan biyomonitoringi + BMI serisi YOK | — | — | — | özet/başlık (Fig doğrulanmadı → TASLAK) |
| #7 Minderoo-Monaco Komisyonu (derleme, seri DEĞİL) | — | Landrigan ve ark. Ann Glob Health 2023 (PMID 36969097, PMCID PMC10038118, doğrulanmış; hasSuppl=Y): plastik yaşam-döngüsü komisyon raporu; birincil MNP-BMI serisi üretmez | — | — | — | başlık (sentez; seri-kritere giremez) |
| Aleyhte veri-1 (null kesit, seri-karşıtı) | — | Castrogiovanni 2026 (yukarıda): n=29'da MNP-konsantrasyonu × BMI-for-age kategorisi / el-ağız davranışı arasında anlamlı ilişki YOK. Fig2 (BMI-kategori dağılımı) + Fig5 (Spearman korelasyon matrisi: MNP özellikleri × BMI) tam-metin Figleri taşır ancak bu turda açılmadı → sayı taşınmadı, TASLAK | — | — | anlamlı ilişki yok (beyan) | özet beyanı (Fig açılmadı → TASLAK) |
| Aleyhte veri-2 (idrar-metot, BMI-tabakalı null) | — | Toxics 2025 çift-atış Py-GC/MS idrar metodu (PMID 40559925, PMCID PMC12197141; web tamamlayıcı): LDPE/PET en yüksek saptanma; PP × poşet-çay sıklığı r=0,52 (p<0,05); BMI (<18,5 / 18,5–24 / 24–28 / ≥28) + cinsiyet tabakalı analizde LDPE × şişe/içme-suyu ilişkisinde yalnızca içme-suyu tipi kaldı (p=0,035). MNP-BMI ana etkisi YOK (özet-düzeyi, Fig açılmadı → TASLAK) | — | — | p=0,035 (su-tipi); BMI ana-etki yok | web özeti (tamamlayıcı; Fig yok) |
| Tamamlayıcı web: prospektif-BMI boşluğu | — | `microplastic urine blood BMI obesity prospective cohort biomonitoring trend` (fast, 2026-11-06): dönenler yukarıdakilerle aynı + Cui 2026 n=420 idrar-MP × inflamasyon/oksidatif-stres (PMID 42561517, sonlanım BMI değil, kesit) + Rodriguez-Gutierrez 2026 n=98 kan+idrar eşli çift-matriks toksikokinetik (PMID 42385826, BMI sonlanımı YOK) + Barcelona 2026 n=50 dışkı+idrar × bağırsak/böbrek belirteci (PMID 41802662, BMI sonlanımı YOK) + Xu 2026 PRISMA 70 çalışma kantitatif sentez (PMID 41499874, Fig1A yayın-sayısı trendi = bibliometrik, eklemli BMI-serisi değil) + Zhao 2026 derleme (PMID 42365898, birincil seri yok). Prospektif MNP→BMI insidans kaydı web'de de YOK | — | — | — | web (2026-11-06) |
| PMID doğrulama | 6/6 bulundu | 42465169, 41604981, 42400059, 39342804, 34464809, 36969097 — Europe PMC EXT_ID ile doğrulandı; core kayıtlarda geri-çekilme/düzeltme bayrağı YOK (6/6); #4 preprint PMID'siz (ResearchSquare) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (ortak seri yok; kesit OR/β CI'ları özet-düzeyde taşındı, Fig doğrulanmadı → VERİ'ye alınmadı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (MNP × BMI) K8 YOK (payda + baz + mutlak + dönem + yöntem/LOD beşlisi kurulamadı). Tekil-kesit K8 yalnızca adaylarda kısmi: Zhen n=1.080 + %91,1 saptanma; Castrogiovanni n=29 + medyan 1.217 parçacık/ml (özet-düzeyi) — ancak ≥2 zaman-noktalı seri paydası olmadığı için üçlü-kritere girmez.
- **Doz–yanıt (K4):** uygulanmaz (seri yok)
- **Zaman seyri:** ≥2 zaman-noktalı standart-MNP-biyomonitoring + prospektif-BMI eş-serisi 7 + web taramasında YOK. En yakın zaman-boyutu: Xu 2026 Fig1A yayın-sayısı artışı (bibliometrik, biyolojik eş-ölçüm değil) + Zhen/Castrogiovanni tek-zamanlı kesitler (izlem 0).
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 (7 ana-sorgu başlığı + web adayları; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) standart-MNP-biyomonitoring + prospektif-BMI eş-serisi YOK (joint-count = 0). En yakın biyolojik eş-ölçümler tek-zamanlı kesitlerdir: Zhen 2026 (n=1.080, idrar-LDIR × BMI, cinsiyet-ayrımlı pozitif yön — kesit) ve Castrogiovanni 2026 (n=29, idrar-SEM/EDX+Py-GC/MS × BMI-for-age, null — kesit). İkisi de prospektif insidans kuramaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "MNP-BMI ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Zhen'deki PE/PAM/PA OR'ları prospektif risk olarak OKUNAMAZ (tek-zamanlı idrar + eşzamanlı BMI; ters-nedensellik + kalıntı-karıştırıcı açık; Fig açılmadı). Castrogiovanni null'u popülasyon-null olarak OKUNAMAZ (n=29, keşifsel, ORGANIKO LIFE+ artığı, harmonize-protokolsüz). Xu Fig1A yayın-artışı biyolojik maruziyet-artışı olarak OKUNAMAZ (bibliometrik sayım). Vadher'deki 6-çalışma çağrışımı nedensellik olarak OKUNAMAZ (yazarların kendi kısıtı: büyük prospektif kohort yok).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: tek-nokta idrar-MNP atılımı maruziyeti değil, dağılım-atılım dengesini yansıtabilir; BMI→diyet/ambalaj-maruziyeti yönü dışlanamaz, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak seri yok). Kesit adaylar yaşayan-birey idrar matriksidir (akciğer-arşiv değil), ancak tekrarlı-ölçüm + LOD-tablosu + prospektif-izlem taşımaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Zhen ve ark.: erken-yaşam MP-maruziyeti ile çocuk BMI/BMI-z arasında anlamlı cinsiyet-spesifik ilişkiler var (nedensellik iddiası yok; kesitsel tasarım). Castrogiovanni ve ark.: Kıbrıs ilkokul çocuklarında idrar-MNP ön-kanıtı; BMI-for-age ile anlamlı ilişki yok, harmonize-protokollü büyük-ölçekli çalışma gerekli. Vadher ve ark.: MP-maruziyeti ile diyabet arasında çağrışım var ancak büyük prospektif kohort yokluğunda nedensellik kurulamaz. Xu/Zhao derlemeleri: HBM varlığı-kanıtıdır, sistemik-doz/risk-kanıtı değildir (Suppl.2 yorumu). Hiçbir yazar-iddiasında kesintisiz MNP-BMI eş-serisi yoktur.
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — tam-metin Fig/Tab okunmadan uyum hükmü verilemez; D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + web; 7 isabetin tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Figler yeniden-digitize edilmedi (D4 tavan); TITLE_ABS tam-metinde geçen serileri kaçırır; MNP terimi plastik-katkı (PAC/fitalat/bisfenol) serilerini yakalamaz; idrar tek-nokta ölçüm zaman-içi değişkenlik + dış-kontaminasyon riski taşır (Castrogiovanni sıkı-kontrol beyan eder, LOD sayısal eşiği bu turda çıkarılmadı).
- **İstatistik sorunlar:** uygulanamaz (ortak seri yok); kesit OR/β CI'ları iddia üretilmeden taşındı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama kaydının kendisi için fon beyanı yok; adayların fon beyanı bu turda okunmadı (Zhen: Çin ulusal/eyalet fonları core'da listeli, hükme etkisi yok).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount (7) + PMID-doğrulamalar (6/6 + 1 preprint) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur; NOT: "kesintisiz MNP-BMI serisi var" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir; aleyhte kesit-null'lar seri-null ile karıştırılmamalı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Zhen H ve ark. 2026 (PMID 41604981, kapalı-erişim) — idrar-LDIR × BMI Fig/Tab K8 adayı (kesit, seri değil; tam-metin Fig açılacak); Castrogiovanni ve ark. 2026 (PMID 42400059, PMCID PMC13617907, açık-erişim) — Fig2 (BMI-kategori dağılımı) + Fig5 (Spearman matrisi) + suppl LOD/LOQ + kontaminasyon-blank detayı doğrulanacak (kesit-null adayı, seri değil); Xu H ve ark. 2026 (PMID 41499874) — PRISMA 70-çalışma Fig1A + Suppl.2 matriks-sentez adayı (bibliometrik trend, eklemli değil).
- **Açtığı veri açığı:** standart (matriks + yöntem + sayısal LOD + blank-kurtarma) tekrarlı idrar/kan MNP ölçümü + prospektif BMI izlemi (≥2 zaman noktası, K8'li ulusal-kayıt/kohort/sentinel) YOK; bu açık kapatılmadan VA-176 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

## ARAMA KAYDI (dosyada)
- **Ana sorgu (verbatim):** `TITLE_ABS:(microplastic OR nanoplastic OR MNP) AND TITLE_ABS:(trend OR biomonitoring OR urine OR blood) AND TITLE_ABS:(obesity OR BMI)`
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(microplastic%20OR%20nanoplastic%20OR%20MNP)%20AND%20TITLE_ABS:(trend%20OR%20biomonitoring%20OR%20urine%20OR%20blood)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=core`
- **hitCount:** 7 · **Tarih (UTC):** 2026-11-06 · **pageSize:** 25 · **resultType:** core · **İlk-25 taranan:** 7/7 (kalan 18 yok — hitCount=7)
- **PMID doğrulama:** `EXT_ID:42465169 OR EXT_ID:41604981 OR EXT_ID:42400059` → 3/3 bulundu (core, 2026-11-06); 39342804/34464809/36969097 ilk yanıtta doğrulandı (6/6 toplam); geri-çekilme bayrağı YOK
- **Web tamamlayıcı:** `microplastic nanoplastic MNP biomonitoring urine blood obesity BMI trend time series 2026` (deep) + `"microplastic" urine blood BMI obesity prospective cohort biomonitoring trend` (fast) — 2026-11-06; dönen tekil adaylar yukarıdakilerle aynı + Cui 2026 / Rodriguez 2026 / Barcelona 2026 / Toxics 2025-metot / Xu 2026-sentez / Zhao 2026-derleme (hepsi VERİ tablosunda)
