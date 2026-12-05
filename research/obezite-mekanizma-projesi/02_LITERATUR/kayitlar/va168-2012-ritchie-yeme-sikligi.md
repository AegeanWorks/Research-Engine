# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Less frequent eating predicts greater BMI and waist circumference in female adolescents.
- **Yazarlar / yıl / dergi:** Ritchie LD / 2012 / Am J Clin Nutr (95:290–296)
- **DOI / PMID:** 10.3945/ajcn.111.016881 / PMID: 22218154 (PMCID: PMC3260064; Europe PMC ile doğrulandı, 2026-11-04; hasSuppl N, hasPDF Y, inPMC Y)
- **Tam metne erişildi mi:** evet (PMC3260064 açık erişim; Methods + Table 1–3 + Fig 1 + Discussion okundu; abstracttan sayı alınmadı)
- **Supplement okundu mu:** hayır (Europe PMC hasSuppl N; ek dosya yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-subagent va168

> **Arama kaydı (tek sorgu):** Europe PMC REST + web, 2026-11-04. Sorgu: `TITLE_ABS:(snacking OR "eating frequency" OR "eating window") AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` → hitCount **222** (resultType=core, pageSize=25 ilk dilim; bu kayıt sorgu-kapsamından seçildi, Fig-düzeyi tam-metinli). Tamamlayıcı web: NGHS prospektif yeme-sıklığı kohortları taraması (Ritchie/Franko/NGHS).

## SINIFLANDIRMA
- **D kodu:** D3 (GUIDELINE §3.1: insan, prospektif kohort, 10-yıl izlem, ayarlanmış model) — sonlanım ÖLÇÜLDÜ, D3z tavanı yok
- **E kodu:** E1 (§3.2) · **Gerekçe:** kullanılan doz = günlük yeme sıklığı 1–3 ile >6 öğün/gün (gözlenen aralık) ; insanda ölçülen aralık = aynı kohort dağılımı 4.23 ± 1.01/gün ; oran = ~1 kat (doğal maruziyet, deneysel doz yok)
- **İlgili katman(lar):** L1 (enerji alım düzeni), L3 (yeme davranışı/atıştırma)
- **İlgili hipotez kartı/kartları:** belirlenmedi — ana oturum atar
- **Rakip model bağlantısı:** M-EBM (sık yeme → fazla alım beklentisine ters yönlü kanıt) ; M-OBS

## TASARIM
- **Model sistemi:** insan popülasyonu; NHLBI Growth and Health Study (NGHS) kız adölesanlar, başlangıç 9–10 yaş (siyah/beyaz), Berkeley/Cincinnati/Washington DC; yalnızca kız, siyah/beyaz
- **n:** toplam 2372 (1162 beyaz + 1210 siyah baseline; 1213 siyah + 1166 beyaz kayıtlı); analiz n=2146 (226 eksik kovaryat nedeniyle hariç) ; grup başına: öğün 1–2.5/d n=1066 (%50) vs >2.5 n=1080 (%50); atıştırma 0–1 n=603 (%28), 1.1–2 n=618 (%29), 2.1–3 n=414 (%19), >3 n=511 (%24); toplam 1–3 n=236 (%11), 3.1–4 n=619 (%28), 4.1–6 n=908 (%42), >6 n=383 (%18) ; **biyolojik replikat** 2146 / teknik replikat yok
- **Süre:** 10 yıl (9–10 yaştan 19–20 yaşa; yıllık vizit, yıl 6 ve 9'da diyet kaydı yok)
- **Maruziyet / müdahale:** başlangıç yeme sıklığı (ilk 2 yıl ortalaması, 9–11 yaş, "usual" maruziyet): 3-günlük diyet kaydı (2 hafta-içi + 1 hafta-sonu), eğitimli beslenme uzmanı 15 gün içinde gözden geçirdi. Tanım: aynı saat diliminde kaydedilen tüm yiyecek-içecek = 1 eating episode; ≥%15 günlük kcal = öğün, diğerleri atıştırma (objektif kcal-kuralı, öz-tanım değil). Maruziyet tipi: anne/kız öz-bildirimi diyet kaydı (maruziyet bildirimi), sonlanım ölçüldü.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi kategorik karşılaştırma; kovaryatlar Model 2: bazal adipozite + ırk + ebeveyn eğitimi + fiziksel aktivite + TV/video + toplam enerji; Model 3: + kilo-verme diyeti
- **Randomizasyon:** yok (gözlemsel kohort) · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (belirtilmemiş; antropometri eğitimli sertifikalı ölçer)
- **Birincil sonlanım (önceden belirlenmiş):** 10-yıllık BMI değişimi + bel çevresi (WC) değişimi (final – başlangıç; final eksikse n=312 BMI / n=324 WC için bir önceki vizit)
- **Ölçüm yöntemi:** ÖLÇÜLDÜ — boy/kilo hafif giysi, ayakkabısız, standart protokol, her vizitte 2 ölçüm (farklıysa 3.); WC umbilikustan; BMI türetildi. Maruziyet: öz-bildirim 3-gün kayıt (ölçüm değil). Sonuç başına ölçüm türü: BMI değişimi ÖLÇÜLDÜ; WC değişimi ÖLÇÜLDÜ.
- **Kayıt (registry) no ve protokol uyumu:** belirtilmemiş (K9 — ön-kayıt yok; sonlanım kayması değerlendirilemedi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş
- [ ] Sükroz/nişasta eşlenmiş
- [ ] Termonötralite belirtilmiş (___ °C)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş
- [ ] Barındırma (tekli/çoklu) belirtilmiş
- [ ] Her iki cinsiyet

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM
- [ ] Serum tipi/konsantrasyonu ___
- [ ] O₂ gerilimi ___ %
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı
- [ ] Hücre hattı + pasaj no ___
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil)

> Not: bu çalışma insan kohortu olduğundan §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal toplam yeme (tüm örneklem, 10-yıl ortalama) | — | 4.23 ± 1.01 /gün (2.56 ± 0.26 öğün + 1.67 ± 1.06 atıştırma); 479 ± 118 kcal/öğün (öğün 641 ± 135, atıştırma 150 ± 48) | — | — | — | Results § + Tablo 2 |
| Bazal BMI / WC (9–10 yaş) | beyaz 17.94 ± 3.29 / 63.59 ± 8.28 | siyah 19.19 ± 4.20 / 66.69 ± 9.82; tüm 18.58 ± 3.84 / 65.19 ± 9.24 | — | — | ırk farkı p<0.0001 | Tablo 1 |
| Bazal sıklık beyaz vs siyah | beyaz toplam 5.24 ± 1.99 / atıştırma 2.63 ± 2.14 | siyah toplam 4.68 ± 1.99 / atıştırma 2.11 ± 2.11 | −0.56 toplam; −0.52 atıştırma | — | p<0.0001 | Tablo 1 + Fig 1 |
| 10-yıllık BMI değişimi — toplam sıklık Model 3 (ayarlı + diyet) | 1–3/gün: 7.83 ± 0.37 (SE) | >6/gün: 6.54 ± 0.30 (SE) | −1.29 | — | overall p=0.013 | Tablo 3 |
| 10-yıllık BMI değişimi — toplam ara gruplar Model 3 | 3.1–4/gün: 7.35 ± 0.26; 4.1–6/gün: 7.28 ± 0.24 | — | — | — | Tukey harfleri: 1–3a, 3.1–4a, 4.1–6a, >6b | Tablo 3 |
| 10-yıllık WC değişimi — toplam sıklık Model 3 | 1–3/gün: 12.49 ± 0.86 cm | >6/gün: 10.26 ± 0.72 cm | −2.23 cm | — | overall p=0.036 | Tablo 3 |
| 10-yıllık WC ara gruplar Model 3 | 3.1–4: 11.93 ± 0.64; 4.1–6: 11.62 ± 0.60 | — | — | — | — | Tablo 3 |
| Toplam sıklık Model 2 (diyetsiz ayarlı) BMI / WC | BMI p=0.006; WC p=0.020 (değerler Tablo 3: 8.05 ± 0.37 → 6.68 ± 0.31 BMI; 12.91 ± 0.86 → 10.51 ± 0.72 WC) | — | — | — | p=0.006 / 0.020 | Tablo 3 |
| Atıştırma sıklığı Model 2 BMI | 0–1: 7.66 ± 0.26; 1.1–2: 7.62 ± 0.26; 2.1–3: 7.45 ± 0.29; >3: 6.89 ± 0.28 | en-düşük vs en-yüksek −0.77 | — | p=0.039 | Tablo 3 |
| Atıştırma sıklığı Model 2 WC | 0–1: 12.48 ± 0.65; 1.1–2: 12.13 ± 0.64; 2.1–3: 12.14 ± 0.69; >3: 10.75 ± 0.67 | −1.73 cm | — | p=0.028 | Tablo 3 |
| Atıştırma Model 3 | BMI p=NS; WC p=NS (değerler: BMI 7.40 ± 0.26 → 6.77 ± 0.28; WC 12.04 ± 0.66 → 10.52 ± 0.67) | — | — | NS | Tablo 3 |
| Öğün sıklığı Model 3 BMI | 1–2.5/gün: 7.00 ± 0.23; >2.5/gün: 7.43 ± 0.22 | +0.43 (daha sık öğün → daha fazla BMI artışı) | — | p=0.035 | Tablo 3 |
| Irk-alt-grup unadjusted (metin) | beyaz düşük atıştırma/toplam → daha fazla BMI (p=0.023/0.012) ve WC (p=0.030/0.015); siyah düşük öğün/atıştırma → daha fazla BMI (p=0.004/0.022), WC atıştırma p=0.005, öğün p=0.052, toplam-WC p=0.010 | — | — | — | Results metni |
| Fig 1 eğilim | öğün sıklığı yaşla az değişir; düşüş esas atıştırma azalmasından; hafta-içi > hafta-sonu (öğün p<0.0001, atıştırma p<0.0001) | — | — | — | Fig 1 + metin |

- **Dağılım ölçüsü:** Tablo 1–2 SD; Tablo 3 SE (Mean ± SE; dipnot 3) ← *SEM ise SD'ye çevir kuralı burada uygulanmaz; SE aynen alındı, n grup başına tabloda*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz BMI 18.58 ± 3.84, WC 65.19 ± 9.24 (Tablo 1); 10-yıllık mutlak artış ~6.2–7.8 BMI, ~10–13 cm WC (Tablo 3); düşük-sıklık grubunda mutlak artış daha büyük
- **Doz–yanıt (K4):** 4 düzey toplam-sıklık; monoton azalan eğilim (Model 2 ve 3'te en-yüksek grup en-düşük artış; Tukey: >6 grubu diğerlerinden ayrışır, alt 3 grup arası harf-farkı yok) — doz-yanıt var ama eşik-benzeri
- **Zaman seyri:** etki kaçıncı günde görüldü — başlangıç (9–11 yaş) maruziyeti → 10-yıl kümülatif fark; ara-zaman eğrisi yok (yalnız başlangıç-final farkı)
- **Etki büyüklüğü (standardize):** yazar-hesabı: en-düşük vs en-yüksek atıştırma/total farkı BMI'de 1.29 (tam-ayarlı modelden; Discussion karşılaştırması: Shape Up Somerville ~0.2'ye kıyasla büyük)
- **Dropout / kayıp veri:** yıl-10 retansiyon %88; final eksik BMI n=312 / WC n=324 için bir-önceki vizit ikamesi; ayarlı modelde 226 eksik-kovaryat hariç (analitik n=2146); ITT/per-protocol belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 yaş-ırk eğrileri (sayı tabloda yok, yön Tablo 2 ile uyumlu); enerji/öğün değerleri metin (§Results)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Başlangıçta daha seyrek yiyen kızlarda 10-yılda BMI ve WC artışı daha büyük; toplam-sıklık ilişkisi bazal adipozite + enerji + aktivite + TV + ebeveyn-eğitimi + diyet-kontrolünden sonra da sürer (BMI p=0.013, WC p=0.036). Atıştırma-özel ilişki diyet-eklenmeden anlamlı (Model 2), diyet-eklenince NS'e döner.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Sık yemenin kilo-koruyucu olduğunu göstermez (nedensel müdahale yok); öğün-sıklığı Model 3'te ters yönlüdür (sık öğün → biraz daha fazla BMI artışı), toplam-etki atıştırma-azalmasından sürüklenir; erkeklere/genel popülasyona genellenemez.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** prospektif zaman-sırası var ama randomizasyon yok, maruziyet öz-bildirimli, kalıntı-karıştırıcı/underreporting dışlanamaz
- **Ters nedensellik kontrolü (K7):** uygulanabilir evet ; ayrıştırıcı veri var — Model 1 bazal BMI/WC ayarlı; Model 3 kilo-verme-diyeti (hiç/bazen-sürekli) eklendi, ilişki zayıfladı ama toplam-sıklık için sürdü; yazar Discussion'da underreporting + diyete-bağlı öğün-atlama kalıntısını açıkça tartışır (fazla-kilo eğilimlilerin az-bildirmesi/az-yemesi)
- **İnsana çeviri mesafesi:** kız-adölesan, siyah/beyaz ABD, 1987–1997 dönemi; tanım kcal-kuralı (%15 öğün eşiği) günümüz öz-tanımlı atıştırmayla birebir değil; erkek/erişkin $genellenemez

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Daha seyrek yeme daha fazla adipozite artışını öngörür; daha sık yemenin risk faktörü olduğu hipotezi desteklenmedi; yeme-sıklığı artırımı gençlerde önleme stratejisi olabilir (doğrulanırsa)."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yön Tablo 3 ile uyumlu, ancak yazarın "önleme stratejisi" çıkarımı veri-dışıdır (gözlemsel, müdahale yok; yazar da RCT çağrısı yapar); öğün-alt-bulgusunun ters yönü özetten çıkarılamaz

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** maruziyet öz-bildirim 3-gün kayıt (underreporting özellikle atıştırmada ve fazla-kiloluda yüksek — yazar kabul eder); yalnızca kız, siyah/beyaz; diyet-kayıtları yıl 6/9 eksik; 2-yıl ortalama "usual" varsayımı; final-eksikte önceki-vizit ikamesi
- **İstatistik sorunları:** çoklu alt-grup (ırk × öğün/atıştırma/toplam × BMI/WC) + Tukey; n büyük ama düşük-sıklık hücresi küçük (1–3/gün n=236); SE tablosu SD'ye çevrilmedi (aynen alındı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** USDA NIFA 2006-35215-1668 + NHLBI HL/DK71122, HC55023-26, U01-HL-48941-44; yazar çıkar-çatışması yok beyanı
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok bu kayıtta; NGHS-içi Franko-2008 öğün-BMI ilişkisi yön-uyumlu (kaynak madenciliği)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no) — ana oturum atar (bu kayıt iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "sık yeme/atıştırma kilo aldırır" yönlü iddia ZAYIFLAR (ters yönlü prospektif ilişki)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Franko et al. 2008 Int J Obes (NGHS öğün-BMI); Phillips et al. 2004 (enerji-yoğun atıştırmalık-gıda); Jahns et al. snacking-trend (tartışma ref 25/27)
- **Açtığı veri açığı:** erkek + erişkin + objektif maruziyetli (giyilebilir/kamera) prospektif tekrar; öğün vs atıştırma ayrımında standart tanım
