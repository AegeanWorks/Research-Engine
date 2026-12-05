# ÇALIŞMA KAYDI — VA-164 K5-kardeş-null (T454 ALEHTE)

> T454 · VA-164 · K5 ALEHTE · Aleyhte arama dizesi (2010–2026): breastfeeding sibling fixed-effects null obesity (PROBIT OR sibling OR within-family)
> Kural K1: VERİ sayılarla dolduruldu. Tam-metin PMC + Tablo 3/4/5 + Supplement listesi okundu. Abstract kullanılmadı.
> Neden ALEYHTE (açık): Emzirmenin çocukluk obezitesine karşı koruyucu olduğu iddiasını zayıflatır — aileler-arası anlamlı koruma (BMI −0.41, obezite OR~0.71) kardeş sabit-etkide sıfıra söner (BMI −0.14 ns, obezite log-odds −0.17 ns, süre-etkisi işaret döndürür).

---

## KÜNYE
- **Başlık:** Is breast truly best? Estimating the effects of breastfeeding on long-term child health and wellbeing in the United States using sibling comparisons
- **Yazarlar / yıl / dergi:** Colen CG, Ramey DM / 2014 / Soc Sci Med 109:55–65
- **DOI / PMID:** 10.1016/j.socscimed.2014.01.027 / PMID 24698713 / PMCID PMC4077166
- **Tam metne erişildi mi:** evet (PMC yazar-sürümü tam-metin: Methods + Results + Tablo 1–5 + Discussion)
- **Supplement okundu mu:** evet (PMC'de 6 ek dosya listelendi: NIHMS582421-supplement-01..06.xlsx; adiposite için ek tahmin yok — nihai hüküm ana Tablo 4/5)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T454

## SINIFLANDIRMA
- **D kodu:** D3 (insan gözlemsel kohort + sibling fixed-effects doğal-deney) · **Gerekçe:** 24 yıllık panelde anne sabit-etkisi, within-family karşılaştırma
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = herhangi-emzirme (evet/hayır) + süre (hafta, prospektif) ; insanda ölçülen aralık = ABD NLSY-Children 4–14 yaş, 1986–2010 ; oran = n/a (gözlemsel gerçek-doz)
- **İlgili katman(lar):** L1 (organizma adiposite: BMI + ≥95p obezite) + SES-seçilim/konfounding katmanı
- **İlgili hipotez kartı/kartları:** H20 (emzirme zaman-kapısı) — K5 aleyhte cephesi
- **Rakip model bağlantısı:** M-OBS (gözlemsel emzirme-koruması → aile-SES seçilimi açıklaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; NLSY79-Children ABD ulusal prospektif kohortu, 4–14 yaş, 1986–2010, 13 dalga
- **n:** toplam 8,237 çocuk / 4,071 anne / 35,572 kişi-yılı ; sibling 7,319 / 3,153 anne / 31,815 kişi-yılı ; diskordant 1,773 çocuk / 665 anne / 7,663 kişi-yılı ; **biyolojik replikat** n/a (gözlemsel) / teknik replikat n/a
- **Süre:** 4–14 yaş tekrarlı ölçüm (kişi başı 1–13 gözlem)
- **Maruziyet / müdahale:** emzirme statüsü (ever/never, doğumdan ≤2 yıl içinde sorulmuş) + süresi (hafta, sürekli)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** biberonla beslenenler (between); farklı-beslenen kardeş (within-FE, anne kendi kontrolü)
- **Randomizasyon:** yok (gözlemsel + sibling doğal-deney) · **Körleme:** katılımcı n/a / uygulayıcı n/a / analiz n/a
- **Birincil sonlanım (önceden belirlenmiş):** 11 sonlanım; adiposite için BMI (kg/m²) + obezite (BMI ≥95p, CDC)
- **Ölçüm yöntemi:** boy-kilo (%64 görüşmeci ölçümü, %33 anne-bildirimi, %2.8 çocuk-bildirimi); BMI NLSY personeli CDC yaş-cinsiyet eğrilerine göre
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohort; üç-model analiz planı Methods'ta tanımlı, K9 kayma yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — n/a (insan)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — n/a
- [ ] Sükroz/nişasta eşlenmiş — n/a
- [ ] Termonötralite belirtilmiş (___ °C) — n/a
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — n/a
- [ ] Barındırma (tekli/çoklu) belirtilmiş — n/a
- [ ] Her iki cinsiyet — evet (kız %48.9, erkek %51.1; cinsiyet kovaryatı)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — n/a
- [ ] Serum tipi/konsantrasyonu ___ — n/a
- [ ] O₂ gerilimi ___ % — n/a
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — n/a
- [ ] Hücre hattı + pasaj no ___ — n/a
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — n/a

## VERİ  ⟵ *sayılar; yorum yok*

**Tablo 3 — ham ortalamalar (kişi-yılı n parantezde):**

| Sonlanım | Kontrol (biberon) | Müdahale (emzirme) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI full | 18.55 (17,984) | 17.83 (15,518) | −0.72 | −%3.9 | p<0.001 | Tablo 3 |
| BMI sibling | 18.47 (16,120) | 17.78 (13,911) | −0.69 | −%3.7 | p<0.001 | Tablo 3 |
| BMI diskordant | 18.59 (3,733) | 18.40 (3,471) | −0.19 | −%1.0 | ns | Tablo 3 |
| Obezite % full | %17.38 (17,984) | %11.91 (15,518) | −5.47 puan | −%31 relatif | p<0.001 | Tablo 3 |
| Obezite % sibling | %17.03 (16,120) | %11.63 (13,911) | −5.40 puan | −%32 relatif | p<0.001 | Tablo 3 |
| Obezite % diskordant | %18.14 (3,733) | %16.36 (3,471) | −1.78 puan | −%10 relatif | ns | Tablo 3 |

**Tablo 4 — statü (evet/hayır) regresyon katsayısı b (SE) [obezite = logit log-odds]:**

| Sonlanım | Kontrol | Müdahale (b, SE) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI Model 1 full (33,502 kişi-yılı) | referans 0 | b −0.449 (0.094) | −0.449 kg/m² | — | p<0.001 | Tablo 4 |
| BMI Model 2 sibling (30,031) | referans 0 | b −0.413 (0.101) | −0.413 | — | p<0.001 | Tablo 4 |
| BMI Model 3 within-FE (30,031) | referans 0 | b −0.141 (0.188) | −0.141 | %66 atenuasyon | ns (p>0.05) | Tablo 4 + metin |
| Obezite Model 1 full | referans 0 | b −0.342 (0.066) | log-odds −0.342 (OR~0.71) | — | p<0.001 | Tablo 4 |
| Obezite Model 2 sibling | referans 0 | b −0.369 (0.074) | log-odds −0.369 (OR~0.69) | — | p<0.001 | Tablo 4 |
| Obezite Model 3 within-FE | referans 0 | b −0.173 (0.164) | log-odds −0.173 (OR~0.84) | ~%53 atenuasyon | ns | Tablo 4 |

**Tablo 5 — süre (hafta başına) b (SE):**

| Sonlanım | Kontrol | Müdahale (b, SE) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI Model 1 full | referans 0 | −0.007 (0.002) | −0.007/hafta | — | p<0.01 | Tablo 5 |
| BMI Model 2 sibling | referans 0 | −0.007 (0.003) | −0.007/hafta | — | p<0.01 | Tablo 5 |
| BMI Model 3 within-FE | referans 0 | +0.005 (0.003) | +0.005/hafta — İŞARET DÖNDÜ | — | ns | Tablo 5 + metin |
| Obez Model 1 full | referans 0 | −0.007 (0.002) | −0.007/hafta | — | p<0.01 | Tablo 5 |
| Obez Model 2 sibling | referans 0 | −0.006 (0.002) | −0.006/hafta | — | p<0.05 | Tablo 5 |
| Obez Model 3 within-FE | referans 0 | +0.001 (0.004) | +0.001/hafta — İŞARET DÖNDÜ | — | ns | Tablo 5 + metin |

- **Dağılım ölçüsü:** SE (n = kişi-yılı); SD'ye çevrilmedi (kümeli tekrarlı gözlem)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) ham BMI ~18.5, obezite %17.4 (biberon-full); FE BMI farkı yalnızca −0.14 kg/m² (klinik sıfır)
- **Doz–yanıt (K4):** 2 seviye değil sürekli-hafta; between'de monoton negatif eğim; within-FE'de eğim SIFIRLANDI/TERSİNE DÖNDÜ (doz-etki yok)
- **Zaman seyri:** 4–14 yaş havuzu; latans/aralıklı sonuç kişi-yılı tasarımıyla yakalandı
- **Etki büyüklüğü (standardize):** bildirilmedi; BMI −0.14 kg/m² klinik-sıfır; obezite OR~0.84 ns
- **Dropout / kayıp veri:** başlangıç 9,101 → analiz 8,237 (%7.4 maruziyet-kayıp + 99 ikiz-seti dışlama); kovaryat-kayıp MICE 5 veri-seti (max %7)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (tablo-makale); 11 sonlanımın 10'u between'de anlamlı → within-FE'de HİÇBİRİ p<0.05 değil (metin + Tablo 4/5)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aileler-arası emzirme avantajı (BMI −0.45, obezite log-odds −0.34) anne sabit-etkide çöktü (BMI −0.14 ns, obezite −0.17 ns); süre-etkisi işaret değiştirdi (+0.005 / +0.001 ns). Diskordant ham fark da ns (−0.19 kg/m², −1.78 puan).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Emzirme etkisizdir" nedensel-sıfır kanıtı değil — FE yazarlarca üst-sınırdır (within-aile lehe-bias'a rağmen null); eksklüzivite ayrımı yok (ever/never + hafta).
- **Nedensellik etiketi (K6):** KORELE (between) → NULL (within) · **Gerekçe:** gözlenmeyen aile-SES heterojenliği between-tahmini şişiriyor; FE'de nokta-tahmin çöktü + SE ~2 katına çıktı ama çöküş güç-kaybıyla açıklanamaz.
- **Ters nedensellik kontrolü (K7):** kısmen — 4 yaş-altı dışlanarak erken-hastalık→emzirememe yolu kırpılmış; within-aile preterm/doğum-sırası farkları lehe kalır (üst-sınır gerekçesi).
- **İnsana çeviri mesafesi:** ABD 1986–2010 NLSY; %33 anne-bildirimli antropometri; bugünkü formül kompozisyonuna genelleme sınırlı; doğrudan insan verisi.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Emzirmeye atfedilen uzun-dönem faydaların çoğu, ırk/SES'e göre seçilim baskısından kaynaklanıyor olabilir; within-family karşılaştırmada 11 sonlanımın 10'unda etki dramatik azalır ve anlamlılığını yitirir."
- **Veriyle uyumlu mu:** evet / **Fark nerede:** adiposite için between→within çöküşü en temiz gösterim (BMI %66, obezite ~%53 atenuasyon + sürede işaret-dönüşü); astım between'de bile ters yöndeydi (ayrı not).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** eksklüziv vs parsiyel ayrımı yok; %33 anne-bildirimli antropometri; within-aile lehe-bias (preterm/doğum sırası) yazarlarca kabul; NLSY-Children güncel ABD'yi temsil etmez (1979 kohortunun çocukları).
- **İstatistik sorunları:** 11 sonlanım çoklu-test düzeltmesiz; kişi-yılı kümelenmesi FE SE'leri ~2 kat şişirir (güç-kaybı, ama nokta-tahmin çöküşü birincil); zaman×emzirme etkileşimi ns (duyarlılık analizi).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** R24-HD058484 (NICHD, Ohio State IPR); sanayi fonu yok.
- **Tekrarlanabilirlik (K10):** Yön-tutarlı: Hawkins 2019 CENTURY sibling-FE OR 0.80→0.97 ns; PROBIT RCT adiposite-null (Kramer 2007); Evenhouse 2005 benzer desen.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial null — tek-başına pozitif iddia üretmez; hüküm ana oturumun).
- **Bu çalışmanın zayıflattığı iddia(lar):** "Emzirme (başlatma + daha uzun süre) çocukluk BMI/obezitesine karşı doz-yanıtlı koruyucudur" iddiası — statü-FE null + süre-FE işaret-dönüşü + diskordant ham-null bu iddiayı zayıflatır.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hawkins et al. 2019 Childhood Obesity (PMID 30883194, sibling-FE tekrar); Metzger & McDade 2010 Am J Hum Biol (PMID 19693959); Gillman et al. 2006 Epidemiology within-family (PMID 16357604); PROBIT Kramer adiposite 6-yaş (Cluster-RCT kontrastı).
- **Açtığı veri açığı:** eksklüziv-ay (exclusive-months) dozuyla sibling-FE bir arada yok.
