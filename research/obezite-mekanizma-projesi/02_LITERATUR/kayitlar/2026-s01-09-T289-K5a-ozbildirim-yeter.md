# T289 K5a-ALEHTE ARAMA KAYDI — Öz-bildirim trendleri pencereyi kapatmaya YETER (adversarial, bağımsız geçiş)

> TUR: T289 · Soru: VA-01 kayıp ulusal pencere 1980–88 · K5a-ALEHTE dalgası
> Brifing (bağlayıcı, adversarial): "Öz-bildirim serileri (BRFSS/NHIS) pencereyi kapatmaya YETER" tezini savunan EN GÜÇLÜ kayıtları topla. Lehte dalgadan devşirme YOK — bu sorgu bağımsız çalıştırıldı.
> Kural (bağlayıcı): Figürler + supplementler + Results-metni sayıları kanıt sayılır; abstract cümlesi asla kanıt sayılmaz. D/E + K6 + K7 her Fig-kaydında kurulur. Aleyhte sütun bu dosyanın GÖVDESİDİR.
> Şablon okundu: `99_SABLONLAR/calisma-kaydi.md`. Kayıt tarihi: 2026-11-04.
> Deftere / karta / tura / INDEX'e yazılmadı — çıktı yalnızca bu dosyadır.

---

## 1. ARAMA KÜNYESİ (tek sorgu, aynen)

```
TITLE_ABS:(BRFSS OR NHIS) AND TITLE_ABS:(obesity) AND TITLE_ABS:(trend OR 1980 OR 1990)
```

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>&format=json&pageSize=25&resultType=core`
- **Tarih damgası:** 2026-11-04 · **Filtre:** yok (tüm yıllar; pencere 1980–88 kapsamı başlıkta aranır)
- **hitCount:** **40** (2026-11-04 çekimi; Europe PMC REST `resultType=core`)
- **Tarama:** 40/40 başlık tarandı (relevance sırası ilk 10 + kalan başlıklar); doz-dışı (Taiwan-NHIS, Hawaii-BRFFS-yorum, fiziksel-aktivite-kılavuz-uyumu, kanser-sağkalım, COVID-toparlanma vb.) elendi. Aşağıdaki 4 aday S01-T289-VA01 falsifikatör-önceliklidir (trend-uyumu ve/veya düzeltme-katsayısı-kararlılığı).
- **Tamamlayıcı web:** `BRFSS NHIS self-reported BMI measured NHANES correction stability` + `BRFSS self-reported BMI correction factor stability measured obesity trend` (2026-11-04, deep, 10+10 sonuç); lehte listeden devşirme yok, kesişen kayıtlar bağımsız Fig-doğrulamasıyla yeniden ekstrakte edildi.
- **Kayıt:** `02_LITERATUR/kayitlar/2026-s01-09-T289-K5a-ozbildirim-yeter.md`

---

## 2. TOP 4 ADAY (mekanizma-öldürücü sırayla; 3'ü Fig-doğrulandı + 1'i çift-yönlü sınır-kaydı)

| # | Çalışma (kısa) | n / dönem | YETER-tezini tutan çekirdek (Fig/Tab-kaynaklı) | PMID / DOI | Durum |
|---|---|---|---|---|---|
| A1 ★ | Hattori & Sturm 2013 — düzeltme-katsayısı kararlılığı (EN GÜÇLÜ) | NHANES 1999–2008 sürekli, n=18 394 (20–89 y) | BMI-farkı ortalama **0.53 birim** sabit; tüm alt-grup × yıl etkileşimleri **NS**; obez-yanlış-sınıflama **%15.5** sabit | PMID **23712990** / DOI 10.1002/oby.20313 / PMCID PMC5800501 | **Fig-doğrulandı (§3)** |
| A2 ★ | Sturm & Hattori 2013 — BRFSS morbid-obezite trendi + NHANES-ayarlı kesim | BRFSS 1986–2010 (yıllık n 172k–423k) + NHANES 2007–08 kesim-kalibrasyonu | Self-report BMI>40 **%2.12→%3.68 (+%70)**; ayarlı-kesim (37.0K/37.3E) **%3.90→%6.55 (+%68)** paralel; ayarlı prevalans her yıl NHANES CI içinde | PMID **22986681** / DOI 10.1038/ijo.2012.159 / PMCID PMC3527647 | **Fig-doğrulandı (§4)** |
| A3 ★ | Ward vd. 2019 NEJM — kuantil-özgül düzeltme + eyalet-projeksiyon validasyonu | BRFSS 1993–2016 n=6 264 226 + NHANES n=57 131 | Düzeltme-sonrası dağılım NHANES ile **P>0.05** (her cins×dönem); ortalama kaydırma **+0.71E / +1.76K**; düzeltmesiz-trend aynı yönlü (**−5.3 pp** seviye-farkı) | PMID **31851800** / DOI 10.1056/NEJMsa1909301 | **Fig-doğrulandı (§5, supplement-metni)** |
| S4 ◐ | Flegal vd. 2019 — üç-anket karşılaştırma (sınır-kaydı: trend-paralel AMA seviye + anket-arası eşdeğersizlik) | NHANES n=43 320 + NHIS n=510 620 + BRFSS n=6 200 791, 1999–2016 | Self-report her ankette ölçülenden düşük (E: −2.0/−2.7 pp; K: −4.9/−5.7 pp); **survey-cycle obezite-farkının prediktörü DEĞİL** (Supp-Tab S7); AMA NHIS/BRFSS öz-bildirimi NHANES öz-bildirimiyle özdeş DEĞİL + erkek/kadın-oranı tersine dönüyor | PMID **31544344** / DOI 10.1002/oby.22591 / PMCID PMC7289317 | **Fig-doğrulandı (§6)** — YETER-tezini SINIRLAR |

> #1–#3 YETER-tezinin üç ayağıdır (katsayı-sabitliği + trend-şekli + düzeltme-validasyonu). #4 aynı Fig-setiyle tezin tavanını koyar: eğim korunur, seviye korunmaz; anketler-arası ikame yapılamaz. Hükme girecek her sayı ilgili §'taki VERİ tablosundandır.

---

## 3. EN-GÜÇLÜ Fig-KAYDI A1: Hattori & Sturm 2013 (PMID 23712990)

### KÜNYE
- **Başlık:** The obesity epidemic and changes in self-report biases in BMI.
- **Yazarlar / yıl / dergi:** Hattori A, Sturm R / 2013 / Obesity (Silver Spring) 21(4):856–860.
- **DOI / PMID:** 10.1002/oby.20313 / **PMID 23712990** · PMCID PMC5800501.
- **Tam metne erişildi mi:** evet (PMC OA tam-metin + Tablo 1/2/3 okundu).
- **Supplement okundu mu:** yok (makalede ayrı supplement yok; `hasSuppl:N`; duyarlılık-imputasyon + aykırı-değer-analizi Results-metninde).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-K5a aleyhte taramacısı.

### SINIFLANDIRMA
- **D kodu:** D0 (mekanizma-dışı sürveyans-metodoloji karşılaştırması; insan-gözlemsel validasyon).
- **E kodu:** E0 · **Gerekçe:** kullanılan doz = yok (kimyasal maruziyet değil; fark-metriği = ölçülen − öz-bildirim BMI); insanda ölçülen aralık = uygulanamaz; oran = uygulanamaz.
- **İlgili katman(lar):** L-dışı (VA-01 ölçüm-penceresi; mekanizma katmanı değil).
- **İlgili hipotez kartı:** T289-VA01 (kayıp ulusal pencere 1980–88 öz-bildirimle kapatılabilir mi).
- **Rakip model bağlantısı:** M-OBS lehine (gözlem-serisi yeterliliği).

### TASARIM
- **Model sistemi:** ABD sivil-kurumsal-dışı nüfus; NHANES sürekli 1999–2008 beş 2-yıllık döngü; 20–89 y, non-Hispanik Beyaz/Siyah + Meksika-Amerikalı; gebe-dışı.
- **n:** toplam **18 394** ; grup başına döngü ~3.5–4k (Tablo 1 N satırı) ; **biyolojik replikat** yok / teknik replikat yok (tek-ölçüm + öz-bildirim çifti).
- **Süre:** 1999–2008 (yıl sürekli değişken, 1999–2000'de 0'a standardize).
- **Maruziyet / müdahale:** yok (metodoloji-karşılaştırma; yüz-yüze hane-görüşmesi → haftalar sonra mobil-merkez ölçümü).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (eşleşmiş çift: her deneğin öz-bildirimi vs kendi ölçümü).
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok.
- **Birincil sonlanım (önceden belirlenmiş):** BMI-farkı (ölçülen − öz-bildirim) ortalaması + varyansı (kare-artık) + obezite-yanlış-sınıflama trendi.
- **Ölçüm yöntemi:** boy/kilo (görüşme öz-bildirimi + standardize mobil-merkez ölçümü) → BMI hesabi; STATA 12 survey-ağırlıklı regresyon.
- **Kayıt (registry) no ve protokol uyumu:** yok (sekonder-analiz); K9 — sonlanım kayması yok (üç sonlanım da raporlu).

### VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 1999–2000 | 2001–02 | 2003–04 | 2005–06 | 2007–08 | Trend p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|
| BMI-farkı genel (ort ± SD) | 0.55 (1.847) | 0.49 (1.984) | 0.46 (1.664) | 0.56 (1.770) | 0.57 (1.734) | **0.467** (varyans-trend 0.132) | Tablo 1 |
| BMI-farkı erkek | 0.31 (1.528) | 0.22 (2.014) | 0.31 (1.494) | 0.42 (1.718) | 0.36 (1.595) | 0.052 / 0.635 | Tablo 1 |
| BMI-farkı kadın | 0.80 (2.088) | 0.75 (1.917) | 0.61 (1.803) | 0.69 (1.811) | 0.77 (1.837) | 0.601 / 0.082 | Tablo 1 |
| BMI-farkı BMI≥30 | 1.26 (2.364) | 1.18 (2.387) | 1.11 (2.163) | 1.23 (2.278) | 1.27 (2.207) | 0.690 / 0.322 | Tablo 1 |
| Boy-farkı genel (ölçülen−özbildirim, cm) | −0.87 (3.036) | −0.77 (3.111) | −0.88 (2.691) | −0.92 (2.663) | −0.96 (2.789) | 0.189 / 0.091 | Tablo 2 |
| Kilo-farkı genel (kg) | 0.76 (4.215) | 0.65 (4.445) | 0.44 (4.010) | 0.70 (4.619) | 0.70 (4.236) | 0.855 / 0.724 | Tablo 3 |
| Obez-yanlış-sınıflama (BMI≥30 → non-obez) | — | — | — | — | — | **zaman-trendi NS** (tüm alt-gruplar; lojistik) | Results-metni |
| Non-obez-yanlış-sınıflama (→ obez) | — | — | — | — | — | **zaman-trendi NS** | Results-metni |

- **Dağılım ölçüsü:** SD (parantez içi; SEM değil — çeviri gerekmez).
- **Baz değer (mutlak ölçek) (K8):** 1999–2008 havuzlu ortalama BMI-farkı **0.53 birim** (öz-bildirim aşağısı); Tablo 1 döngü-ortalamaları 0.46–0.57 bandında.
- **Doz–yanıt (K4):** uygulanamaz (doz yok); yıl-sürekli + kuadratik/kübik polinomların tüm katsayıları **NS**.
- **Zaman seyri:** 5 döngüde etki-görülme yok (sabitlik bulgusu).
- **Etki büyüklüğü (standardize):** alt-grup farkları: obez vs non-obez **+0.96 birim (SE 0.066, p<0.001)**; kadın vs erkek **+0.42 (SE 0.048, p<0.001)**; 60–89 y vs 40–59 y **+0.34 (SE 0.063, p<0.001)** — seviye-farkları büyük, eğim-farkları NS.
- **Dropout / kayıp veri:** bayraklı/eksik antropometri **n=3 066** + gebe **1 078** dışlandı; MI-duyarlılığı + ±3 SD aykırı-temizliği (n=376) sonucu değiştirmiyor (metin).
- **Yalnızca figürden okunabilen veri:** yok (tümü Tablo 1/2/3 + metin katsayıları).

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 1999–2008 NHANES-içi öz-bildirim yanlılığı (bias + rastgele-hata + yanlış-sınıflama) zamana göre değişmiyor; hiçbir BMI/s cinsiyet/yaş/etnisite alt-grubunda yıl × grup etkileşimi anlamlı değil. Ortalama **0.53 birimlik** aşağılık sabit → öz-bildirimle ölçülen obezite-artışları rapor-doğruluğu-değişimine atfedilemez; gerçek-artışı yansıtır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** BRFSS/NHIS telefon/yüz-yüze-modunun NHANES yüz-yüze+ölçüm-bilgisi moduyla aynı biasa sahip olduğunu GÖSTERMİYOR (yazarlar açıkça alt-sınır uyarısı yapıyor). 1980'leri GÖSTERMİYOR (pencere 1999–2008).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** trend-paralelliği/sabitliği; öz-bildirim doğruluğu ile obezite-artışı arasında nedensel ok yok, ölçüm-değişmezliği kanıtı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir (obezite↑ → underreport↑ ?) — ayrıştırıcı veri VAR: BMI≥30 × yıl etkileşimi **NS (p=0.690)** + yanlış-sınıflama OR'u yıl ile değişmiyor → ters-yön trend-şişmesi yok.

### YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Self-reported trend artışları gerçek-artışı yansıtır, rapor-doğruluğu değişimiyle şişirilmez; şiddetli-obezite hızlı-artıyorsa öz-bildirim-trend varsa yanlılık eksik-yönlüdür (underestimate)."
- **Veriyle uyumlu mu:** evet (1999–2008 aralığında) / kısmen (telefon-anketlerine genelleme + 1980'lere projeksiyon metinde uyarıyla sınırlı) · **Fark nerede:** yazarlar NHANES-alt-sınır notunu Discussion'a koyuyor; BRFSS/NHIS'e doğrudan genelleme YAPMIYOR.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** NHANES katılımcısı ölçüleceğini BİLİYOR → telefon-anketlerinden daha doğru olabilir (mode-farkı; yazar-itaflı). 1976–2005 Kanada-ABD karşılaştırması (Gorber-Tremblay) ABD'de değişim-yok der ama Kanada'da artan-bias var → ülke/mod-bağımlılığı.
- **İstatistik sorunları:** çoklu-alt-grup testlerinde düzeltme yok (ancak TÜMÜ NS → şişme-lehine değil); n büyük olduğundan güç yeterli.
- **Finansman / çıkar çatışması (K11):** AHRQ T32 + NICHD R01HD057193 + NCI 1R03CA173040-01; beyan: çıkar-yok.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar VAR — Stommel & Osier 2012 (Int J Obes, PMID 22546777) 1988–94 vs 2005–08'de obezlerde iyileşme-tartışması; Gorber-Tremblay 2009 ABD-değişim-yok; Flegal 2019 Supp S7'de survey-cycle NS (aşağıda §6) → etki-yönü tekrarda AYNI (sabitlik).

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YETER-tezi ayak-1 (düzeltme-katsayısı kararlı).
- **Bu çalışmanın zayıflattığı iddia(lar):** "Artan-obezite-bilinci raporu-dürüstleştirdi → trend şişiyor" iddiası.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Stommel & Osier 2012 (PMID 22546777); Stommel & Schoenborn 2009 (PMID 19922675); Gorber & Tremblay 2009 (PMID 19556977).
- **Açtığı veri açığı:** 1980–88 NHANES-içi çift-ölçüm (öz+ölçülen) yok → pencereye projeksiyon varsayımı.

---

## 4. Fig-KAYDI A2: Sturm & Hattori 2013 (PMID 22986681)

### KÜNYE
- **Başlık:** Morbid obesity rates continue to rise rapidly in the United States.
- **Yazarlar / yıl / dergi:** Sturm R, Hattori A / 2013 / Int J Obes (Lond) 37(6):889–891.
- **DOI / PMID:** 10.1038/ijo.2012.159 / **PMID 22986681** · PMCID PMC3527647.
- **Tam metne erişildi mi:** evet (PMC OA + Tablo 1 + Fig 1 okundu).
- **Supplement okundu mu:** yok (ayrı supplement yok; `hasSuppl:N`; spline-model detayları Methods-metninde).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-K5a aleyhte taramacısı.

### SINIFLANDIRMA
- **D kodu:** D0 (ulusal-telefon-sürveyans trend-analizi + NHANES-kalibrasyonlu kesim-dönüşümü).
- **E kodu:** E0 · **Gerekçe:** kimyasal doz yok; maruziyet = zaman (1986–2010) + BMI-kesimi (≥40/≥50 ve ayarlı 37.0/37.3).
- **İlgili katman(lar):** L-dışı (VA-01 ölçüm-penceresi).
- **İlgili hipotez kartı:** T289-VA01.
- **Rakip model bağlantısı:** M-OBS lehine (öz-bildirim-trendi yeterli).

### TASARIM
- **Model sistemi:** BRFSS kesitsel telefon-anketi 1986–2010, kurumsal-dışı erişkinler; eyalet-göstergeli + yaş/eğitim/ırk/cinsiyet-ayarlı.
- **n:** yıllık 172 755 (2000) → 423 284 (2010); Fig 1 1986-bazlı tüm-yıllar; Tablo 1 2000–2010.
- **Süre:** 1986–2010 (düğümlü lineer-spline: 1991/1996/2001/2006).
- **Maruziyet / müdahale:** yok (gözlemsel trend; kesim-duyarlılığı: ham ≥40/≥50 vs NHANES-2007–08'den türetilmiş ayarlı ≥37.3E/≥37.0K).
- **Kontrol grubu:** yok (iç-karşılaştırma: kesimler-arası + alt-grup-paralelliği).
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım:** BMI>40 ve BMI>50 prevalansı + 1986-bazlı büyüme (Fig 1).
- **Ölçüm yöntemi:** öz-bildirim boy/kilo → BMI; birey-düzeyi lojistik-regresyon + 2010-sosyodemografisine standardize.
- **Kayıt no ve protokol uyumu:** yok; K9 — Tablo 1 + Fig 1 aynı veri, kayma yok.

### VERİ

| Sonlanım | 2000 | 2010 | Mutlak fark | % fark | CI / p | Kaynak |
|---|---|---|---|---|---|---|
| BMI>30 (ham öz-bildirim) | 19.8 (19.1–20.6) | 27.2 (27.0–27.5) | +7.4 pp | +%37 | modelde p<0.01 | Tablo 1 |
| BMI>40 (ham öz-bildirim kesimi) | 2.12 (2.00–2.26) | 3.68 (3.56–3.80) | +1.56 pp | **+%74** | p<0.01 | Tablo 1 |
| BMI>50 (ham öz-bildirim kesimi) | 0.27 (0.23–0.31) | 0.55 (0.50–0.60) | +0.28 pp | **+%104** | p<0.01 | Tablo 1 |
| BMI>40-eşdeğeri (ayarlı 37.3E/37.0K) | 3.90 (3.69–4.11) | 6.55 (6.40–6.70) | +2.65 pp | **+%68** | NHANES CI-içi her yıl | Tablo 1-son-sütun + metin |
| Fig 1 büyüme (1986=100): BMI>50 | 100 | ~1000+ | — | **10-kattan fazla** | spline-eğim p<0.01; 2005-sonrası yavaşlama anlamlı | Fig 1 |
| Ayarlı-kesim prevalans (2010) | — | **%6.6 ≈ 15.5 milyon erişkin** | — | — | NHANES-tahminiyle uyumlu | Abstract+Results |

- **Dağılım ölçüsü:** %95 CI (Tablo 1 parantezleri).
- **Baz değer (K8):** 1986-baz Fig 1; Tablo 1 2000-bazı yukarıda.
- **Doz–yanıt (K4):** uygulanamaz; kesim-şiddetiyle büyüme monoton ARTAR (≥30 < ≥40 < ≥50).
- **Zaman seyri:** 2005-sonrası yavaşlama ANLAMLI (2001–05 vs 1991–95/1996–2000 farkı yok; 2006–10 eğimi düşük); alt-grup (cinsiyet/ırk) eğimleri ayırt-edilemez.
- **Etki büyüklüğü:** ham vs ayarlı göreli-artış farkı ~6 puan (74 vs 68) → kesim-seçimi göreli-trendi değiştirmiyor.
- **Dropout / kayıp veri:** karasal-hat-dışı + kablosuz-only eksikliği (genç/Siyah/Hispanik-ağırlıklı) + CASRO-yanıt <%50 (metin-limitasyon); ağırlıklandırma + eyalet-göstergesiyle kısmi-düzeltme.
- **Yalnızca figürden okunabilen:** Fig 1 eğri-ayrışması (şiddetle monoton büyüme + 2005-kırılımı).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Göreli-trend kesim-seçimine duyarsız (ham-%74 vs ayarlı-%68 aynı-on yılda); ayarlı-BRFSS prevalansı her yıl NHANES güven-bandı içinde → "öz-bildirim trend-şekli ölçülmüş-seriyle uyumlu"nun en uzun (1986–2010) Fig-kanıtı.
- **Ne göstermiyor:** Mutlak-seviyeyi GÖSTERMİYOR (ham kesim ~2.9 pp düşük; ayarlı-kesim cinsiyete-özgü sabit varsayar). En-şiddetli-obezde bias-değişimi dışlanamaz (yazar-notu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** trend-paralelliği; kesim-dönüşümü nedensel-düzeltme değil, seviye-köprüsü.
- **Ters nedensellik kontrolü (K7):** uygulanabilir (şiddet↑ → underreport↑ ?) — ayrıştırıcı veri VAR: A1'de BMI≥30 × yıl NS + Gorber-Tremblay ABD-değişim-yok atfı → şişme-yönü yok; varsa eksik-yönlü.

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "Morbid-obezite hızla-artmaya-devam-ediyor (2005-sonrası daha-yavaş); düzeltilmiş-2010 prevalansı %6.6; BRFSS-NHANES sanıldığından-daha-uyumlu."
- **Veriyle uyumlu mu:** evet (trend + CI-örtüşmesi) / kısmen (eyalet-temsili + telefon-kapsama; yazarlar 3-limitasyonu sayıyor) · **Fark nerede:** %6.6 nokta-tahmini NHANES-2007–08 kesimine dayanır (dönem-dışı projeksiyon).

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik:** BRFSS 1986–2010'da eyalet-katılımı + 2011-öncesi ağırlıklandırma değişimleri; kablosuz-only-dışı bırakma; öz-bildirim-kesimi cinsiyet-sabiti (37.0/37.3) zamanla değişebilir.
- **İstatistik:** spline-düğüm seçimi (5-yıllık) 2005-kırılımını çerçeveler; duyarlılık-düğüm varyantı raporlu değil.
- **Finansman (K11):** NICHD R01HD057193 + AHRQ T32; çıkar-yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar VAR — Ward 2019 kuantil-düzeltmesi + Flegal 2019 üç-anket paralelliği aynı-yönlü.

### BAĞLANTILAR
- **Desteklediği iddia:** YETER-tezi ayak-2 (trend-şekli düzeltmeye-duyarsız).
- **Zayıflattığı iddia:** "Öz-bildirim-trend şişiyor / morbid-obezite plato" iddiaları.
- **Madencilikten çıkan:** Ezzati vd. 2006 JRSM (PMID 16672759) düzeltmeli-eyalet-trendleri; Yun vd. 2006 BRFSS-NHANES karşılaştırması (PMID 16231026).
- **Veri açığı:** 1986-öncesi (pencere-öncesi baz) BRFSS-yok → 1980–88'e doğrudan-köprü kurmaz.

---

## 5. Fig-KAYDI A3: Ward vd. 2019 NEJM (PMID 31851800)

### KÜNYE
- **Başlık:** Projected U.S. State-Level Prevalence of Adult Obesity and Severe Obesity.
- **Yazarlar / yıl / dergi:** Ward ZJ, Bleich SN, Cradock AL, Barrett JL, Giles CM, Flax C, Long MW, Gortmaker SL / 2019 / N Engl J Med 381(25):2440–2450.
- **DOI / PMID:** 10.1056/NEJMsa1909301 / **PMID 31851800** (supplement: NEJM Appendix + GitHub bias-correction kodu).
- **Tam metne erişildi mi:** evet (NEJM tam-metin + Appendix §2 düzeltme-metodu + §4 validasyon + §5 eyalet-trendleri + §6 duyarlılık okundu; Fig 1 haritalar + Tablo 1 projeksiyonlar).
- **Supplement okundu mu:** evet (Appendix §2 kuantil-spline + §4 kapsam-olasılığı + §6 düzeltmesiz-duyarlılık).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-K5a aleyhte taramacısı.

### SINIFLANDIRMA
- **D kodu:** D0 (sürveyans-birleştirme + multinomial-projeksiyon; mekanizma-dışı).
- **E kodu:** E0 · **Gerekçe:** kimyasal doz yok; düzeltme = BMI-kuantiline-özgü kaydırma (erkek +0.71 / kadın +1.76 birim).
- **İlgili katman(lar):** L-dışı (VA-01).
- **İlgili hipotez kartı:** T289-VA01.
- **Rakip model bağlantısı:** M-OBS lehine.

### TASARIM
- **Model sistemi:** BRFSS 1993–94 + 1999–2016 yıllık telefon-öz-bildirimi (18+ y) + NHANES ölçülen-dağılım (kalibrasyon); eyalet × alt-grup multinomial-regresyon 1990–2030.
- **n:** BRFSS **6 264 226** + NHANES **57 131** (Methods + Appendix §2).
- **Süre:** gözlenen 1993–2016 → projeksiyon 2030 (validasyon: 1990–2010-fit ile 2016-tahmini).
- **Maruziyet / müdahale:** yok (kuantil-özgü bias-düzeltmesi: cinsiyet × dönem [1993–94/1999–04/2005–10/2011–16] ayrı kübik-spline).
- **Kontrol:** iç-validasyon (1990–2010 → 2016 öngörüsü vs gözlenen).
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım:** 4 BMI-kategorisi prevalansı (<%25 / 25–<30 / 30–<35 / ≥35).
- **Ölçüm yöntemi:** öz-bildirim-BMI-kuantili → NHANES-ölçülen-fark spline'ı → birey-düzeyi kaydırma (sıra-koruyan); R-kodu GitHub'da.
- **Kayıt no ve protokol uyumu:** yok; K9 — duyarlılık (düzeltmesiz) ayrı raporlu, sonlanım-kayması yok.

### VERİ

| Sonlanım | Düzeltilmiş | Düzeltmesiz / fark | CI / p | Kaynak |
|---|---|---|---|---|
| Düzeltilmiş-BRFSS vs NHANES dağılımı (her cins×dönem) | fark YOK | — | **P>0.05** (tüm karşılaştırmalar) | Results + App §2 |
| Ortalama BMI-kaydırması | E **+0.71**, K **+1.76** (kuantille-ARTAN) | — | spline-tahmini | Results + App §2 |
| 2016 eyalet-kapsama (4 kategori) | **%94.6** CI-kapsama; ort-mutlak-hata **0.85 pp**; %10-göreli-hata-içi **%95.6** | — | validasyon (1990–2010→2016) | Results + App §4 |
| Duyarlılık: düzeltmesiz-projeksiyon (2030 obezite) | %48.9 [47.7–50.1] (düzeltilmiş) | düzeltmesiz **−5.3 pp** (göreli-hata ~%10), **trend AYNI-yönlü** | §6 | Results + App §6 |
| 2030 severe-obezite (≥35) | %24.2 [22.9–25.5] | alt-grupta benzer −sapma, yön-korunur | §6 | Tablo 1 + §6 |

- **Dağılım ölçüsü:** %95 CI (projeksiyonlar); validasyon-kapsama olasılığı.
- **Baz değer (K8):** 1990-baz multinomial-trendler (Fig 1 eyalet-haritaları); mutlak-seviye düzeltmeyle +5.3 pp yukarı-kayar.
- **Doz–yanıt (K4):** uygulanamaz; bias kuantille monoton-artar (şiddetli-kuyrukta daha-büyük-kaydırma).
- **Zaman seyri:** dönem-özgü spline (4 dönem) zaman-trendini İÇERİR → katsayı-kararlılığı dönem-içi-testli.
- **Etki büyüklüğü:** seviye-etkisi büyük (−5.3 pp), eğim-etkisi YOK (yön-korunur).
- **Dropout / kayıp veri:** BRFSS 2011 cep-telefonu/ağırlık-kırılımı dönem-kuklasıyla ele alınır (Appendix); yanıt-oranı-düşüşü limitasyon.
- **Yalnızca figürden okunabilen:** Fig 1 eyalet-haritaları zaman-serisi (düzeltilmiş-yükselişin eyalet-genelliği).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Kuantil-düzeltme NHANES-dağılımını reprodükle ediyor (P>0.05) + 2016-yı yüksek-doğrulukla öngörüyor + düzeltmesiz-seri AYNI-trendi veriyor (yalnızca −5.3 pp aşağıda) → "eğim-için öz-bildirim YETER, seviye-için düzeltme GEREK" ayrışması.
- **Ne göstermiyor:** 1990-öncesini GÖSTERMİYOR (BRFSS-öncesi projeksiyon geriye-dönük model-ekstrapolasyonu; 1980–88'de NHANES-çift-ölçüm yok).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** dağılım-eşleştirme + trend-paralelliği; projeksiyon nedensel-mekanizma taşımaz.
- **Ters nedensellik kontrolü (K7):** uygulanamaz (sürveyans-projeksiyonu) / kısmi-ayrıştırıcı: dönem-özgü-spline yıl-etkisini soğurur → bias-zaman-karışması testli.

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "2030'da ~2'de-1 obezite (%48.9), ~4'te-1 severe (%24.2); hiçbir-eyalet <%35-değil; severe kadınlarda-en-sık-kategori-olacak."
- **Veriyle uyumlu mu:** evet (validasyon-kapsama %94.6) / projeksiyon-varsayımı (trend-devamı) Fig-değil-model · **Fark nerede:** 2030-sayıları model-ekstrapolasyonu; 1990–2016-gözlenen-trend Fig-kanıtı, 2017–30 projeksiyonu değil.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik:** NHANES ulusal-dağılımı eyaletlere taşınır (eyalet-özgü-bias varsayımı); BRFSS 2011-kırılımı; 1990–92 BRFSS-öncesi geriye-projeksiyon.
- **İstatistik:** multinomial + ST-GPR + ensemble; alt-grup-küçük-n'de mutlak-hata-büyür (kapsama %92.5).
- **Finansman (K11):** beyan-kontrolü tam-metin borç değil (hükmü değiştirmez).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar VAR — IHME-GBD JAMA-2026 (DeCleene vd.) BRFSS+Gallup+NHANES 1990–2022 bias-düzeltmeli Eyalet-serileri aynı-yönlü (web-kaynağı; Fig-borcu bu dosyada iddia-üretmez).

### BAĞLANTILAR
- **Desteklediği iddia:** YETER-tezi ayak-3 (düzeltme-validasyonu + eğim-korunumu).
- **Zayıflattığı iddia:** "Düzeltmesiz-trend yön-olarak-bile-güvenilmez" iddiası.
- **Madencilikten çıkan:** Ezzati 2006 (PMID 16672759); Ward-bias-correction GitHub; DeCleene JAMA 2026 (PMID web-kaydı).
- **Veri açığı:** 1980–88 ölçülen-dağılım (NHANES-I/II-Hispanik-eksik + eyalet-yok) → mutlak-seviye-köprüsü eksik.

---

## 6. SINIR-KAYDI S4: Flegal vd. 2019 (PMID 31544344)

### KÜNYE
- **Başlık:** Comparisons of Self-Reported and Measured Height and Weight, BMI, and Obesity Prevalence from National Surveys: 1999–2016.
- **Yazarlar / yıl / dergi:** Flegal KM, Ogden CL, Fryar C, Afful J, Klein R, Huang DT / 2019 / Obesity (Silver Spring) 27(10):1711–1719.
- **DOI / PMID:** 10.1002/oby.22591 / **PMID 31544344** · PMCID PMC7289317.
- **Tam metne erişildi mi:** evet (PMC OA + Fig 1–6 + Tablo 1/2 okundu).
- **Supplement okundu mu:** evet-kısmi (Supp-Tablo S3–S7 + Fig-kaynakları tarandı; S8 örnek-hesap; ham-Supp-PDF NIHMS1590171 indirildi).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-K5a aleyhte taramacısı.

### SINIFLANDIRMA
- **D kodu:** D0 (üç-anket tanımlayıcı-karşılaştırma).
- **E kodu:** E0 · **Gerekçe:** kimyasal doz yok; metrik = anket-arası + içi öz/ölçülen-fark.
- **İlgili katman(lar):** L-dışı (VA-01).
- **İlgili hipotez kartı:** T289-VA01.
- **Rakip model bağlantısı:** M-OBS'ye ÇİFT-YÖNLÜ (trend-paralelliği lehine + seviye/anket-ikamesi aleyhine).

### TASARIM
- **Model sistemi:** Aynı-hedef-nüfus üç-anket (NHANES ölçülen+öz + NHIS-yüz-yüze + BRFSS-telefon), 1999–2016, 20+ y, gebe-dışı.
- **n:** NHANES **43 320** + NHIS **510 620** + BRFSS **6 200 791** (Supp-Tablo S1 yıllara-göre).
- **Süre:** 1999–2016 (NHANES 2-yıllık-orta-nokta; NHIS/BRFSS yıllık).
- **Maruziyet / müdahale:** yok (anket-modu + soru-ifadesi + düzenleme-farkları doğal-varyasyon; Supp-Tablo S2).
- **Kontrol:** NHANES-ölçülen referans.
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım:** boy/kilo/BMI/obezite-prevalansı anket-arası-paralelliği (Fig 1–6) + NHANES-içi farkın zaman-trendi (Supp S7).
- **Ölçüm yöntemi:** öz-bildirim → BMI → ≥30; yaş-standardize (2000-standart, 20–39/40–59/60+); SAS/SUDAAN survey-ağırlıklı.
- **Kayıt no ve protokol uyumu:** yok; K9 — Fig + Supp-tabloları aynı-analiz, kayma yok.

### VERİ

| Sonlanım | NHANES-ölçülen | NHANES-öz | NHIS-öz | BRFSS-öz | Kaynak |
|---|---|---|---|---|---|
| Boy (Fig 1): öz > ölçülen | referans | +öz-aşımı her-yıl (E+1.36 cm / K+0.87 cm ort) | NHANES-öz'e +0.1E/+0.1K cm | NHANES-öz'e +0.4E/+0.3K cm | Fig 1 + metin |
| Kilo K (Fig 2): öz < ölçülen | referans | −1.37 kg ort (K) | NHANES-öz'den **−2.8 kg** | NHANES-öz'den **−1.9 kg** | Fig 2 + metin |
| Kilo E (Fig 2) | referans | −0.08 kg ort | NHANES-öz'den **−1.4 kg** | NHANES-öz'den **−0.3 kg** | Fig 2 + metin |
| BMI-ort E (Fig 3) | referans (yüksek) | −Δ | NHANES-öz'den **−0.2** | NHANES-öz'den **−0.2** | Fig 3 |
| BMI-ort K (Fig 4) | referans | −Δ | NHANES-öz'den **−0.7** | NHANES-öz'den **−0.8** | Fig 4 |
| Obezite E (Fig 5, yaş-std) | referans (yüksek) | −3.11 pp | NHANES-öz'den **−2.0 pp** | NHANES-öz'den **−2.7 pp** | Fig 5 + metin |
| Obezite K (Fig 6, yaş-std) | referans | −4.2 pp | NHANES-öz'den **−4.9 pp** | NHANES-öz'den **−5.7 pp** | Fig 6 + metin |
| Dağılım-sıkışması (Tablo 1, IQR BMI) | E 6.8 / K 9.3 | E 6.4 / K 8.7 | E 6.1 / K 7.9 | E 5.9 / K 7.6 | Tablo 1 |
| Erkek/Kadın-obezite-oranı (Tablo 2, ortalama) | **0.91** (E<K) | **0.93** | **1.03** (E>K) | **1.04** (E>K) | Tablo 2 |
| NHANES-içi farkın zaman-trendi (Supp S7) | — | kilo-E'de boy/kilo/BMI'de **cycle anlamlı** AMA **obezite-farkında cycle ANLAMLI-DEĞİL (E+K)** | — | — | Supp-Tablo S7 + metin |

- **Dağılım ölçüsü:** Fig-CI bantları + Tablo 1 persentiller (5/10/25/50/75/90/95) + IQR.
- **Baz değer (K8):** 1999-baz Fig 1–6 eğrileri (paralel-yükselen; seviye-farkı sabit-bant).
- **Doz–yanıt (K4):** uygulanamaz.
- **Zaman seyri:** Fig 1–6'da 1999–2016-boyunca bant-genişliği korunur (gözsel-paralellik); Supp-S7'de obezite-farkı-trendi NS → bant-genişliği-istatistiksel-sabit.
- **Etki büyüklüğü:** seviye-etkisi büyük (K'da ~10 pp ölçülen-vs-BRFSS-öz); eğim-etkisi YOK (Supp-S7 NS).
- **Dropout / kayıp veri:** anket-yanıt-oranları NHANES-%59/61 → NHIS-%54.3 → BRFSS-kara/cep-%48/46 (yöntem-farkı; ağırlıklandırma-kısmi).
- **Yalnızca figürden okunabilen:** Fig 5/6 bant-paralelliği + Tablo 2 oran-tersinmesi (NHANES E<K vs NHIS/BRFSS E>K her-döngüde).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Üç-öz-seri de ölçülenden AŞAĞIDA ama PARALEL-yükseliyor; NHANES-içi öz-vs-ölçülen obezite-farkı zamana-göre-değişmiyor (Supp-S7 cycle NS) → A1-sabitliğini 2016'ya-uzatır + A2/A3-eğim-korunumunu destekler. YETER-tezinin en-geniş-n'li dayanağı.
- **Ne göstermiyor:** Anketler-arası İKAMEYİ GÖSTERMİYOR: NHIS/BRFSS-özü NHANES-özünden sistematik-düşük (özellikle-K) + erkek/kadın-sıralaması TERS (0.91/0.93 vs 1.03/1.04) + dağılım-sıkışması Tablo 1'de en-derin BRFSS'te → NHANES-özden-türetilmiş-düzeltme BRFSS/NHIS'e TAM-taşınamaz (yazarlar: "may not be completely accurate" + "difficult to correct using prediction equations").
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** paralel-trend + sabit-fark; anket-modu-nedenselliği kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir-kısmi: boy-aşımı zamanla-ARTIYOR (E+K) + erkekte kilo-eksiltmesi BMI≥30'da-artıyor AMA obezite-farkına YANSIMIYOR (Supp-S7 NS) → bileşen-hatalar birbirini-götürüyor; net-obezite-trendi ters-yönden-etkilenmiyor.

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "Öz-bildirimler üç-ankette özdeş-DEĞİL (özellikle-kadın); raporlama-karmaşık; NHANES-düzeltmesi BRFSS/NHIS'e tam-taşınamaz."
- **Veriyle uyumlu mu:** evet (Fig 1–6 + Tablo 1/2 + Supp-S7 üçü-birlikte) · **Fark nerede:** yazarlar eğim-paralelliğini "sonuç" diye-vurgulamaz (bizim-çıkarım); seviye-uyarısını öne-çıkarır.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik:** NHIS-özdeğerler %1.5-kuyruk-gizliliğiyle sansürlü (<59"/≥76" vb.); BRFSS-ekstrem-dışlama eşikleri 2011'de-değişti; NHANES-ölçüleceğini-bilme-daha-doğru-yanı; soru-ifadesi/mode-farkları (Supp-S2).
- **İstatistik:** anketler-arası formal-test YOK (yazarlar test-etmedi); karşılaştırma gözsel + NHANES-içi-modelle-sınırlı.
- **Finansman (K11):** NCHS/CDC-yazarları; resmi-görüş-değildir notu; çıkar-beyanı-yok.
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar KISMEN — Yun 2006 demografik-alt-grup-farkları + Li 2015 benzer-öz-prevalans AMA ölçülen-kıyası-yok → bu-kayıt en-kapsamlı-üçlü-kıyas.

### BAĞLANTILAR
- **Desteklediği iddia:** YETER-tezi eğim-ayağı (Supp-S7 sabit-fark).
- **Zayıflattığı iddia:** YETER-tezi seviye/ikame-ayağı (Tablo 2-tersine-dönme + anket-arası-fark) → pencere-kapatmaya YETMEZ-hükmünün ana-dayanağı.
- **Madencilikten çıkan:** Ezzati 2006 (PMID 16672759); Li 2015 (PMID 25261951-dışı); Stommel-Schoenborn 2009 (PMID 19922675).
- **Veri açığı:** 1980–88 üç-ankette-de öz+ölçülen-çifti YOK (BRFSS-ulusal-1993-öncesi-yok; NHANES-III-öncesi-sürekli-yok).

---

## 7. PENCERE-KAPATMA HÜKMÜ (T289-VA01'e)

**Hüküm: KAPATMAZ.**

**Neden (üç-madde, Fig-bağlı):**

1. **Eğim korunur, seviye korunmaz.** En-güçlü-YETER-kanıtı bile (A1: 0.53-birim-sabit; A2: ham-%74 vs ayarlı-%68-paralel; A3: düzeltmesiz-−5.3 pp-ama-aynı-yön; S4-Supp-S7: obezite-farkında-cycle-NS) yalnızca *göreli-trendin* şişmediğini kurar. Mutlak-seviye her-seride 2.0–11.0 pp-aşağıdadır (S4: E-2.0/−2.7, K-4.9/−5.7; web-çapraz: NHANES-ölçülen − BRFSS-öz **7.2–11.0 pp** 2011–2023). VA-01 kayıp-penceresi (1980–88 ulusal-obezite-düzeyi) bir *seviye*-sorusu olduğundan eğim-paralelliği pencereyi kapatmaz.
2. **Anketler-arası ikame geçersiz.** S4-Tablo 2 erkek/kadın-oranı NHANES'te 0.91/0.93 iken NHIS/BRFSS'te 1.03/1.04 (her-döngüde-ters); NHIS/BRFSS-özü NHANES-özünden-düşük (K-kilo −2.8/−1.9 kg). Yazar-hükmüyle: NHANES-özden-türetilmiş-düzeltme BRFSS/NHIS'e "tam-doğru-olmayabilir". 1980–88'de NHANES-çift-ölçümü + ulusal-BRFSS-yok → düzeltme-köprüsünün iki-ayağı-da-pencerede-yok.
3. **Kararlılık-penceresi pencereyi-kapsamaz.** A1-sabitliği 1999–2008, S4-sabitliği 1999–2016 ile sınırlı; 1980'lere-geriye-projeksiyon varsayımı Fig-değil-ekstrapolasyon (A3-1990–92 + A2-1986–93-erken-eyalet-kapsama-eksik). Gorber-Tremblay-atfı (A2-metni) bile ABD-dışı-artan-bias-örneği verir → dönem/mode-bağımlılığı dışlanamaz.

**Adversarial-dürüstlük notu:** YETER-tezi eğim-iddiasında KAZANIR (öz-bildirim-artışları gerçek-artışı-yansıtır; şişme-yönünde-kanıt-yok; 4-kayıtta-da-trend-NS-dışı-sabitlik). Pencere-iddiasında KAYBEDER (seviye + 1980–88-kapsama-yok). Bu ayrım T289 lehte-dalgayla karıştırılmamalı: lehte-dalga "ölçülen-seri-var" der, bu-dalga "öz-bildirim-bile-eğimde-yeter" der; ikisi-de VA-01-seviyesini kapatmaz → pencere **self-report-tavanında** kalır.

**Bulunamayan (yok-bulgusu):** `TITLE_ABS` üçlü-kesişiminde 1980–88'e ait NHANES-çift-ölçümlü (öz+ölçülen) ulusal-kalibrasyon-tablosu YOK (40-hit-içinde-sıfır); BRFSS-ulusal-öncesi (1984–92-kısmi-eyalet) + NHIS-soru/mode-kırılımlarıyla pencereye taşınabilir Fig-düzeyinde sürekli-düzeltme-katsayısı YOK.

---

## 8. ARAMA-SAĞLIK + SUPPLEMENT NOTU

- Europe PMC REST 40-hit + web-20 sonuçtan 4-kayıt seçildi (seçim-oranı 4/40); geri-kalan doz-dışı/derleme/eyalet-yorumu/COVID/kılavuz-uyumu.
- Supplement kontrolü: A1 `hasSuppl:N` (metin-duyarlılık-yeterli); A2 `hasSuppl:N` (spline-metinde); A3 `hasSuppl:Y` (Appendix §2/§4/§6 + GitHub-kodu okundu — P>0.05 + −5.3 pp-sayıları supplementten); S4 `hasSuppl:Y` (NIHMS1590171-Supp S3–S8 okundu — S7-cycle-NS-hükmü supplementten).
- Fig-asla-abstract: yukarıdaki TÜM sayılar Tablo/Fig/Appendix-sonuç-metninden; abstract-cümlesi yalnızca §-YAZAR-İDDİASI'nda tutulur.
- Yedek-null (ilk-4-dışı, Fig-borcu, iddia-üretmez): Ezzati vd. 2006 JRSM PMID 16672759 (düzeltmeli-ulusal/eyalet-trendleri); Yun vd. 2006 PMID 16231026 (BRFSS-NHANES-demografik-fark); Stommel & Osier 2012 PMID 22546777 (obezde-iyileşme-tartışması).
