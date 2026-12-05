# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Dopamine D2 receptors in addiction-like reward dysfunction and compulsive eating in obese rats.
- **Yazarlar / yıl / dergi:** Johnson PM, Kenny PJ / 2010 / Nat Neurosci 13(5):635–641.
- **DOI / PMID:** 10.1038/nn.2519 / **PMID 20348917** · PMCID PMC2947358 (açık erişim; düzeltme: Nat Neurosci 2010;13(8):1033).
- **Tam metne erişildi mi:** evet (PMC tam-metin + Fig 1–7 okundu; 2026-11-04 doğrulandı).
- **Supplement okundu mu:** evet (Suppl Fig 1–13; Europe PMC `hasSuppl:Y` — yanıt-latansı, kalori-kaynağı, lezyon-histolojisi, lentiviral-validasyon, koşullanma-kontrolleri).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5-aleyhte ajanı.
- **Europe PMC doğrulama:** `search?query=EXT_ID:20348917&format=json&resultType=core` → hitCount 1, PMID/DOI/PMCID birebir (atıf sayısı 1037). Sorgu bağlamı: `TITLE_ABS:("food reward" OR dopamine OR "neural response") AND TITLE_ABS:(obesity) AND TITLE_ABS:(predisposition OR reverse OR bidirectional OR Mendelian)` (2026-11-04 damgası, hitCount 60); bu makale sorgunun dopamine/obesity ekseninde deneysel ters-ok (diyet → D2R-downregülasyon → ödül-körelmesi) kuran en güçlü kayıttır.

## SINIFLANDIRMA
- **D kodu:** D6 (in vivo sıçan; kafeterya-diyeti vs chow kontrol — eşleştirilmiş sentetik diyet YOK, §3.3'e göre kusurlu-kontrol; yalnızca-erkek; termonötralite belirtilmemiş).
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = ad-lib kafeterya-diyeti (insan abur-cuburuna analog: sosis, pastırma, cheesecake vb., 18–23 sa/gün erişim) ; insanda ölçülen aralık = obezojenik Batı-diyeti örüntüsü ; oran ≈ 1 kat (aşırı-doz değil, erişim-süresi manipülasyonu).
- **İlgili katman(lar):** L3 (ödül ve davranış: striatal D2R, BSR ödül-eşiği, kompulsif-yeme) + L1 (kalori-alımı/kilo).
- **İlgili hipotez kartı/kartları:** Food-reward ileri-ok hipotezi (kart yok — aleyhte veri; en yakın: H31).
- **Rakip model bağlantısı:** M-EBM lehine dolaylı (kolay-erişim + aşırı-alım önce, D2R/ödül-bozulması sonra).

## TASARIM
- **Model sistemi:** erkek Wistar sıçan (300–350 g; tek-cinsiyet).
- **n:** BSR kohortu: chow-only 9 / kısıtlı-erişim (1 sa/gün) 11 / geniş-erişim (18–23 sa/gün) 11 ; D2R-blot kohortu ayrı (medyan-bölünmeli alt-gruplar; bkz. VERİ) ; **biyolojik replikat** yukarıdaki hayvan-sayıları / teknik replikat Western-blot tekrarları (ayrı sayılmadı).
- **Süre:** 40 gün diyet-erişimi + 14 gün yoksunluk (yalnızca-chow) takibi; lentiviral-kolda 14 gün erişim + 15 gün yoksunluk.
- **Maruziyet / müdahale:** (a) kafeterya-diyeti erişim-süresi (0 / 1 / 18–23 sa/gün, tüm gruplarda ad-lib standart-chow mevcut); (b) lentiviral shRNA ile striatal D2R-knockdown (Lenti-D2Rsh) vs boş-vektör (Lenti-Control), 14-gün erişim penceresinde.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** chow-only (eşleşmemiş); lentiviral-kolda boş-vektör; kompulsif-testte şoksuz-CS (nötr-ipucu) kontrolü.
- **Randomizasyon:** gruplar bazal kilo + BSR-eşiğinde eşitlenerek ayrıldı (prosedür belirtilmiş) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş).
- **Birincil sonlanım (önceden belirlenmiş):** BSR (beyin-stimülasyon-ödülü) eşik-değişimi + striatal D2R (70 kDa membran-izoformu) düzeyi + şok-eşli-CS altında lezzetli-gıda tüketimi (kompulsiyon).
- **Ölçüm yöntemi:** lateral-hipotalamik BSR akım-eşiği (%-değişim); Western-blot densitometrisi (β-aktin normalizasyonlu, D2R 70 kDa); 30-dk operant lezzetli-gıda alımı (kcal).
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 — hayvan-deneyi; IACUC onayı belirtilmiş).

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — HAYIR (chow; kusurlu-kontrol işareti)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — kısmen (kafeterya-karışımı; tek-yağ değil)
- [ ] Sükroz/nişasta eşlenmiş — hayır
- [ ] Termonötralite belirtilmiş (___ °C) — hayır
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — evet (12 sa, ışık-açık 22:00'de; ters-döngü)
- [ ] Barındırma (tekli/çoklu) belirtilmiş — evet (tekli)
- [ ] Her iki cinsiyet — HAYIR (yalnızca erkek)

Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Kilo-alımı, 40 gün (chow / kısıtlı / geniş) | chow (n=9) bazal | geniş-erişim (n=11) belirgin yüksek; kısıtlı (n=11) chow'dan farksız | — | — | Erişim × Gün: F(39,702)=7.9, p<0.0001 | **Fig 1a** |
| BSR ödül-eşiği %-değişimi, 40 gün | chow stabil (eşik oynamıyor) | geniş-erişimde progresif YÜKSELME (ödül-körelmesi) | — | — | Erişim × Zaman: F(78,1092)=1.7, p<0.0005 | **Fig 1b** |
| Yanıt-latansı (performans-kontrolü) | — | gruplar-arası fark YOK | — | — | ns | Suppl Fig 1 |
| Günlük toplam kalori (40-gün) | chow ≈ kısıtlı (kısıtlı ~%66'sını 1-saatte alıyor, binge-paterni) | geniş-erişim ≈ DİĞERLERİNİN ~2 KATI; kalorinin ~%95'i kafeteryadan | — | ~+%100 | Erişim: F(1,324)=100.6, p<0.0001; Erişim × Zaman: F(18,324)=4.6, p<0.0001 | **Fig 2a,d** |
| Yoksunlukta (14 gün yalnızca-chow) BSR-eşiği | chow bazal | geniş-erişimde YÜKSEK KALMAYA devam (≥2 hafta kalıcı) | — | — | Erişim: F(2,112)=3.7, p<0.05 | **Fig 3a** |
| Striatal D2R (70 kDa membran-izoformu) | chow-only-hafif (referans) | geniş-erişimde DOWNREGÜLE (hafif/ağır medyan-bölünmesinde kilo ile ters-ilişki) | — | — | Erişim ana-etkisi: F(2,6)=5.2, p<0.05 | **Fig 4b,c** (+ Suppl Fig 12 tam-blot) |
| Lenti-D2Rsh + 14-gün geniş-erişimde BSR-eşiği | Lenti-Control + geniş-erişim: 14 günde STABİL | Lenti-D2Rsh + geniş-erişim: eşik HEMEN yükselmeye başlıyor | — | — | Virüs: F(1,156)=5.9, p<0.05; Virüs × Zaman: F(13,156)=2.2, p<0.05 | **Fig 6a** |
| Lenti-D2Rsh + yalnızca-chow'da BSR-eşiği | — | STABİL, kontrolle aynı (D2R-azalması tek-başına EŞİĞİ BOZMUYOR) | — | — | fark yok | **Fig 6b** |
| Lenti-kollarında kalori-alımı + kilo-alımı (14 gün) | — | Lenti-D2Rsh ≈ Lenti-Control (virüsün alım/kilo ETKİSİ YOK; yalnızca erişim-etkisi) | — | — | Alım-Erişim: F(2,28)=135.6, p<0.0001; Kilo-Erişim: F(2,28)=96.4, p<0.001 (virüs-ana-etkisi yok) | **Fig 6c,d** |
| Şok-eşli-CS altında lezzetli-gıda alımı (kompulsiyon-testi) | chow + kısıtlı: CS alımı BASKILIYOR (duyarlı) | geniş-erişim: CS ETKİSİZ (baskılanamaz alım) | — | — | Erişim × İpucu: F(2,21)=4.7, p<0.05 | **Fig 7b** |
| Lenti-kohortunda CS-baskılanması | Lenti-Control (chow veya 14-gün geniş): CS baskılıyor | Lenti-D2Rsh + 14-gün geniş: CS ETKİSİZ (kompulsif); Lenti-D2Rsh + chow: CS baskılıyor (normal) | — | — | İpucu: F(1,26)=29.7, p<0.0001 | **Fig 7c** (+ chow-kontrolü Fig 7d: tüm kollarda CS chow-alımını baskılıyor — koşullanma-bozukluğu dışlandı) |

- **Dağılım ölçüsü:** SEM (tüm paneller ort ± SEM).
- **Baz değer (baseline) ve mutlak ölçek (K8):** BSR-eşikleri 10–14 gün stabilizasyon sonrası bazal (%-değişim olarak); 40-günlük toplam alım ~100 kcal/gün bandı (30-dk bazal oturumlarda ~40–50 kcal).
- **Doz–yanıt (K4):** 3 erişim-seviyesi (0/1/18–23 sa) — monotonik: yalnızca geniş-erişimde eşik-yükselmesi + kilo + D2R-düşüşü (eşik-davranış, gradyan değil).
- **Zaman seyri:** eşik-yükselmesi 40 gün boyunca PROGRESİF kötüleşti; yoksunlukta ≥14 gün kalıcı (kokain-yoksunluğunun ~48 saatine kıyasla uzun).
- **Etki büyüklüğü (standardize):** ham-etki büyük (kalori ~2 kat; BSR-eşiği kronik-yüksek); standartlaştırılmış d metinde yok.
- **Dropout / kayıp veri:** — (belirtilmemiş).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 4a medyan-bölünme şeması (hafif/ağır alt-grupları); Fig 5 lentiviral-validasyon (GFP/NeuN/GFAP immünohistokimya + densitometri p<0.05); elektrot-yerleşim histolojisi Fig 3d (eşik-artışı ≥%20 olanların ~500 µm fornix-dorsolaterali).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Lezzetli-gıda AŞIRI-erişimi ve kilo-alımı ÖNCE geliyor; striatal-D2R downregülasyonu ve ödül-eşiği yükselmesi SONRA ve progresif gelişiyor. D2R-azalması tek-başına eşiği bozmuyor (Fig 6b) ama diyetle BİRLİKTE körelmeyi hızlandırıyor (Fig 6a) ve kompulsiyonu erken-çıkarıyor (Fig 7c). Yani D2R-kaybı İLERİ-okun sürücüsü değil, diyet-maruziyetinin SONUCU + izin-verici-yükselticisidir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** D2R-knockdown'un kilo ALDIRDIĞINI göstermiyor (Fig 6c,d: virüs-etkisi yok) — "D2R-azalması obezite yapar" okuması YANLIŞ; bu veri yalnızca ödül-eşiği + kompulsiyon-fenotipini hızlandırır. İnsan TaqIA-A1 ilişkisi bu makalede ölçülmedi (atfîdir).
- **Nedensellik etiketi (K6):** KATKILI (ters yönde: aşırı-lezzetli-diyet → D2R-downregülasyon + ödül-körelmesi + kompulsif-yeme) · **Gerekçe:** erişim-süresi manipülasyonu + zaman-sırası + doz-eşiği (kısıtlı-erişimde binge VAR ama eşik-bozulması YOK) + lentiviral-hızlandırma; D2R-knockdown tek-başına İZİN-VERİCİ (diyet olmadan etkisiz).
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; **ayrıştırıcı veri VAR — bu kaydın merkezi (üçlü):** (1) D2R-düşüşü kilo-artışından SONRA ortaya çıkıyor ve kilo ile ters-ilişkili (Fig 4); (2) kısıtlı-erişim sıçanları binge-yiyor ama eşik-bozulması ve D2R-düşüşü GÖSTERMİYOR — yani körelmeyi açıklayan alım-paterni değil, kronik-aşırı-erişim + kilo; (3) D2R-knockdown chow-koşulunda eşiği BOZMUYOR — D2R-azalması ödül-körelmesinin önsel-nedeni olsaydı chow'da da eşik yükselirdi. Üçü birlikte ileri-oku ("önsel D2R-azlığı → obezite") dışlar, ters-oku kurar.
- **İnsana çeviri mesafesi:** sıçan → insan (E1-diyet-analoğu ama tür-mesafesi var); yalnızca-erkek; chow-kontrol kusuru (§3.3); dorsolateral-striatum hedefli knockdown (hedef-dışı bölge-genellemesi sınırlı — yazarların kendi notu); BSR-eşiği insan "ödül"ünün proksisi, özdeşi değil.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Lezzetli-gıda aşırı-tüketimi, beyin-ödül-devrelerinde bağımlılık-benzeri nöroadaptif yanıtları TETİKLER ve kompulsif-yemeyi SÜRÜKLER; obezite ve ilaç-bağımlılığı ortak hedonik mekanizmayı paylaşabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "sürükler" fiili Fig 6c,d ile sınırlanır — D2R-knockdown ödül-eşiğini ve kompulsiyonu hızlandırdı ama 14-günde kalori/kilo FARKI YARATMADI; kilo-sürükleme bu deneyde gösterilmedi, çıkarımsal. "Ortak mekanizma" benzetmesi (kokain-eroin paraleli) yorumdur, bu makalede test edilmedi.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** chow-kontrol eşleşmemiş (mikronutrient/fitokimyasal konfounder; D6); yalnızca-erkek Wistar; termonötralite belirtilmemiş; D2R-blot kohortu küçük (F(2,6) hata-sd=6 — hücre-başına n dar; Suppl Fig 12 ile birlikte okunmalı); knockdown dorsolateral-ağırlıklı (hedefleme-teknik-kısıtı).
- **İstatistik sorunları:** çok-sayıda ANOVA (Fig 1–7 + suppl) — çoklu-karşılaştırma düzeltmesi metinde belirtilmemiş; post-hoc testler isimlendirilmemiş ("post-hoc test" genel); blot-kohortu güçsüz ama etki-boyutu büyük.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIDA R01 DA025983 (kamu).
- **Tekrarlanabilirlik (K10):** kokain/eroin-BSR paraleli bağımsız laboratuvarlardan (atfî); D2R-knockdown-hızlandırma bu makaleye özgü — bağımsız tekrar borç.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — K5 aleyhte kaydı; ledger'a yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** food-reward ileri-ok hipotezi (özellikle "önsel striatal-D2R-azlığı obezitenin nedeni" sürümü); ödül-körelmesinin salt-genetik/kalıtsal olduğu iddiası (TaqIA-A1 determinizmi).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Stice 2010 J Neurosci (insan prospektif geri-ok; BU TURUN 1. kaydı); Steele vd. 2010 Obes Surg (insan cerrahi-tersine-çevirme; Fig-teyidi BORÇ); Bello 2002 / Colantuoni 2001 (sükroz-D2R erken-kanıtları; bu makalenin atıf-zinciri).
- **Açtığı veri açığı:** dişilerde + eşleştirilmiş-sentetik-diyet kontrollü tekrar; D2R-knockdown'un uzun-dönemde (>14 gün) kilo-farkı yaratıp-yaratmadığı; ventral (NAc) hedefli knockdown'da chow-koşulu eşiği.
