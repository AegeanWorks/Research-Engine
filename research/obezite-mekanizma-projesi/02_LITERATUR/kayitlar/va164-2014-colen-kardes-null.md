# ÇALIŞMA KAYDI — VA-164 (emzirme zaman-kapısı)

> Kural K1: VERİ bölümü sayılarla dolduruldu. Sibling kaydı — KURAL 3 bayrağı: sibling-null, kovaryat-ayarlı pozitifi ezer. İddia üretmez, ana oturum hükmeder.

---

## KÜNYE
- **Başlık:** Is breast truly best? Estimating the effects of breastfeeding on long-term child health and wellbeing in the United States using sibling comparisons
- **Yazarlar / yıl / dergi:** Colen CG, Ramey DM / 2014 / Soc Sci Med 109:55–65
- **DOI / PMID:** 10.1016/j.socscimed.2014.01.027 / PMID 24698713 (Europe PMC doğrulandı 2026-11-04; PMCID PMC4077166)
- **Tam metne erişildi mi:** evet (PMC yazar sürümü)
- **Supplement okundu mu:** hayır (ek dosya görülmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-subagent (VA-164)

## SINIFLANDIRMA (öneri — ana oturum atar)
- **D kodu:** D-öneri (sibling sabit-etki, within-family) · **Gerekçe:** anne sabit etkileri + diskordant kardeş alt-örneklemi
- **E kodu:** E-öneri · **Gerekçe:** kullanılan doz = herhangi-emzirme (evet/hayır) + süre (hafta) ; insanda ölçülen aralık = ABD NLSY 4–14 yaş ; oran = n/a (gözlemsel)
- **İlgili katman(lar):** L-öneri (SES-seçilim/konfounding katmanı)
- **İlgili hipotez kartı/kartları:** H20-öneri (emzirme zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel pozitifliğin SES-seçilimi açıklaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; NLSY79-Children ABD ulusal prospektif kohortu, 4–14 yaş, 1986–2010 (13 dalga, 24 yıl)
- **n:** toplam 8,237 çocuk / 4,071 anne / 35,572 kişi-yılı ; sibling 7,319 / 3,153 anne / 31,815 ; diskordant 1,773 çocuk / 665 anne / 7,663 kişi-yılı ; grup başına n/a (sürekli maruziyet)
- **Süre:** 4–14 yaş arası tekrarlı ölçümler (kişi başı 1–13 gözlem)
- **Maruziyet / müdahale:** emzirme statüsü (evet/hayır) + süresi (hafta, doğumdan ≤2 yıl içinde prospektif sorulmuş)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** biberonla beslenen kardeşler (within-family); between-modellerde kovaryat-ayarlı biberon grubu
- **Randomizasyon:** yok (gözlemsel + doğal-deney yaklaşımı) · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** 11 sonlanım (BMI, obezite, astım dahil); adiposite için BMI + ≥95p obezite
- **Ölçüm yöntemi:** boy-kilo (görüşmede %64 ölçüm, %33 anne-bildirimi); BMI NLSY personeli CDC büyüme eğrilerine göre
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohort)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** KARMA — herhangi-emzirme (ever/never) + toplam hafta; EKSKLÜZİV vs parsiyel ayrımı YOK (kayıt limitasyonu)
- **SES işleme:** Model 1–2'de çift-zamanlı kovaryat seti (görüşme anı: yıl, yaş, cinsiyet, ırk, medeni durum, bölge, sigorta, hane geliri, anne eğitimi/istihdamı; doğum anı: preterm, doğum sırası, anne yaşı, gelir, eğitim, istihdam, gebelikte sigara/alkol, erken prenatal bakım) + Model 3'te ANNE SABİT ETKİLERİ (gözlenmeyen aile heterojenliği). Motivasyon açık: emzirme ABD'de sosyal-patternli (beyaz/%yüksek-gelir lehine).
- **Sibling tasarımı:** EVET — maternal fixed-effects (Model 3), diskordant kardeşler; yazar uyarısı: FE tahminleri "üst-sınır" (lehe kalan within-aile bias bile varsa null çıktı).

## VERİ  ⟵ *sayılar; yorum yok*

**Tablo 4 — statü (evet/hayır), katsayı (SE) [obezite = logit log-odds]:**

| Sonlanım | Model 1 full (b, SE) | Model 2 sibling (b, SE) | Model 3 within-FE (b, SE) | Kaynak |
|---|---|---|---|---|
| BMI | −0.449*** (0.094), n=33,502 | −0.413*** (0.101), n=30,031 | −0.141 (0.188) ns, n=30,031 | Tablo 4 |
| Obezite | −0.342*** (0.066) | −0.369*** (0.074) | −0.173 (0.164) ns | Tablo 4 |

**Tablo 5 — süre (hafta başına), katsayı (SE):**

| Sonlanım | Model 1 full (b, SE) | Model 2 sibling (b, SE) | Model 3 within-FE (b, SE) | Kaynak |
|---|---|---|---|---|
| BMI | −0.007** (0.002) | −0.007** (0.003) | +0.005 (0.003) ns — İŞARET DÖNDÜ | Tablo 5 |
| Obez (obese) | −0.007** (0.002) | −0.006* (0.002) | +0.001 (0.004) ns — İŞARET DÖNDÜ | Tablo 5 |

- **Dağılım ölçüsü:** SE (parantez içi n = kişi-yılı); SD'ye çevrilmedi (kümeli tekrarlı gözlem)
- **Baz değer (baseline) ve mutlak ölçek:** ham ortalamalar Tablo 3'te (bu kayda sayı çıkarılmadı); FE yorumu: BMI farkı −0.41→−0.14 kg/m² (%66 atenuasyon, yazar metni)
- **Doz–yanıt (K4):** süre-sürekli (hafta); between-modellerde monotonik negatif eğim; within-FE'de eğim SIFIRLANDI/TERSİNE DÖNDÜ (doz-etki yok)
- **Zaman seyri:** 4–14 yaş havuzu; latans/aralıklı sonuçlar kişi-yılı tasarımıyla yakalandı
- **Etki büyüklüğü (standardize):** bildirilmedi; BMI FE katsayısı klinik olarak sıfır (−0.14 kg/m²)
- **Dropout / kayıp veri:** başlangıç 9,101 → analiz 8,237 (%7.4 maruziyet-kayıp + ikiz/üçüz dışlama); kayıp kovaryat MICE (5 veri seti, max %7 bilgi kaybı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (tablo-makale); 11 sonlanımın 10'u between'de anlamlı → within'de HİÇBİRİ anlamlı değil (p<0.05)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aileler-arası emzirme avantajı (BMI −0.45, obezite log-odds −0.34) aile-içi karşılaştırmada yok oldu; süre-etkisi işaret değiştirdi. KURAL 3 bayrağı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Emzirme işe yaramaz" kanıtı değil — FE üst-sınırdır ve within-aile lehe-bias'a rağmen null; nedensel sıfır iddiası RCT'ye (PROBIT) bırakılır.
- **Nedensellik etiketi (K6):** KORELE (between) → NULL (within) · **Gerekçe:** gözlenmeyen aile-SES heterojenliği between-tahmini şişiriyor.
- **Ters nedensellik kontrolü (K7):** kısmen — yazarlar 4 yaş-altını dışlayarak erken-hastalık→emzirememe yolunu kırpmış; within-aile doğum-ağırlığı/preterm farkları lehe kalır (üst-sınır gerekçesi).
- **İnsana çeviri mesafesi:** ABD 1986–2010 NLSY; ölçüm %33 anne-bildirimi; bugünkü formül kompozisyonuna genelleme sınırlı.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Emzirmeye atfedilen uzun-dönem faydaların çoğu, ırk/SES'e göre seçilim baskısından kaynaklanıyor olabilir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** adiposite için between→within çöküşü en temiz gösterim; astım between'de bile ters yöndeydi (ayrı not).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** eksklüzivite ayrımı yok; %33 anne-bildirimli antropometri; within-aile lehe-bias (preterm/doğum sırası) yazarlarca kabul.
- **İstatistik sorunlar:** 11 sonlanım çoklu-test düzeltmesiz; kişi-yılı kümelenmesi SE'leri şişirir (FE SE'leri between'in ~2 katı — güç kaybı, ama nokta tahmin de çöktü).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** belirtilmemiş (kayıtta yok).
- **Tekrarlanabilirlik (K10):** Metzger & McDade 2010 sibling-null ile yön-tutarlı (bu kayda alınmadı, paywall); Evenhouse & Reilly 2005 benzer desen.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: doz-yanıtlı koruyucu emzirme iddiası)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Metzger & McDade 2010 Am J Hum Biol (PMID 19693959, paywall — kütüphane erişimiyle doğrulanmalı); Evenhouse & Reilly 2005 Econ Hum Biol; Der 2006 (zeka-sibling alt-analizi)
- **Açtığı veri açığı:** eksklüziv-ay (exclusive-months) dozuyla sibling-tasarım bir arada yok
