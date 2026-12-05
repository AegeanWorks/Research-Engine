# ÇALIŞMA KAYDI — Seghieri 2026, Toskana 2010–2021 GDM + pregestasyonel obezite trendi (IADPSG-era kesitli)

> Kural K1: VERİ bölümü Tablo 1–2 + Fig 1–2 sayılarıyla dolduruldu.
> Sorgu damgası: 2026-11-04 · Europe PMC REST: TITLE_ABS:(maternal OR prepregnancy OR pre-pregnancy) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(trend OR prevalence OR secular) AND TITLE_ABS:(national OR population).
> T249 omurgası üzerine: T249'un ABD-serilerine AVRUPA/ülke-dışı kesit ekler (İtalyan bölgesel doğum kayıtları) + KRİTER-ERA ayrımı (iki-aşamalı→IADPSG 2012-sonu) + GDM-paraleli (makrozomi/sezaryen ayrışması).

---

## KÜNYE
- **Başlık:** Temporal Trends and Determinants of Gestational Diabetes Mellitus and Perinatal Outcomes in Tuscany, Italy (2010–2021).
- **Yazarlar / yıl / dergi:** Seghieri G, Gualdani E, Francesconi P, Franconi F, Di Cianni G / 2026 / J Clin Med 15(14):5611
- **DOI / PMID:** 10.3390/jcm15145611 / PMID 42513525 (PMCID PMC13413054; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1–2 + Fig 1–2 okundu)
- **Supplement okundu mu:** evet sayılır — ayrı supplement dosyası YOK (tüm sayılar ana metin Tab/Fig'de)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va165 (literatür alt-oturumu)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3z — bölgesel doğum-kayıt tabanlı tekrarlı-kesitsel seri; maruziyet/sonlanım idari algoritmayla (ebe-kayıtlı BMI + reçete/uzman/OGTT-kaydından GDM türetmesi; OGTT glukoz değerleri analize girmedi) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = yok (gözlemsel prevalans; doz birimi takvim yılı) ; insanda ölçülen aralık = aynı (popülasyon BMI/GDM aralığı) ; oran = ~1 kat
- **İlgili katman(lar):** L9 (gelişimsel programlama: maternal pregestasyonel durum) + L4 (periferik hormonal: GDM/insülin-reçete yükü) + L1 (organizma fenotipi: BMI/obezite prevalansı)
- **İlgili hipotez kartı/kartları:** (öneri) H21 — ana oturum atar
- **Rakip model bağlantısı:** M-DEV (test edilen: pregestasyonel obezite + yaş + parite + HPMC-kökenin GDM-seyrine katkısı)

## TASARIM
- **Model sistemi:** insan popülasyonu; Toskana (İtalya) 15–45 yaş tekil canlı doğumlar, CeDAP (doğum yardım sertifikası, ebe-kayıtlı; kamuda doğumların >%95'i) + idari sağlık veritabanı bağlantısı
- **n:** toplam 266.394 tekil gebelik (2010: 25.842 → 2021: 18.889; yıllık Tab 1); **biyolojik replikat** yok / teknik replikat yok
- **Süre:** 2010–2021 (12 yıllık seri)
- **Maruziyet / müdahale:** takvim yılı (Poisson'da sürekli yıl) + kriter-era (2012-sonu politika kesiti); müdahale yok (gözlemsel)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** GDM-olmayan gebelikler (stratifikasyon Fig 2); İtalyan/Batı-köken vs HPMC-köken (PR 0.651)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (i) GDM prevalansı arttı mı; (ii) maternal-fetal komplikasyonlar eşlik etti mi; (iii) ilişki risk-faktörü seyrine bağlı mı
- **Ölçüm yöntemi:** GDM = doğrulanmış idari algoritma (insülin-reçetesi [İtalya'da gebelikte tek izinli] + diyabet-uzmanı/eğitimi + postpartum-6ay OGTT'den ≥1'i; validasyon sens 0.460–0.520, spes 0.976–0.990, PPV 0.805–0.920); pregestasyonel obezite = CeDAP BMI≥30; makrozomi ≥4000 g; preterm ≤37 hf; distres Apgar-5 ≤7
- **Kayıt (registry) no ve protokol uyumu:** retrospektif kayıt-bağlantısı; etik/faydalanıcı onayı muaf (GDPR psödonimize); K9: ön-kayıt yok; sigara/SES/eğitim tutarsız-eksiklik nedeniyle model-DIŞI

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kayıtları)
Hücre çalışması ise (§3.4): uygulanamaz (insan kayıtları)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Pencere + kriter-era (tüm tahminler için):** era-A = 2010–2012 iki-aşamalı 75 g OGTT; era-B = 2013 geçiş (898/2012 kararı) → 2014+ tam IADPSG tek-aşamalı 75 g OGTT (erken-tarama 16–18 hf yüksek-risk / 24–28 hf orta-risk; düşük-risk tarama-dışı — pratikte düşük-risklilerin de önemli kısmı tarandı).

| Sonlanım | Kontrol (2010) | Müdahale (2021; trend) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| GDM prevalansı | %8.23 (2.127/25.842) | %14.43 (2.726/18.889) | +6.20 puan | +%75 relatif | yıl-PR 1.043 (1.040–1.047), p<0.0001 | Tab 1 + §3 + Tab 2 |
| GDM dönem-ortalaması | — | %11.37 (30.299/266.394) | — | — | — | Tab 1 |
| Pregestasyonel obezite (BMI≥30) | %6.17 (1.604/25.842) | %8.31 (1.588/18.889) | +2.14 puan | +%34.7 relatif | yıl-PR 1.026 (1.022–1.031), p<0.0034 | Tab 1 + Tab 2 |
| Makrozomi (≥4000 g) | %6.00 (1.561/25.842) | %5.57 (1.055/18.889) | −0.43 puan | −%7.2 relatif | yıl-PR 0.987 (0.983–0.992), p<0.0001 | Tab 1 + Tab 2 |
| Sezaryen | %27.8 (7.193/25.842) | %25.41 (4.857/18.889) | −2.4 puan | −%8.6 relatif | yıl-PR 0.995 (0.993–0.997), p<0.0001 | Tab 1 + Tab 2 |
| GDM→makrozomi (ayarlı) | referans (non-GDM) | PR 0.854 (TERS: GDM'de daha AZ makrozomi) | — | −%14.6 | 0.810–0.900, p<0.0001 | Tab 2 |
| Obezite→GDM (ayarlı) | referans (non-obez) | PR 2.337 (obezitede ~2.3 kat GDM) | — | +%133.7 | 2.260–2.410, p<0.0001 | Tab 2 |
| GDM→preterm (ayarlı) | referans | PR 1.243 | — | +%24.3 | 1.205–1.283, p<0.0001 | Tab 2 |
| GDM→sezaryen (ayarlı) | referans | PR 1.163 | — | +%16.3 | 1.138–1.188, p<0.0001 | Tab 2 |
| Apgar ≤7 (yıllık seyir) | %1.35 (2010) | %1.54 (2021) | +0.19 puan | — | yıl-PR 1.015 (1.005–1.024), p=0.0001; GDM-ilişkisi ns (PR 0.946) | Tab 1 + Tab 2 |
| HPMC-köken gebelik payı | %16.92 (2010) | %19.77 (2021; ara-yıllarda %21–22 zirve) | +~3–5 puan | — | İtalyan-vs-HPMC GDM PR 0.651 (0.633–0.669) | Tab 1 + Tab 2 |
| Yıllık doğum sayısı | 25.842 (2010) | 18.889 (2021) | −6.953 | −%26.9 | — | Tab 1 |

- **Dağılım ölçüsü:** n/N prevalanslar + Poisson-robust PR (%95 CI); aşırı-dağılım deviance/df 0.197–0.714 (uygun)
- **Baz değer (K8):** 2010 tabanı yukarıda; medyan maternal yaş 32→33 (sabit-ish); medyan doğum ağırlığı 3290→3290 g (sabit)
- **Doz–yanıt (K4):** doz = yıl (12 seviye); GDM monoton-artan (2012'de geçici dip %9.43 → 2013 %9.55 → sürekli yükseliş); obezite monoton-artan
- **Zaman seyri / dönüm noktası:** 2012→2013 kriter-geçiş basamağı (iki-aşamalı→IADPSG; 2013 geçiş yılı, 2014+ tam-uygulama); yazarın yorumu: dip+yükseliş IADPSG-duyarlılığıyla uyumlu. Metabolik kırılma YOK (obezite kesintisiz artıyor).
- **Etki büyüklüğü (standardize):** GDM +6.2 puan (+%75); obezite +2.1 puan (+%35); obezitenin GDM'ye etkisi PR 2.34 (güçlü); GDM'nin makrozomiye etkisi TERS (0.85)
- **Dropout / kayıp veri:** analize giren değişkenlerde kayıp <%10; sigara/SES/eğitim model-dışı (tutarsız eksiklik); ölü-doğum/geç-kayıp CeDAP'ta YOK (yük alt-tahmini)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (GDM/obezite/HPMC/primipar eğrileri + regresyon çizgileri, sayı Tab 1'de); Fig 2 (GDM-içi: pretermde belirgin yıllık artış; GDM-dışında sezaryen düşüşü GDM'lide YOK; makrozomi İKİ stratumda da düşüş; Apgar-düşüklük non-GDM'de hafif artış)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 12 yılda GDM +6.2 puan (+%75) artarken pregestasyonel obezite de +2.1 puan (+%35) arttı; yıl-etkisi ikisinde de bağımsız anlamlı (PR 1.043 ve 1.026). Obezite, GDM'nin (PR 2.34) ve makrozomi/sezaryen/distresin GDM'den DAHA güçlü belirleyicisi. Kriter-erası (2012-sonu IADPSG) 2012-dipi + 2013-sonrası süreklilikle izlenebilir bir basamak koydu.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** GDM-artışı ≠ tamamen metabolik kötüleşme (kriter-duyarlılığı + HPMC-kompozisyon + yaş katkısı kantifiye EDİLEMEDİ — yazar da "göreli katkıyı ayırmak zor" yazar). TERS GDM-makrozomi ilişkisi "GDM koruyucu" DEĞİL (erken-doğurtma + etkin yönetim + algoritmanın kompleks-vakaları yakalaması adayları; yazarın üç hipotezi).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** tekrarlı-kesitsel kayıt; yıl + kovaryat ayarlı PR'lar; ters-nedensellik/formal tanımlama yok; algoritma-duyarlılığı düşük (0.46–0.52) → gerçek prevalans alt-tahmini
- **Ters nedensellik kontrolü (K7):** uygulanamaz-yok (seri-tasarım; formal test yok)
- **İnsana çeviri mesafesi:** doğrudan insan; evren Toskana kamu-ağırlıklı bakım (~%90 kamu, >%95 kamu-doğumu; özel-sektör genellenemezliği); algoritma kompleks-vakaya eğilimli olabilir (PPV yüksek, sens düşük)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "GDM artışı başlıca yükselen pregestasyonel obezite + yaş + multiparite + HPMC-kompozisyonuna bağlı; komplikasyonlar GDM'den çok obezite/yaş-sürümlü; prekonsepsiyonel obezite-önleme hem GDM'yi hem komplikasyonları azaltır; makrozomi/sezaryen düşüşü bölgesel politikaların etkinliğine işaret edebilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yön-uyumu var ama (i) kriter-katkısı "muhtemel" düzeyde (2012-sonrası basamak), (ii) makrozomi/sezaryen düşüşünün politika-etkisi olduğu nedensel test EDİLMEDİ (ekolojik çıkarım), (iii) ters GDM-makrozomi için üç rakip hipotez açık bırakıldı

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** algoritma-duyarlılığı 0.46–0.52 (gerçek GDM'nin ~yarısı KAÇIYOR; yakalananlar kompleks-ağır uç olabilir → ilişki-tahminleri seçimli); OGTT glukoz değerleri analize girmedi (metabolik-kontrol bilinmiyor); ölü-doğumlar yok; sigara/SES/eğitim model-dışı; HPMC-içi heterojenite (etnik-alt-grup yok); HPMC-katsayısında diferansiyel-yakalanma ile yanlılık mümkün (yazarın notu)
- **İstatistik sorunları:** tekrarlı-kesitsel → nedensel dil riski (yazar "ilişki" dilinde kalıyor, politika-çıkarımı ekolojik); parite-kodlaması (nullipar=1) + İtalyan-vs-HPMC (1/0) ters-kodlu — PR yönü okunurken dikkat
- **Finansman / çıkar çatışması (K11):** "dış fon yok; çıkar çatışması yok" (veriyi geçersiz kılmaz)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıtta yok; yazar Avrupa-meta-analizi (%10.9, Güney-Avrupa daha yüksek) + İtalyan bölgesel %6–12 aralığıyla uyumluluk not eder; Almanya-temporal-trend (Reitzle 2024) madencilik adayı (ref 3)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "GDM-artışı obeziteden bağımsız, salt-tanı-artefaktı" okumasını zayıflatır (obezite-eşzamanlı + PR 2.34); "GDM→makrozomi artışı" beklentisini zayıflatır (TERS PR 0.854 + iki-stratumda makrozomi düşüşü)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Reitzle 2024 (Almanya GDM temporal-trend + deprivasyon, ref 3); Chu meta-analizi (prepregnancy-BMI→GDM gradyanı, ref 9); Güney-Çin GDM-makrozomi düşüş serisi (ref 32)
- **Açtığı veri açığı:** kriter-erası öncesi/sonrası OGTT-değerli kohortla duyarlılık-katkısının ayrıştırılması (IADPSG-katkısı vs metabolik-katkı); HPMC-alt-etnik + SES katmanlı seri
