# ÇALIŞMA KAYDI — da Costa 2017, Portekiz NHS göçmen-fazla kilo NULL + ters prevalans (VA-193-K5b karşı-kanıt)

> Arama: Europe PMC REST, `TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no difference" OR "no association" OR reverse)`, `resultType=core`, damga 2026-11-04, dönen sonuç: **hitCount = 370** (başlık/abstract eşleşmesi; göç-odaklı web tamamlayıcısıyla elendi).
> Seçim: atamanın NULL ayağının en güçlüsü — ulusal örneklemde ayarlı göçmen-etkisi tam-null + ham ters prevalans + ara-bant non-monotonikliği (eşik/kompozisyon şüphesi).
> **Kural K1:** Sayılar Tablo 1–3 ve sonuç metnindendir; yazar cümlesi yalnızca "YAZAR İDDİASI"ndadır.

---

## KÜNYE
- **Başlık:** Association between length of residence and overweight among adult immigrants in Portugal: a nationwide cross-sectional study
- **Yazarlar / yıl / dergi:** da Costa LP, Dias SF, Martins MRO / 2017 / BMC Public Health
- **DOI / PMID:** DOI 10.1186/s12889-017-4252-5 / PMID 28407797 / PMCID PMC5390342 (Europe PMC ile doğrulandı, 2026-11-04; `isOpenAccess=Y`)
- **Tam metne erişildi mi:** evet (PMC OA; Tablo 1, 2, 3 + yöntem/sonuç/tartışma okundu)
- **Supplement okundu mu:** hayır (Europe PMC `hasSupplemetaryFiles` kaydı yok; ek okunmadı — sayı alınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-193-K5b (counter-evidence)

## SINIFLANDIRMA
- **D kodu:** D2z (tavan). **Gerekçe:** ulusal temsiliyetli kesitsel N=31.685 ama BMI 2005/06 NHS ÖZ-BİLDİRİMİDİR (yazar-itiraflı) → ölçümlü kohort eşiği sağlanamadı; birey-içi izlem yok.
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = kalış-süresi bantları (<4y referans → ≥15y) ; insanda ölçülen aralık = medyan 19 yıl (0–76 yıl) ; oran = ~4 kat süre penceresi (bantlar arası)
- **İlgili katman(lar):** L1 (fenotip — BMI/fazla-kilo), L9 (göç/maruziyet)
- **İlgili hipotez kartı/kartları:** (kart dizini okunmadı — sentez atar; aday: yakınsama-seviyesi / yakınsama-hızı kartları)
- **Rakip model bağlantısı:** M-DEV (göç doğal deneyi: native referans + yeni-gelen referanslı süre modeli)

## TASARIM
- **Model sistemi:** insan popülasyonu; Portekiz 4. NHS 2005–2006 (Azor + Madeira dahil ulusal temsil); ≥19 yaş yetişkin; göçmen tanımı = ülke-doğumu (BİRİNCİ kuşak; ikinci kuşak YOK)
- **n:** toplam **31.685** (native 30.238 / göçmen 1.447) ; kalış bantları <4y **245** / 5–9y **197** / 10–14y **140** / ≥15y **~865** (baskıda "31,103" BASIM HATASI — toplam 1.447 eksi diğer bantlar 582'den türetildi) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** kesitsel (tek dalga 2005/06); maruziyet geriye-dönük kalış-yılı
- **Maruziyet / müdahale:** (Model 1) göçmen statüsü (native referans) ; (Model 2) kalış bandı (<4y referans) ; kovaryatlar: yaş, cinsiyet, medeni durum, eğitim, iş, sigara, köken-bölge (Avrupa/Afrika/Amerika-Asya)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ÇİFT referans: (i) nativeler ; (ii) yeni-gelenler (<4y) ; diyet/aktivite ölçülmedi
- **Randomizasyon:** yok · **Körleme:** yok (gözlemsel)
- **Birincil sonlanım (önceden belirlenmiş):** fazla-kilo (BMI ≥25, ikili); ön-kayıt yok (K9 — sonlanım kayması değerlendirilemez)
- **Ölçüm yöntemi:** öz-bildirim boy/kilo → BMI; WHO kesimleri (pre-obez 25–29.9, obez ≥30); tartı/DXA yok
- **Kayıt (registry) no ve protokol uyumu:** (K9) registry yok; NHS standart anket protokolü; güvenilmez BMI (≤12.6 / ≥39.3, n=292, ~%0.9) dışlandı

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] uygulanamaz (insan)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan popülasyonu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Fazla-kilo prevalansı | native %52.8 (%95 CI 52.2–53.4), n=30.238 | göçmen %44.9 (%95 CI 42.3–47.5), n=1.447 | −7.9 pp | −%15 | CI'lar örtüşmez | Tablo 1 + metin |
| Göçmen-etkisi (HAM) | native referans | OR 0.729 | — | −%27 odds | %95 CI 0.724–0.733 | Tablo 3 Model 1 ham |
| Göçmen-etkisi (AYARLI) | native referans | OR 1.004 | — | ~0 | %95 CI 0.998–1.010, ANLAMSIZ† | Tablo 3 Model 1 ayarlı |
| Kalış ≥15y vs <4y (HAM) | <4y referans | OR 1.599 | — | +%60 | %95 CI 1.575–1.624 | Tablo 3 Model 2 ham |
| Kalış ≥15y vs <4y (AYARLI) | <4y referans | OR 1.274 | — | +%27 | %95 CI 1.250–1.299 | Tablo 3 Model 2 ayarlı |
| Kalış 10–14y vs <4y (AYARLI) | <4y referans | OR 0.995 | — | ~0 | %95 CI 0.970–1.022, ANLAMSIZ† | Tablo 3 Model 2 ayarlı |
| Kalış 5–9y vs <4y (AYARLI) | <4y referans (ham 1.016 ns) | OR 0.785 | — | −%22 (TERS) | %95 CI 0.767–0.803 | Tablo 3 Model 2 ayarlı |
| Bant prevalansı <4y → ≥15y | <4y %37.5 (31.4–43.6) | ≥15y %48.8 (48.2–49.4) | +11.3 pp | +%30 | tanımlayıcı | Tablo 2 |
| Köken kompozisyonu (<4y → ≥15y) | Amerika/Asya %54.8 → %11.1 | Afrika %18.5 → %66.5 | dalga kayması | — | tanımlayıcı | Tablo 2 |

- **Dağılım ölçüsü:** % (prevalans) + %95 CI (OR); SD/SEM yok ← çeviri gerekmedi
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Native baz %52.8 (yüksek-baz tavanı — göçmen altta kalır); <4y baz %37.5.
- **Doz–yanıt (K4):** 4 bant; MONOTONİK DEĞİL — ham monoton artan iken ayarlıda 5–9y bandı referansın ALTINA iner (0.785), 10–14y null (0.995), yalnızca ≥15y pozitif (1.274) → eşik-görünümü.
- **Zaman seyri:** tek-nokta (hız yok); medyan kalış 19y.
- **Etki büyüklüğü (standardize):** ayarlı göçmen-etkisi ~0 (null); ≥15y etkisi +%27 odds (küçük-orta).
- **Dropout / kayıp veri:** güvenilmez BMI n=292 dışlandı (~%0.9); eksik-bilgiler dışlandı (oran verilmedi); ITT/per-protocol uygulanamaz (kesitsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (figürsüz makale); Tablo 2 ≥15y n'i baskıda "31,103" (basım hatası; türetme ~865 yukarıda).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) Ayarlı genel göçmen-etkisi TAM-NULL (OR 1.004, CI 0.998–1.010) → "göçmenlik" tek başına fazla-kilo öngörmez. (ii) Ham prevalans TERS: göçmenler nativelerden 7.9 pp leaner. (iii) Süre gradyanı yalnızca ≥15y bandında + ara bant non-monotonik (5–9y ayarlı OR<1) → doğrusal yakınsama yok, eşik-görünümü. (iv) Köken kompozisyonu bantlarla KAYAR (Afrika %18.5→%66.5) → süre gradyanı farklı varış-dalgalarının karşılaştırmasıdır; birey-içi yakınsama kanıtı değildir (kohort-kompozisyon karışması).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Yakınsama HIZINI göstermiyor (kesitsel; birey-içi yok). İkinci-kuşak/gençlik dezavantajını göstermiyor (tanım ülke-doğumu; ≥19 yaş; kuşak bandı yok). Diyet mekanizmasını göstermiyor (ölçülmedi).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesitsel + öz-bildirim; süre-maruziyeti varış-kohortuyla karışık; seçim modellenmedi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — YOK: sağlıklı-göçmen seçilimi ve salmon bias ayrıştırılmadı.
- **İnsana çeviri mesafesi:** Doğrudan insan; evren Portekiz 2005/06 (tarihli — yazar-itiraf); yaş bantları 20–24 … ≥65.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Nativelerde prevalans daha yüksek; ≥15y kalış fazla-kiloyla ilişkili; diyet-akkültürasyonun rolü gelecekte önemli olabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** ≥15y ilişkisi var, ama (i) genel göçmen-etkisi null, (ii) ara-bant non-monotonikliği ve (iii) köken-kompozisyon kayması tartışılmıyor → "yakınsama" okuması verinin taşıdığından güçlü.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) ÖZ-BİLDİRİM boy/kilo (etnik-farklı yanlılık bilinmiyor). (2) Kesitsel (hız yok). (3) İkinci kuşak yok. (4) Diyet/aktivite ölçülmedi (yazar-itiraf). (5) 2005/06 verisi tarihli (yazar-itiraf).
- **İstatistik sorunları:** OR CI'ları şüpheli DAR (±0.006 — ağırlıklandırma/etkin-n detayı yöntemde belirsiz); çoklu bant karşılaştırması düzeltmesiz; dalga/kompozisyon karışması modellenmedi; Tablo 2 basım hatası ("31,103").
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** makalede fon beyanı bu kayda alınmadı → **kontrol edilmedi, açık bırakıldı**.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıt değil; yön, İspanya/Hollanda null-bulgularıyla (metin-içi atıf) uyumlu-yönde.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no yazılmadı — deftere dokunma yasağı) Eşik-görünümlü süre-ilişkisi (yalnızca ≥15y).
- **Bu çalışmanın zayıflattığı iddia(lar):** "Göçmenler ev-sahibi seviyesine monoton yakınsar" (ayarlı null + ara-bant tersliği) + "ham süre gradyanı birey-içi yakınsamadır" (kompozisyon kayması) + "genel göçmen fazla-kilo dezavantajı" (ham ters prevalans).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (1) Goel MS et al. 2004, JAMA 292:2860–2867, DOI 10.1001/jama.292.23.2860, PMID 15598917 — ABD süre-etkisi klasiği. (2) Kaushal N. 2009, Health Econ 18:291–303, DOI 10.1002/hec.1368 — akkültürasyon adversitesi. (3) Oza-Frank R et al. 2010, Public Health Nutr 13:868–875, DOI 10.1017/S1368980009992084 — varış-yaşı × süre. (4) Kaplan MS et al. 2004, Am J Prev Med 27:323–326 — Hispanik süre-obezitesi.
- **Açtığı veri açığı:** ölçümlü (klinik) + ikinci-kuşak + varış-dalgası kontrollü boyuna göç kohortu (VA-193 hedefi; bu turda bulunamadı).
