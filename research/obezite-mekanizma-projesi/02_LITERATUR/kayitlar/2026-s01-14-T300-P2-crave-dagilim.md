# ÇALIŞMA KAYDI — CRAVE 2026 dağılım yeniden-madenciliği (VA-196 turu, T300-P2)

> Tur-300 P2 (VA-196) tek-kâğıt YENİDEN-MADENCİLİK kaydı · kapsam: SADECE dağılım-hücreleri (bireysel SD/range/waterfall + baz↔Δ ilişkisi) · grup-ortalama cümleler T281 kaydına referansla tekrarlanmaz: `02_LITERATUR/kayitlar/2024-crave-makro-paralel.md` · şablon: `99_SABLONLAR/calisma-kaydi.md` · kural: figürler + supplementler, asla abstract; wanting ile intake ayrı tutulur; bulunamayan sayıda borç AYNEN korunur, sayı uydurulmaz.

---

## KÜNYE

- **Başlık:** Changes in food cravings, dietary quality, body composition, and dietary intake during GLP-1 receptor agonist therapy: The CRAVE study
- **Yazarlar / yıl / dergi:** Babazadeh D, Therrien S, Fitch AK, Steinberg FM / 2026 / Obesity Pillars 19:100292
- **DOI / PMID:** DOI 10.1016/j.obpill.2026.100292 / PMID 42440974 / PMCID PMC13334816 / NCT06467604
- **Tam metne erişildi mi:** evet (PMCID PMC13334816 açık erişim tam metin + Fig 1–4 başlık/açıklama + §3.2–§3.3 metni okundu, 2026-11-03; dergi sayfası DOI üzerinden doğrulandı)
- **Supplement okundu mu:** kısmen — ana metinde özetlenen supplement atıfları okundu (Suppl Tablo 3–4, Suppl Fig 1–2'ye yapılan metin göndermeleri); mmc1.docx doğrudan indirilemedi (PMC `bin/mmc1.docx` POW-challenge HTML döndürdü, 1817 bayt; `curl` ile aynı sonuç → T281'deki "sunucu HTML hata sayfası" notu bu turda da doğrulandı) → supplement-detay borcu VA'ya kalır
- **Kayıt tarihi / kaydeden:** 2026-11-03 / Tur-300 P2 (VA-196, S01.14 dağılım yeniden-madenciliği; T281 kaydının Fig-borcu kapatması)

## SINIFLANDIRMA

- **D kodu:** D3z (tavan — T281 kaydından devir; bu kayıtta yeniden derecelendirme yapılmadı). **Gerekçe:** T281 kaydı §SINIFLANDIRMA'ya bakınız (tek kollu pre-post + öz-bildirim alım tavanı).
- **E kodu:** E1 (T281 kaydından devir). **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat → bu dağıtım-odağı kayıtta yeniden hesaplanmadı, T281'e referans verilir
- **İlgili katman(lar):** L3 (ödül/davranış: FCI-III wanting dağılımı — bu kaydın odağı), L1 (organizma-düzeyi alım dağılımı — borç olarak işlenir)
- **İlgili hipotez kartı/kartları:** S01.14 Ö1 (bireysel makro-kayma SD'si), Ö2 (wanting–intake bireysel eşleşme), Ö4 (sıkı unimodal null)
- **Rakip model bağlantısı:** M-OBS (bu kayıtta nedensellik hükmü verilmez; T281'e referans)

## TASARIM

- **Model sistemi:** T281 kaydına referans (obeziteli yetişkin, 18–70 yaş, başlangıç kohortu %88.4 kadın) — bu kayıtta tekrarlanmaz
- **n:** toplam 43 ; **analitik dağılım-n:** Fig 2 (FCI-III baz↔Δ saçılımı) n=28 ; Fig 3 (HEI baz↔bitiş saçılımı) n=28 ; Suppl Fig 1 (madde-düzeyi craving heterojenliği) n=28 (ana-metindeki atıftan); makro-%E bireysel-Δ n=— (raporlanmadı) ; **biyolojik replikat** — / teknik replikat —
- **Süre:** 24 hafta; ölçümler başlangıç, ara-nokta (8–12 hafta), 24-hafta bitişi (ara-nokta sayısalları bu kayıtta aranmadı)
- **Maruziyet / müdahale:** T281'e referans (semaglutid/tirzepatid, klinik bakım; RDN müdahalesi yok)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** YOK (T281'e referans)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (T281'e referans; bu kayıtta yeniden çıkarım yok)
- **Birincil sonlanım (önceden belirlenmiş):** NCT06467604 birincil sonlanımı = gıda isteği değişimi (FCI); bu kayıt yalnızca dağılım-hücrelerini (baz↔Δ + madde-düzeyi heterojenlik + %E bireysel-Δ varlığı) denetler
- **Ölçüm yöntemi:** wanting = FCI-III anketi (frekans skoru); alım = 3-günlük yemek kaydı → NDSR; %E = NDSR-türevi kompozisyon (Suppl Tablo 4) — yöntem detayı T281'e referans
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması kontrolü) T281'e referans; bu kayıtta yeniden denetlenmedi

### Tasarım kontrol listesi

Hayvan çalışması değil — bu bölüm uygulanamaz.
Hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| FCI-III toplam baz↔Δ saçılımı (bireysel, n=28) | baz 58.6 (grup-ort; SD metinde yok) | bitiş 55.2 (grup-ort; SD metinde yok) | Δ −3.39 (grup-ort; Δ-SD metinde yok) | — | baz↔Δ Pearson r=−0.69, p<0.001 | §3.2 metin + Fig 2 (her nokta bir katılımcı, N=28; düz çizgi lineer regresyon + %95 GA bandı; negatif Δ = craving azalması) |
| FCI-III brownie maddesi (madde-düzeyi tek sayısal hücre) | 2.321 ± 1.442 | 1.607 ± 0.956 | −0.714 ± 1.675 | — | p=0.043 (nominal, düzeltmesiz) | §3.2 metin (Suppl Tablo 3'e atıf) |
| Madde-düzeyi craving heterojenliği (nitel, n≈28) | — | — | yön-tutarlılığı YOK ("no consistent directional pattern") | — | çoğu madde ns (Suppl Tablo 3) | §3.2 metin + Suppl Fig 1'e atıf + Discussion §4 ("individualized" notu) |
| Makro-%E bireysel-Δ dağılımı (SD/range/waterfall, CHO/protein/yağ %E-puan) | — | — | BİREYSEL-Δ RAPORLANMADI | — | — | §3.3 metin (Suppl Tablo 4) → **Fig-borcu AYNEN korunur** |
| Mutlak alım-Δ heterojenlik ipucu (dağılım yerine geçmez, %E DEĞİL) | — | — | enerji −255.26 ± 490.17 kcal/gün; CHO −24.61 ± 58.72 g/gün; yağ −11.26 ± 25.55 g/gün; protein −8.73 ± 26.44 g/gün | — | p=0.008 / 0.014 / 0.037 / 0.094 (ns) | §3.3 metin (SD > |ortalama| notu) |
| HEI-2020 baz↔bitiş saçılımı (bireysel, n=28) | baz 59.3 (grup-ort) | bitiş 55.4 (grup-ort) | Δ −3.88 (grup-ort) | — | p=0.070 (ns) | §3.3 metin + Fig 3 (kesikli çizgi kimlik-çizgisi y=x; çizgi-altı = diyet-kalite düşüşü; "çoğunluk çizgi altında" yalnızca görsel) |
| %E grup-ortalamaları (dağılım-hücresi DEĞİL — T281'e referans, tekrar-yorum yok) | CHO 37.7 ± 6.3; protein 23.4 ± 5.9; yağ 37.2 ± 5.4 | CHO 37.8 ± 6.2; protein 24.7 ± 5.1; yağ 37.0 ± 5.7 | +0.1 / +1.3 / −0.2 %E-puan | — | p=0.847 / 0.531 / 0.991 | §3.3 metin (Suppl Tablo 4) |

- **Dağılım ölçüsü:** SD ("mean (SD)" raporlar; SEM değil, çeviri gerekmez) ; Fig 2/Fig 3/Suppl Fig 1'de nokta-bulutu nitel dağılım, sayısal SD/range/waterfall verilmez
- **Baz değer (baseline) ve mutlak ölçek:** (K8) FCI-III baz 58.6 / bitiş 55.2 (SD'siz grup-ort); brownie baz 2.321 ± 1.442 / bitiş 1.607 ± 0.956; %E baz+bitiş ort ± SD mevcut (tabloda); mutlak alım baz ortalamaları METİNDE YOK (yalnızca Δ ± SD) → mutlak-baz açığı T281'den devir
- **Doz–yanıt (K4):** bu kayıtta aranmadı — T281'e referans (tek klinik maruziyet; ilaç-tipi alt-grup keşifsel)
- **Zaman seyri:** etki 24-hafta bitişinde görülür; ara-nokta sayısalları bu kayıtta aranmadı — T281'e referans
- **Etki büyüklüğü (standardize):** bu kayıtta yeniden hesaplanmadı — T281'e referans
- **Dropout / kayıp veri:** %34.9 (43→28); analysed complete-case — detay T281'e referans
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 = bireysel FCI-III baz-vs-değişim saçılımı (r=−0.69 yönü bu turun kapatılan hücresidir; tekil nokta değerleri metinde sayısal verilmediği için çıkarılmadı); Fig 3 = bireysel HEI-2020 baz-vs-bitiş kimlik-çizgisi saçılımı (n=28; sayısal nokta çıkarımı yapılmadı); Suppl Fig 1 = madde-düzeyi craving heterojenliği (ana-metindeki nitel özet dışında sayısal kapatma yapılamadı — mmc1.docx erişilemedi); Suppl Fig 2 = HEI ilaç-alt-grubu (bu dağılım-odağı kaydın kapsamı dışı, sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Dağılım hükmü (bu kaydın kilit cümlesi):** (a) **Fig 2 borcu KAPANDI (yön-hücresi):** baz-yükseklerde daha büyük düşüş yönü tam-metin §3.2 + Fig 2 başlığıyla doğrulandı (n=28, r=−0.69, p<0.001, regresyon + %95 GA; negatif Δ = azalma). Bireysel Δ-SD/range/waterfall sayısal verilmediği için Fig 2'nin varyans-şekli (unimodal null mu, kuyruklu mu) bu veriden ÇIKARILAMAZ. (b) **Suppl Fig 1 borcu AYNEN KORUNUR:** madde-düzeyi heterojenlik ana-metinde yalnızca nitel ("substantial inter-individual variability", "no consistent directional pattern", çoğu madde ns) doğrulanabildi; tek sayısal madde-hücresi brownie'dir (−0.714 ± 1.675, p=0.043 nominal); mmc1.docx indirilemediği için madde-SD/range/waterfall kapatılamadı, sayı uydurulmadı. (c) **Bireysel makro-%E Δ borcu AYNEN KORUNUR:** CHO/protein/yağ %E yalnızca iki zaman-noktası grup-ortalaması olarak verilir (p=0.847/0.531/0.991); bireysel %E-puan Δ dağılımı (SD/range/waterfall) makalede YOKTUR — mutlak alım-Δ SD'sinin büyük olması (örn. enerji SD 490 > |ortalama| 255) heterojenlik İPUCU'dur ama %E-dağılım yerine GEÇMEZ. Sonuç: T281 Ö1 ve Ö4 bu makaleyle NE doğrulanır NE çürütülür — **veri açığı** olarak işlenir (K12f).
- **Ne gösteriyor:** grup-ortalama cümleleri bu kayda yazılmaz — T281 kaydına referans (paralel/global azalış ORTALAMA düzeyde; wanting–intake grup-ayrışması ORTALAMA düzeyde). Bu kayıt yalnızca şunu ekler: wanting tarafında baz↔Δ negatif ilişkisi bireysel-düzeyde mevcuttur (r=−0.69), yani grup-ortalamanın "değişmedi" görünümü bireysel heterojenliği gizler.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) "r=−0.69 = tedavi-etkisi gradyanı" OKUNAMAZ — kontrolsüz pre-post'ta regresyon-ortalamaya + tavan-etkisi elenmedi; (ii) "%E sabit = her bireyde sabit" OKUNAMAZ — bireysel %E-Δ raporlanmadı; (iii) "brownie p=0.043 = seçici-tatlı etkisi" OKUNAMAZ — düzeltmesiz çoklu-testte tek nominal madde, yazarlar da "exploratory" işaretler; (iv) "Suppl Fig 1 heterojenliği = makro-kayma heterojenliği" OKUNAMAZ — biri craving-skoru, öteki alım-dağılımıdır.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** T281'den devir (kontrolsüz pre-post); bu dağıtım-odağı kayıt nedensellik yeniden-kurmaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil — T281'e referans.
- **İnsana çeviri mesafesi:** T281'e referans (gerçek-dünya RDN-desteksiz bakım; %88 kadın; küçük n; BIA-tahmini SMM/RMR dolaylı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** T281'e referans (grup-ortalama "paralel azalış", diyet-kalitesi/craving iyileşmedi, protein-SMM ilişkisi, mikrobesin düşüşü). Bu kayıtta yazar cümlesi yeniden taşınmaz; yalnızca dağılıma dair yazar notu eklenir: "changes in food cravings … are individualized rather than uniformly affecting specific food groups" (Discussion §4).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** T281 hükmüne ek yok; yazarlar da bireysel makro-dağılım iddiası kurmaz, craving-heterojenliğini "individualized" diye not eder — bu not Fig 2 + Suppl Fig 1 atıflarıyla uyumludur ama test edilmez.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** T281'e referans (kontrolsüz; n küçük; %34.9 yıpranma + BMI-ilişkili seçim yanlılığı; GI yan-etki yakalanmadı; BIA dolaylı). Bu kayda özgü ek: Fig 2/Fig 3/Suppl Fig 1 nokta-değerleri sayısal ekte değil → görselden sayı okuma yapılmadı (u least-squares-dijitleme yok).
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi yok (yazar beyanlı "descriptive"); brownie p=0.043 ve protein-SMM p=0.0498 sınırda/kırılgan (T281 notu devralındı); Fig 2 r=−0.69 baz↔Δ korelasyonu matematiksel-kuplaj (Δ baz içerdiği için) + regresyon-ortalamaya riski taşır — yazarlar düzeltme/ayrıştırma yapmaz.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** T281'e referans (A.K.F. danışma kurulları; USDA/UC Davis/Academy fonları).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar YOK (T281'den devir).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — ana-oturum Stage 3'te işlenir; bu kayda numara yazılmaz) → aday: grup-ortalama paralel-azalış (Ö4-null yönü ORTALAMA için) + wanting–intake grup-ayrışması (Ö2 yönünde zayıf) — grup-hükümler T281'den devir; bu kayıt yalnızca Fig 2 baz↔Δ yön-hücresini (r=−0.69) ekler
- **Bu çalışmanın zayıflattığı iddia(lar):** T281'e referans (seçici makro-kayma ORTALAMA iddiası zayıflar; bireysel-dağılım iddiası kurulamaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** T281 listesinden devir (faz-1 tirzepatid kontrollü-besleme [46]; Christensen 2024; protokol bildirisi Babazadeh 2024) — bu turda yeni kaynak taraması yapılmadı
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı Stage 3'te numaralanır) → VA adayı (T281'den devir, bu turda kapatılamayan borçlarla güncellendi): "GLP-1 RA altında bireysel makro-%E Δ dağılımı (SD/range/waterfall) + wanting–intake BİREYSEL eşleşmesi + Suppl Fig 1 madde-düzeyi sayısal heterojenlik (mmc1.docx erişilemedi)"

(End of file — T300-P2 dağılım yeniden-madenciliği; grup-ortalama cümleler T281 kaydına referansla dışarıda bırakıldı.)
