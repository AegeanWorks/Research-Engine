# T289-L2 ÖZ-BİLDİRİM DÜZELTME-KATSAYISI ZAMAN-KARARLILIĞI KAYDI (Europe PMC + web, damga: 2026-11-04)

> Tur: T289 (VA-01) · Dalga: L2 · Kapsam: öz-bildirim boy/kilo/BMI düzeltme-katsayılarının zaman-kararlılığı + bildirim-mod değişimi
> SORGU: `TITLE_ABS:(self-report OR self-reported) AND TITLE_ABS:(height OR weight OR BMI) AND TITLE_ABS:(bias OR correction OR validation) AND TITLE_ABS:(trend OR time)`
> Europe PMC hitCount (2026-11-04, resultType=core, pageSize=25): **338** (sorgu geniş; ilk sayfa fals-pozitif içerir — örn. GLP-1 endometriyozis preprint PPR1278897 — bu yüzden zaman-kararlılığını Fig-düzeyinde test eden 3 kaynak elle seçildi)
> Seçim ölçütü: aynı ülkede ≥2 zaman noktasında ölçülmüş-vs-öz-bildirim karşılaştırması yapan + katsayı/zaman-trendi Fig'i (veya düzeltme-doğrusu Fig'i) veren + bildirim-modu (yüz-yüze/telefon/posta) belgelenmiş çalışmalar.
> KURAL: sayılar Fig/Tab/tam-metinlerden; abstract'tan sayı alınmadı. D/E + K6 + K7 her kayıtta işaretli. Katsayı-trend Fig'i olmayan kayıt **D3z-tavanı** alır — aşağıdaki 3 kaydın üçünde de katsayı-trend Fig'i VAR, tavan uygulanmadı.

---

## KAYIT 1/3 — Hayes Avustralya 1995→2008 (bias AZALIYOR; katsayı KAYIYOR, transfer edilemez)

## KÜNYE
- **Başlık:** Change in bias in self-reported body mass index in Australia between 1995 and 2008 and the evaluation of correction equations
- **Yazarlar / yıl / dergi:** Hayes AJ, Clarke PM, Lung TWC / 2011 / Popul Health Metr 9:53
- **DOI / PMID:** 10.1186/1478-7954-9-53 / PMID:21943041 (PMCID:PMC3189874)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin, Fig1/Fig2/Fig3 + Tablo1/Tablo3/Tablo4/Tablo5 sayıları)
- **Supplement okundu mu:** hayır (dönem makalesi, ek supplement yok; harici Excel düzeltme-tablosu linki doğrulanmadı — sayı olarak kullanılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-L2

## SINIFLANDIRMA
- **D kodu:** D4 (tekrarlı-kesitsel ulusal anketlerde ölçülmüş altın-standart + türetilmiş düzeltme denklemi + internal validasyon; katsayı-trend Fig'i Fig1/Fig2'de var → D3z-tavanı aşılır)
- **E kodu:** E0 (maruziyet yok — ölçüm-validasyon çalışması) · **Gerekçe:** kullanılan doz = yok (kimyasal/maruziyet dozu uygulanmadı); insanda ölçülen aralık = öz-bildirim hatası (BMI birimi); oran = uygulanamaz
- **İlgili katman(lar):** L2 (VA-01 öz-bildirim trend okuması; ulusal prevalans-trend yanlılığı)
- **İlgili hipotez kartı/kartları:** H-VA01-selfreport-drift (düzeltme katsayısı zamana göre kayar)
- **Rakip model bağlantısı:** M-OBS destekler (gözlem-mod değişimi trendi bozar); M-EBM/M-CIM'e nötr

## TASARIM
- **Model sistemi:** insan popülasyonu; Avustralya NHS 1995 (NNS alt-örneği) + NHS 2007-2008; 20+ yaş, erkek+kadın
- **n:** toplam 9635 (1995: 4708E/4926K) + 9141 (2007-08: 4567E/4574K); **biyolojik replikat** yok (kesitsel) / teknik replikat yok
- **Süre:** 2 zaman noktası, ~13 yıl arayla (1995 vs 2007-2008)
- **Maruziyet / müdahale:** yok (gözlemsel); karşılaştırma = öz-bildirim eksi ölçülmüş (boy cm, kilo kg, BMI)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ölçülmüş boy/kilo (stadiyometre + dijital baskül) altın-standart
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** öz-bildirim BMI hatası (self-minus-measured) + düzeltme denklemleri
- **Ölçüm yöntemi:** yüz-yüze ev görüşmesinde öz-bildirim + stadiyometre (0.01 cm) + dijital baskül (0.1 kg); jackknife SE (60 replicate weight)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — anket, registry yok; sonlanım kayması bulgusu yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ
| Sonlanım | 1995 (ort ± SE) | 2007-2008 (ort ± SE) | Mutlak fark (zaman kayması) | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI hatası, erkek overall | −1.18 ± 0.03 | −0.62 ± 0.03 | +0.56 birim (bias yarıya indi) | −47% hata | SE bantları çakışmaz | Tablo1 |
| BMI hatası, kadın overall | −1.40 ± 0.03 | −0.74 ± 0.03 | +0.66 birim | −47% hata | SE bantları çakışmaz | Tablo1 |
| BMI hatası, 70+ erkek / kadın | −1.88 ± 0.08 / −2.35 ± 0.09 | −1.24 ± 0.10 / −1.28 ± 0.11 | +0.64 / +1.07 | — | yaş-eğimi her iki dönemde lineer | Tablo1 + Fig2 |
| Boy hatası yaşa göre (Fig2) | 50 yaş altı ~+0.5 cm, 70+ ~+2–3 cm | aynı örüntü ama tüm yaşlarda daha düşük eğri | eğri aşağı kaydı (genç erkek hariç ~+0.5 cm sabit) | — | Fig2a-d eğrileri | Fig2 |
| Kilo hatası ölçülen kiloya göre (Fig1c-d) | kilo arttıkça negatif-eğimli hata | aynı eğim ama mutlak değer küçüldü | eğim korundu, intercept kaydı | — | Fig1c-d | Fig1 |
| Düzeltme denklemi (2007-08, Tablo3): kilo-hatası | sabit −0.3428; yaş −0.0152/yıl; kadın −0.2973 | — | R² = **0.0072** (ağırlık hatası neredeyse açıklanamaz) | — | p<0.05–0.001 | Tablo3 |
| Düzeltme denklemi: boy-hatası (erkek/kadın) | self-boy katsayısı 0.1225 / 0.1758 (m birimi); 60+ yaş eğimi 0.0010/0.0009 | — | R² = 0.106 / 0.158 | — | p<0.001 | Tablo3 |
| Düzeltme denklemi: BMI-hatası (erkek) | self-BMI katsayısı 0.0310 | — | R² = 0.039 / 0.024 | — | p<0.01 | Tablo3 |
| Internal validasyon obez erkek prevalansı | ölçülen %26.37 | öz-bildirim %22.46 | düzeltme-Y1 (boy+kilo ayrı) %26.27 / düzeltme-Y2 (direkt BMI) %28.88 | Y1 hatası −0.1 pp, Y2 +2.5 pp | Tablo4 %95 GA | Tablo4 + Fig3 |
| Yanlış-sınıflama overall / obez | öz-bildirim %19.0 / %22.3 | düzeltilmiş %16.6 / %13.8 | −2.4 pp / −8.5 pp | — | Tablo5 | Tablo5 |

- **Dağılım ölçüsü:** SE (survey-weighted, jackknife) ← *(SD'ye çeviri yapılmadı; n~9000, SE≈SD/95)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 1995 ölçülen BMI erkek 26.77 / kadın 25.76; 2007-08 erkek 27.60 / kadın 26.44 — bias AZALIRKEN gerçek BMI ARTTI (paradoks; yazarın ana bulgusu)
- **Doz–yanıt (K4):** uygulanamaz (doz yok); hata-ölçülen BMI eğimi negatif-lineer (Tablo2: ölçülen BMI katsayısı −0.083, p<0.001)
- **Zaman seyri:** 13 yılda BMI-hatası ~yarıya indi; öz-bildirime dayalı obezite artış görünümü (+10.3 pp: %11.1→%21.4) ölçülmüş artışın (+6.1 pp: %18.7→%24.8) ~1.7 katı
- **Etki büyüklüğü (standardize):** zaman kayması ~0.6 BMI birimi / popülasyon SD(~5) ≈ d 0.12 (küçük ama prevalans-trendini bozar büyüklükte)
- **Dropout / kayıp veri:** eksik boy/kilo + gebe + ±4 SD outlier çıkarıldı; oran metinde sayısal verilmedi
- **Raporlanan ama yalnızca figürden okunabilen veriler:** Fig1 desil-eğrileri + Fig2 yaş-eğrileri (1995 vs 2007-08 ayrışması figürden; sayısal değerler Tablo1 ile uyumlu)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Düzeltme katsayısı SABİT DEĞİL, kayıyor: 2007-08 denklemleri eski veriye transfer edilemez; bias'taki azalma gerçek BMI artışına rağmen gerçekleşti (farkındalık/kampanya hipoteziyle uyumlu).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel düzeltme iyi çalışır göstermez — R² 0.007–0.16 çok düşük; Y1/Y2 popülasyon prevalansını tutturur ama bireysel yanlış-sınıflama %16.6'da kalır (Tablo5).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlemsel zaman-karşılaştırması; bias ile takvim yılı birlikte değişir, manipülasyon yok; ölçülen-BMI artışı ters yönde gittiği için karıştırıcı dışlaması kısmi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir, kısmi ayrıştırıcı veri var — 1995'te ölçüm öz-bildirimden 2–3 hafta sonra (NNS alt-örneği), 2007-08'de aynı-gün; bu zamanlama farkı bias-azalmasının bir kısmını açıklayabilir (yazar limıtasyonda not eder); ayrıca imperial→metrik birim geçişi yaşlılarda yuvarlama örüntüsünü değiştirir.
- **İnsana çeviri mesafesi:** Avustralya yüz-yüze NHS metodolojisine özgü; telefon/postal anketlere genellenemez.
- **Bildirim-mod değişimi:** YOK (her iki dalga yüz-yüze ev görüşmesi; katılımcılara önceden ölçüm yapılacağı bildirildi). Sabit-hat→hücresel geçiş bu pencerede Avustralya NHS modunu değiştirmedi; ancak aynı dönemdeki telefon-anketlerine (örn. BRFSS-benzeri) uygulanacak katsayının ayrıca mode-düzeltmesi gerekeceği sonucu çıkar.

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "Azalan bias, 2007-08 denklemlerinin eski/geleecek veriye transfer edilemeyeceği + öz-bildirim trendinden gelecek projeksiyonlarının geçersiz olacağı anlamına gelir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok (Tablo1/Fig1-2 + R² düşüklüğü iddiayı destekler).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** iki dalga arası ölçüm-zamanlaması farklı (2–3 hafta vs aynı-gün); etnisite toplanmıyor (ABD'de anlamlı belirleyici); bağımsız dış-validasyon yok.
- **İstatistik sorunlar:** Tablo3 R² çok düşük (özellikle kilo-hatası 0.007) — denklem popülasyon-ortalamasını tutturur, bireyi tutturmaz; çoklu-karşılaştırma düzeltmesi belirtilmemiş.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NHMRC proje + kariyer destekleri; ABS CURF verisi; çıkar çatışması beyanı yok.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok (yazar 2011 NHS dalgasında test önerir); iç-validasyon Fig3'te tüm yaş/cinsiyet katmanında tutarlı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defterine yazılmaz — L2 kayıt only)
- **Bu çalışmanın zayıflattığı iddia(lar):** "tek bir ulusal düzeltme katsayısı on-yıllık trendlere uygulanabilir"
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Connor Gorber & Tremblay 2010 (ABD-sabit/Kanada-artan, PMID:19556977); Stommel & Osier 2013 (NHANES 1988-94 vs 2005-08, DOI:10.1038/ijo.2012.67); Shiely vd. 2013 (bu dosya Kayıt 2)
- **Açtığı veri açığı:** 2011+ NHS dalgasında katsayı-istikrar re-testi + telefon-moduna mode-köprüsü

---

## KAYIT 2/3 — Shiely İrlanda SLÁN 1998/2002/2007 (boy SABİT, kilo-biası OBEZDE ARTIYOR; katsayı KAYIYOR)

## KÜNYE
- **Başlık:** Height and Weight Bias: The Influence of Time
- **Yazarlar / yıl / dergi:** Shiely F, Hayes K, Perry IJ, Kelleher CC / 2013 / PLoS One 8(1):e54386
- **DOI / PMID:** 10.1371/journal.pone.0054386 / PMID:23372717 (PMCID:PMC3553158)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin, Fig1/Fig2/Fig3a-b/Fig4a-b + Tablo1/Tablo2 bootstrap CI sayıları)
- **Supplement okundu mu:** hayır (supplement yok; Fig1-4 + Tablo1-2 kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-L2

## SINIFLANDIRMA
- **D kodu:** D4 (3-dalga tekrarlı ulusal anket + klinik alt-örnek altın-standart; katsayı-trend Fig'i Fig1–Fig4 bootstrap CI bantlarıyla var → D3z-tavanı aşılır)
- **E kodu:** E0 (maruziyet yok — ölçüm-validasyon çalışması) · **Gerekçe:** kullanılan doz = yok; insanda ölçülen aralık = boy-hatası (m) + kilo-hatası (kg); oran = uygulanamaz
- **İlgili katman(lar):** L2 (VA-01; obez-kategori duyarlılık düşüşünün ayrıştırması: boy mu kilo mu?)
- **İlgili hipotez kartı/kartları:** H-VA01-weight-drift (kilo-biası normalizasyonla büyür, boy-biası sabit kalır)
- **Rakip model bağlantısı:** M-OBS destekler (obezite normalizasyonu bildirimi bozar); M-EBM/M-CIM'e nötr

## TASARIM
- **Model sistemi:** insan popülasyonu; İrlanda SLÁN 1998 (n=6539) / 2002 (n=5992) / 2007 (n=10364) + fizik-muayene alt-örnekleri; 18+ yaş, erkek+kadın
- **n:** tam-eşleşmiş vaka 1998: 66E/142K; 2002: 147E/184K; 2007: 909E/1128K; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** 3 zaman noktası, ~9 yıl (1998→2002→2007)
- **Maruziyet / müdahale:** yok (gözlemsel); hata = öz-bildirim eksi klinik-ölçüm
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** hemşire-ölçümü (hafif giysi, ayakkabısız; 0.1 kg / 0.1 cm; Avrupa Sağlık Risk İzleme protokolü)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** klinik BMI kategorisine göre boy-hatası ve kilo-hatası zaman-trendi (bootstrap %70/%90/%95/%99 GA)
- **Ölçüm yöntemi:** öz-bildirim (1998/2002 posta anketi; 2007 yüz-yüze) + klinik stadiyometre/baskül; R 2.8.1 bootstrap
- **Kayıt (registry) no ve protokol uyumu:** (K9 — anket validasyonu, registry yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ
| Sonlanım | 1998 | 2002 | 2007 | Zaman-trend hükmü | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| Boy-hatası, tüm BMI kategorileri (erkek+kadın) | pozitif (~+0.1–3 cm), tüm bantlar | aynı düzey | aynı düzey (GA bantları 3 dalgada çakışık) | SABİT | Fig1a-b |
| Boy-hatası yaşa göre | yaşlıda daha büyük (kadın 65+ ~+2.4–4.6 cm) | aynı örüntü | aynı örüntü (bantlar çakışık) | SABİT (düzey yaşa bağlı, eğim zamana bağlı değil) | Fig2a-b + Tablo1 |
| Kilo-hatası, obez erkek | negatif | negatif (daha büyük) | en büyük negatif — 2002→2007 GA bantları AYRILDI | KAYIYOR (büyüyor) | Fig3a |
| Kilo-hatası, obez + fazla-kilolu kadın | negatif | negatif | 2002→2007 bantları AYRILDI (fazla-kilolu dahil) | KAYIYOR | Fig3b |
| Kilo-hatası, normal-kilo (E+K) | negatif-küçük | benzer | benzer (bantlar çakışık) | SABİT | Fig3a-b |
| Kilo-hatası yaşa göre, erkek <35 | −1.18 kg (n=18) | −1.14 kg (n=26) | −1.75 kg (n=229) | büyüyor | Tablo2 |
| Kilo-hatası yaşa göre, kadın <35 | +0.15 kg (n=26) | −0.26 kg (n=46) | −2.22 kg (n=262) | işaretten negatife + büyüme | Tablo2 |
| Kilo-hatası, kadın 55-64 | +0.13 kg (n=19) | +0.45 kg (n=22) | −3.06 kg (n=191) | 2007'de keskin negatife dönüş | Tablo2 |
| Öncül duyarlılık (obez-kategori, aynı ekip 2010) | %79.5 | %64 | %53.4 | duyarlılık çöküyor (kilo-biası sürüklüyor) | Discussion + Shiely 2010 atfı |

- **Dağılım ölçüsü:** bootstrap GA (%70/%90/%95/%99) + klasik SD/GA; dağılımlar non-Gaussian uzun-kuyruklu (Shapiro p<0.05, >%60 alt-grup) — yazar ortalamayı bootstrap'la raporlar
- **Baz değer (baseline) ve mutlak ölçek:** (K8) İrlanda klinik fazla-kilo+obezite %60 (1998) → %64 (2007); bias BÜYÜRKEN gerçek kilo ARTTI (Hayes'in tersi yön — coğrafya/mod etkileşimi)
- **Doz–yanıt (K4):** uygulanamaz (doz yok); kilo-hatası klinik-BMI ile monotonik-negatif (obezde en büyük)
- **Zaman seyri:** kritik ayrışma 2002→2007 penceresinde (bant-ayrışması bu aralıkta); 1998 n küçük (bantlar geniş, güç düşük)
- **Etki büyüklüğü (standardize):** örn. kadın <35 kayması ~2.4 kg / SD(~4.3) ≈ d 0.55 (orta); obez-kategori kayması figürden ~2–4 kg mertebesi
- **Dropout / kayıp veri:** 1998 hedef 1359→586 muayene (%43; düzeltilmiş %48–73 varsayıma bağlı); 2002 1118 mektup→411 muayene (düzeltilmiş %50.3); eksik değişkenler "rastgele-kayıp" varsayıldı
- **Raporlanan ama yalnızca figürden okunabilen veriler:** Fig3a/3b bant-ayrışması + Fig4a/4b yaş-eğrileri (sayısal karşılıkları Tablo2 ile uyumlu)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Katsayı BİLEŞENLERE AYRILIR: boy-katsayısı sabit, kilo-katsayısı (özellikle obez/fazla-kilolu) zamana göre kayıyor → tek-BMI düzeltmesi yerine boy ve kilo ayrı düzeltilmeli; BMI-duyarlılık çöküşünün sürükleyicisi kilo-biasıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Stommel&Osier'in "BMI kategorizasyonu iyileşiyor → bildirim iyileşiyor" çıkarımı bu veriyle çürür — yazarın eleştirisi haklı: iyileşen duyarlılık (ABD morbid-obezde) sağlık-hizmeti teması artefaktı olabilir; İrlanda'da tersi gözlendi.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlemsel 3-dalga; kilo-biası ile takvim yılı + popülasyon adipozitesi birlikte artar; normalizasyon mekanizması test edilmedi (tartışma hipotezi).
- **Ters nedensellik kontrolü (K7):** uygulanabilir, kısmi ayrıştırıcı veri var — 1998/2002 "out-of-sample" klinik-daveti vs 2007 "subsample" yüz-yüze düzeni; muayeneye gelenlerin öz-bildirim BMI'sı gelmeyenlerden yüksekti (öz-seçim); ancak yazar demografik (yaş/eğitim/sigara) ve öz-bildirim profillerinin ana-örnekle uyumlu olduğunu gösterir.
- **İnsana çeviri mesafesi:** İrlanda ulusal örneklemi; 1998/2002 muayene n küçük (66E/142K) — erken-dalga güç düşük; 2007 (n~2000) taşıyıcı dalga.
- **Bildirim-mod değişimi:** VAR ve karıştırıcı: 1998/2002 = posta-anketi + ayrı-klinik-daveti (bilmeyen-ölçülecek beklentisi zayıf) → 2007 = yüz-yüze ev-görüşmesi + %20 alt-örnek (ölçüm beklentisi güçlü). Yazar "ölçüleceğini bilme daha doğru bildirir" literatürüne atıfla bu mod-farkının biası AZALTMASI bekleneceğini, oysa biasın ARTTIĞINI not eder — bu, zaman-kaymasının mod-artefaktı değil gerçek-kayma olduğu lehine ayrıştırıcı kanıttır. Sabit-hat→hücresel geçiş doğrudan ölçülmedi; ancak 1998→2007 posta-yanıt düşüşü ve telefon-kapsama değişimi dönemiyle çakışır.

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "BMI-azımsamasının genişlemesi kilo-biası artışındandır; boy-biası stabildir; bu, obezite normalizasyonunun kanıtıdır."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** ilk yarı (boy-sabit/kilo-artar) Fig1-4 ile uyumlu; ikinci yarı (normalizasyon mekanizması) veride test edilmedi — hipotez, bulgu değil.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** 1998/2002 muayene n küçük + yanıt %43–50; erkekler underrepresented (özellikle 1998); mod değişimi (posta→yüz-yüze) zamanla tam karışık.
- **İstatistik sorunlar:** çoklu alt-grup (cinsiyet×yaş×BMI) + 4 GA düzeyi; düzeltme belirtilmemiş; Fig3 ayrışması obez-hücrelerde n'e duyarlı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fonlanmamış; HRB Diyet-Sağlık Merkezi şemsiyesi; çıkar çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** aynı ekibin 2010 duyarlılık çalışmasıyla (BMC Public Health, PMID:20849632) tutarlı yön; bağımsız dış-tekrar yok; yazar SLÁN-sonraki-dalgada aynı n (~2000) ile izleme önerir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defterine yazılmaz — L2 kayıt only)
- **Bu çalışmanın zayıflattığı iddia(lar):** "boy ve kilo biası BMI-azımsamasına eşit katkıda bulunur" + "Stommel-tipi duyarlılık-iyileşmesi genel-bildirim-iyileşmesidir"
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Shiely vd. 2010 duyarlılık-trendi (PMID:20849632); Stommel & Osier 2013 (DOI:10.1038/ijo.2012.67); Connor Gorber & Tremblay 2010 (PMID:19556977)
- **Açtığı veri açığı:** 2007-sonrası dalgada obez-kilo-biası izlemi + posta/yüz-yüze mod-köprüsü (aynı-yıl çift-mod)

---

## KAYIT 3/3 — Ezzati ABD 1988-2002 (telefon>yüz-yüze MOD FARKI; düzeltme-doğrusu dönem-içi STABİL)

## KÜNYE
- **Başlık:** Trends in national and state-level obesity in the USA after correction for self-report bias: analysis of health surveys
- **Yazarlar / yıl / dergi:** Ezzati M, Martin H, Skjold S, Vander Hoorn S, Murray CJL / 2006 / J R Soc Med 99(5):250–257
- **DOI / PMID:** 10.1258/jrsm.99.5.250 / PMID:16672759 (PMCID:PMC1457748)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin, Fig1/Fig2/Fig3/Fig4/Fig5 + Tablo1 sayıları)
- **Supplement okundu mu:** hayır (dönem makalesi, supplement yok; Fig1-5 + Tablo1 kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T289-L2

## SINIFLANDIRMA
- **D kodu:** D3 (popülasyon-düzeyi ekolojik düzeltme: BRFSS-telefon öz-bildirimi NHANES-ölçümüyle bağımsız-örneklemden düzeltilir, bireysel eşleşme YOK; katsayı-trend Fig'i Fig3'te iki-dönem çizgisi olarak var → D3z-tavanı aşılır ama bireysel-validasyon tavanı korunur)
- **E kodu:** E0 (maruziyet yok — sürvey-metodoloji çalışması) · **Gerekçe:** kullanılan doz = yok; insanda ölçülen aralık = telefon/yüz-yüze bias farkı (BMI birimi); oran = uygulanamaz
- **İlgili katman(lar):** L2 (VA-01; eyalet-düzeyi trendlerin mod-düzeltmesi)
- **İlgili hipotez kartı/kartları:** H-VA01-mode-gap (telefon biası yüz-yüzeden büyüktür; düzeltme-doğrusu dönem-içi stabildir)
- **Rakip model bağlantısı:** M-OBS destekler (katılım/mod seçilimi popülasyon-biası üretir); M-EBM/M-CIM'e nötr

## TASARIM
- **Model sistemi:** insan popülasyonu; ABD NHANES III (1988-94, n=18825) + sürekli NHANES (1999-2002, n=10291) + BRFSS telefon (597047 + 804913 kişi-yıl); 20+ yaş, 5'er-yaş katmanları
- **n:** NHANES eşleşmiş boy+kilo 15883 + 8841; BRFSS öz-bildirimli 578207 + 768380; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** 2 dönem (1988-94 vs 1999-2002) + BRFSS yıllık eyalet serileri 1988→2002
- **Maruziyet / müdahale:** yok (gözlemsel); karşılaştırma = BRFSS-telefon ve NHANES-yüz-yüze öz-bildirimleri vs NHANES-ölçümü (yaş-cinsiyet-hücresi ortalamaları)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** NHANES mobil-muayene-merkezi ölçümü (altın-standart)
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** yaş-cinsiyet-hücresi BMI/boy/kilo biası + düzeltilmiş ulusal/eyalet obezite-trendi (BMI≥30)
- **Ölçüm yöntemi:** NHANES evde yüz-yüze öz-bildirim → sonra muayene; BRFSS random-digit-dialing telefon öz-bildirimi; 5-yaş hücresi ortalamaları + non-parametrik yaş-eğrisi (%95 GA)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sürvey analizi, registry yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ
| Sonlanım | Yüz-yüze (NHANES öz-bildirim vs ölçüm) | Telefon (BRFSS öz-bildirim vs ölçüm) | Mod farkı | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| BMI-azımsama (Fig1) | var (35-altı erkekte hariç tüm hücrelerde) | DAHA BÜYÜK (özellikle 20-44 + 45-64 yaş) | telefon > yüz-yüze | Fig1 (yaş-eğrileri + %95 GA) |
| Kilo-biası kadın (Fig2) | azımsama (genç/orta-yaş) | DAHA BÜYÜK azımsama; mutlak 3.74 kg (%5.3) → 4.39 kg (%5.9) | telefon > yüz-yüze; 1990'larda mutlak+oransal büyüme | Fig2 + sonuç metni |
| Kilo-biası erkek (Fig2) | ortalama YOK (yaşlı hariç) | ortalama YOK (yaşlı hariç) | mod farkı yok (erkek kilo bildirimi dürüst) | Fig2 |
| Boy-abartma (Fig2) | genç/orta-yaş erkekte kadından fazla; yaşlıda yakınsar | gençlerde yüz-yüzeden FAZLA; yaşlıda yakınsar | telefon > yüz-yüze (yaşlı hariç) | Fig2 |
| Düzeltme-doğrusu (Fig3: BRFSS vs NHANES-ölçüm, 5-yaş noktaları) | 45°-saptığı lineer; mavi (1988-94) vs kırmızı (1999-2002) çizgileri ÇAKIŞIK | aynı | dönem-içi STABİL (ırk/eğitim etkisi yaş/cinsiyetten küçük, veri gösterilmedi) | Fig3 |
| Düzeltilmiş ulusal obezite-trendi (Fig4, yaş-standardize) | — | erkek %16.0→%28.7; kadın %21.5→%34.5 (1988→2002, ~lineer) | öz-bildirim açığı erkek 5.4→6.8 pp, kadın 10.7→13.3 pp | Fig4 |
| Eyalet 2000 (Fig5): erkek ilk-2 / kadın ilk-6 | — | düzeltilmiş: erkek MS %31/TX %30; kadın TX/LA/MS/DC/AL/SC %37 | öz-bildirimde 2000'de tüm eyaletler <%24 (2-3 istisna) → düzeltmede 39 eyalet erkek >%24, 33 eyalet kadın >%30 | Fig5 |

- **Dağılım ölçüsü:** %95 GA (Fig1/Fig2 nokta-bantları; BRFSS n büyük → bantlar görünmez-küçük)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) NHANES III obezite erkek %19.7 / kadın %24.5; sürekli-NHANES erkek %26.6 / kadın %32.7 (düzeltilmiş BRFSS ortalamaları %17.9/%23.6 ve %27.3/%33.2 ile uyumlu)
- **Doz–yanıt (K4):** uygulanamaz (doz yok); bias ölçülen-boy/kilo ile lineer (Fig3: düşük-boy/yüksek-kilo hücresi daha büyük saptırır)
- **Zaman seyri:** 1988→2002 ~lineer artış (2002'de görünür yassılaşma, yazar "kesin hüküm için erken" notu düşer)
- **Etki büyüklüğü (standardize):** 2002 ulusal açığı: öz-bildirim obeziteyi erkek %16 / kadın %23 azımsar (28.67→34.01 karşılığı metinden: BRFSS %16 düşük)
- **Dropout / kayıp veri:** NHANES ev-görüşmesi yanıt >%80, muayene >%75; BRFSS medyan yanıt %45 (2002), CASRO %58 — telefon seçilim-biası yazarın ana-mod-argümanı
- **Raporlanan ama yalnızca figürden okunabilen veriler:** Fig1/Fig2 yaş-eğrileri + Fig3 iki-dönem doğrusallığı + Fig4/Fig5 düzeltilmiş trend/harita (sayısal karşılıkları sonuç metniyle uyumlu)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Katsayı İKİ-katmanlı: (i) DÜZEY mod'a bağlı (telefon>yüz-yüze, kadın-ağırlıklı) ama (ii) DÖNEM-İÇİ doğrusal düzeltme-ilişkisi 1988-94 vs 1999-2002'de STABİL (Fig3 mavi/kırmızı çakışması) → aynı-mod içinde kısa-pencerede katsayı transfer edilebilir, mod-değişince edilemez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel-düzeltme geçerliliği göstermez — eşleşme hücre-ortalaması düzeyinde, bireysel-değil; yazar ideal-çalışmayı (telefon-bildir + sonra-sürpriz-ölçüm) tanımlayıp "mevcut değil" der; ayrıca eyalet/sosyal-grup heterojenliği test edilemedi (belirsizlik kaynağı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlemsel mod-karşılaştırması; telefon/yüz-yüze farkı hem bireysel-bildirim-davranışı hem katılım-seçilimi içerir, manipüle edilmedi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir, kısmi ayrıştırıcı veri var — NHANES'te katılımcı muayene-olacağını BİLİR (bilinen-ölçüm beklentisi bildirimi dürüstleştirir), BRFSS'te bilmez + yanıt-oranı düşüktür (%45); bu beklenti/seçilim farkı mod-farkının bir kısmını açıklar; ideal sürpriz-ölçüm çalışması yokluğunda tam ayrışmaz.
- **İnsana çeviri mesafesi:** ABD 1988-2002 sabit-hat-dönemi random-digit-dialing; bugünkü hücresel-tek/çevrimiçi panellere doğrudan genellenemez — yön (daha büyük bias) beklenir, büyüklük bilinmez.
- **Bildirim-mod değişimi:** DOĞRUDAN ÖLÇÜLDÜ: yüz-yüze (NHANES ev-görüşmesi + muayene beklentisi) vs telefon (BRFSS sabit-hat RDD). Sabit-hat→hücresel geçiş bu veride YOK (dönem sabit-hat baskın); bulgu, hücresel/çevrimiçi-çağa geçildiğinde telefon-katsayısının ALT-SINIR olduğu anlamına gelir — VA-01 ulusal-seri birleştirmesinde mod-köprüsü zorunludur.

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "Telefon anketleri düzenli eyalet-izlemi için ucuz-yeterlidir; bağımsız-örneklem ölçümüyle düzeltilirse yanlı-trend/coğrafya elde edilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** ulusal-düzeyde NHANES'e yakınsama gösterildi (Fig4), ama eyalet/sosyal-grup heterojenliği "belirsizlik" olarak yazarca da kabul edildi; Fig5 haritası düzeltmeye rağmen bu varsayıma dayanır.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** bireysel-eşleşme yok (hücre-ortalaması); eyalet/sosyal-grup/ırk/eğitim heterojenliği test edilemedi; ideal sürpriz-ölçüm validasyonu yok (yazarın kendi notu).
- **İstatistik sorunlar:** BRFSS dev-n + NHANES küçük-n dengesizliği; Fig3 doğrusallığı yaş/cinsiyet-hücresi düzeyinde, bireysel-R² verilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** CDC-ASPH U36/CCU300430-23 + NIA PO1-AG17625; çıkar çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** yöntem-makalesi niteliğinde; Jain 2010 (BRFSS 1999-2007 regresyon-düzeltmesi, DOI:10.1038/ijo.2010.80) aynı-girdiyle bağımsız-uygulama sayılır, yön-uyumlu.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defterine yazılmaz — L2 kayıt only)
- **Bu çalışmanın zayıflattığı iddia(lar):** "CDC ham-BRFSS haritası eyalet-sıralamasını doğru verir"
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Jain 2010 BRFSS-düzeltme (DOI:10.1038/ijo.2010.80); Stommel & Schoenborn 2009 NHANES/NHIS (PMID:19922675); Hattori & Sturm 1999-2008 stabil-bias (PMCID:PMC5800501) — Ezzati-Fig3-stabilitesiyle karşılaştırma için
- **Açtığı veri açığı:** aynı-kişide telefon-bildir→sürpriz-ölçüm ideal-validasyonu + hücresel/çevrimiçi-mod köprü-katsayısı

---

## L2 ÖZET (katsayı + zaman-trendi Fig'i + mod)

| Kaynak | Katsayı + zaman-trendi Fig'i | Katsayı sabit mi kayıyor? | Bildirim-mod değişimi |
|---|---|---|---|
| Hayes 2011 AU (PMID:21943041) | Fig1 (hata-vs-desil) + Fig2 (hata-vs-yaş) 1995 vs 2007-08 eğrileri + Tablo3 denklemler (R² 0.007–0.16) | KAYIYOR (azalan bias: erkek −1.18→−0.62, kadın −1.40→−0.74; 2007-08 denklemi eskiye transfer edilemez) | YOK (iki dalga da yüz-yüze NHS; fark: 1995'te ölçüm 2–3 hf sonra, 2007-08'de aynı-gün + imperial→metrik geçişi) |
| Shiely 2013 IE (PMID:23372717) | Fig1/Fig2 boy-biası bant-çakışık + Fig3a/3b kilo-biası 2002→2007 bant-ayrışık (bootstrap %95 GA) + Tablo2 | BİLEŞENLERE AYRILIR: boy SABİT, kilo KAYIYOR (büyüyor; obezde + kadında fazla-kiloluda; duyarlılık %79.5→%53.4) | VAR-karıştırıcı: 1998/2002 posta+out-of-sample-klinik → 2007 yüz-yüze+%20-subsample; beklenti-hipotezinin TERSİNE bias arttı → gerçek-kayma lehine |
| Ezzati 2006 US (PMID:16672759) | Fig3 BRFSS-vs-NHANES düzeltme-doğrusu mavi/kırmızı çakışık + Fig4 düzeltilmiş trend + Fig1/Fig2 mod-farkı | DÖNEM-İÇİ SABİT, MODA BAĞLI: aynı-modda transfer olur (1988-94≈1999-2002 doğrusu), telefon>yüz-yüze düzey-farkı (kadın kilo 3.74→4.39 kg; erkek kilo-biası ~0) | DOĞRUDAN: yüz-yüze+ölçüm-beklentisi (NHANES) vs sabit-hat-RDD telefon (BRFSS, yanıt %45); hücresel-çağ için alt-sınır |

**VA-01 hükmü:** Üç Fig-düzeyi kanıt aynı yönde birleşir — düzeltme katsayısı zamana VE moda göre koşulludur; tek-katsayıyla on-yıllık ulusal-trend okuması yapılamaz. Avustralya'da azalan, İrlanda'da (obezde) artan, ABD'de mod-farklı-ama-dönem-stabil örüntü → ulusal-seri birleştirmesinde her pencere/mod için ayrı katsayı + Fig3-tipi doğrusallık-kontrolü gerekir.
