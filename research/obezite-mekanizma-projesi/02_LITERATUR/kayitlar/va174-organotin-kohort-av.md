# VA-174 İnsan Organotin-Adiposite Kohortu — tek arama-dizesi (kohort-varlık)

## KÜNYE
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-174 kohort
- **Kapsam:** TEK arama-dizesi görevi; insan organotin-adiposite kohortu var mı? Maruziyet-matrisi + adiposite-ölçümü + tasarım-yönü üçlüsünü taşıyan adaylar Fig/Tab düzeyinde arandı.
- **Kurallar:** Figür/supplement, asla abstract (K1). K8 mutlak + baz + tasarım-yönü. Erişilemeyen bulgu TASLAK (iddia üretmez) + K12f tavanı.
- **Kesitsel≠prospektif kuralı:** Kesitsel-ilişki kohort-kanıtı DEĞİLDİR; kesitsel bulgu ayrı-satırda tutuldu, kohort-sütununa taşınmadı.
- **Omurga kilidi:** T258 omurga makaleleri (TBT-RXR/PPAR-mekanizma) YENİDEN OKUNMADI; zincir onlara varırsa mevcut iddia-no'ya bağlanır, yeni çıkarım yazılmadı.

## SINIFLANDIRMA
- **D kodu:** D0 (gözlemsel insan kohortu; doz/müdahale yok — prospektif izlem, ağırlıklı regresyon).
- **E kodu:** E1 · **Gerekçe:** maruziyet plasenta GC/MS ölçümü (LOQ'lar belli, Tab 2) + sonlanım terazi/boy ölçümü (ağırlık/boy/PI, Tab 1/3/4); öz-bildirim yok.
- **İlgili katman(lar):** L1 (fenotip: bebek ağırlık/boy/PI ve büyüme-hızı 0–18 ay) + gelişimsel-programlama penceresi (prenatal maruziyet → postnatal büyüme).
- **İlgili hipotez kartı/kartları:** H13 (VA-174 altoturumu; prenatal obesojen-maruziyet → erken adiposite).
- **Rakip model bağlantısı:** M-ÇEVRE içinde obesojen kolu; bu kayıt model testi değil, insan-kohort varlık taramasıdır.

## TASARIM
- **Sorgu (Europe PMC REST):** `TITLE_ABS:(organotin OR tributyltin OR TBT OR triphenyltin) AND TITLE_ABS:(obesity OR BMI OR adiposity OR "body weight" OR cohort OR prospective)`
- **Tarihler:** Sorgu çalıştırma 2026-11-04; Europe PMC `resultType=core`, `pageSize=100`, 3 sayfa.
- **Dönen / dahil:** dönen = 251 (hitCount=251); başlık-düzeyi taranan = 251 (sayfa-1: 100, sayfa-2: 100, sayfa-3: 51); Fig/Tab düzeyinde okunan = 1 (PMCID PMC4061538, OA); üçlüyü taşıyan = 1 (PMID 24899383). Bulunamadı kaydı DEĞİL — tek kohort bulundu.
  - TBT kısaltma-homonymi notu: dönenlerin çoğu TBT = Temperament-Based Therapy / Tibial Bone Transport / Trabecular Bone Texture, TBT = tüberküloz-ilaç karaciğer-hasarı kohortu, kemik-OA kohortları; başlıkta organotin YOK → elendi.
  - Aynı plasenta-bankasından adiposite-dışı sonuç: PMID 23520400 (Rantakokko vd. Hum Reprod 2013, n=280 Danimarka+Finlandiya, sonlanım kriptorşidizm/hormon) — maruziyet-matrisi VAR ama adiposite-ölçümü YOK → üçlüye girmez, ayrı-satırda tutuldu, kohort-sütununa taşınmadı.
  - Maruziyet-yalnızı: PMID 27621089 (duplicate-diet TBT) ve PMID 16807202 (Finlandiya market-sepeti) — adiposite-ölçümü YOK → elendi.
- **PMID doğrulama (Europe PMC REST):** `EXT_ID:24899383` → hitCount=1 (PMID 24899383, PMCID PMC4061538, DOI 10.1186/1476-069X-13-45, isOpenAccess=Y, inPMC=Y, hasPDF=Y, hasSuppl=N); pubTypeList `Journal Article` + `Research Support`; `Retraction` / `Retracted Publication` tipi YOK; geri-çekilme notu arandı — Europe PMC kaydında ve PubMed aramasında geri-çekilme işareti bulunamadı.
- **Omurga zinciri:** T258 (TBT-RXR/PPAR-mekanizma) bu kayıtta açılmadı; Rantakokko Discussion'daki PPAR-gamma/RXR atıfları mevcut iddia-no'ya bağlanır, yeni çıkarım yazılmadı.

## VERİ ⟵ *sayılar buraya; yorum yok; abstract-taşınmadı (K1)*

| Aday (PMID) | Fig/Tab (okunan) | Maruziyet-matrisi + adiposite-ölçümü + tasarım-yönü üçlüsü | Kesitsel-satır (ayrı; kohort-sütununa taşınmaz) |
|---|---|---|---|
| Rantakokko vd. 2014, PMID 24899383 (OA; PMC4061538 tam-metin okundu: Tab 1–4 + Methods) | Tab 1 (popülasyon, N/medyan/2.5–97.5) + Tab 2 (plasenta OTC, ng/g fw) + Tab 3 (ağırlık/boy-kazanımı, ağırlıklı lineer regresyon β %95 CI p) + Tab 4 (PI, ağırlıklı regresyon) + Methods (GC/MS, LOQ, ağırlıklandırma) | VAR: prospektif Finlandiya kohortu (Turku 1997–1999 doğumları; iç-içe kriptorşidizm örneklemi 55 sağlıklı + 55 kriptorşidili, toplam kohorttan ağırlıklandırma 121/55 ve 5677/55); maruziyet = plasenta MBT/DBT/TBT/TPhT (GC/MS); sonlanım = doğum/3-ay/18-ay ağırlık + boy + PI (kg/m³) ve kazanım-hızları (kg/hafta, cm/hafta); yön = prenatal-maruziyet → postnatal-büyüme | YOK (bu adayda kesitsel-analiz kohort sayılmadı; ağırlıklı prospektif model esas alındı) |
| Rantakokko vd. 2013, PMID 23520400 (aynı laboratuvar/banka) | Fig/Tab açılmadı (sonlanım adiposite DEĞİL) | YOK: maruziyet-matrisi VAR (plasenta OTC) ama adiposite-ölçümü YOK (sonlanım kriptorşidizm + reprodüktif hormon) → üçlü TAMAMLANMAZ | Ayrı-satır: kriptorşidizm-ilişkisi bu kaydın kohort-sütununa taşınmadı |
| 27621089 / 16807202 + TBT-homonymleri | Fig/Tab açılmadı | YOK: maruziyet-yalnızı veya organotin-dışı (TBT = terapi/kemik-kısaltması) → üçlü YOK | — |

- **Tab 1 bazları (N, medyan, 2.5–97.5):** maternal yaş 28.2 (21.0–40.0); gebelik BMI 22.8 (17.9–34.7); diyabet 9/100; sigara 17/93; parite 60/38/12; gestasyon 280 gün (256, 295); WGA −%0.90 (−22.5, 22.6); prematüre 4; doğum-ağırlık 3.59 kg (2.72, 4.52); 3-ay 6.48 (5.27, 7.97); 18-ay 12.0 (9.91, 14.0); doğum-boy 51.0 cm (47.8, 55.0); 3-ay 62.3 (57.4, 65.1); 18-ay 84.0 (79.7, 88.7); PI doğum 26.5 (21.9, 32.0); 3-ay 27.1 (22.5, 32.9); 18-ay 20.1 (16.8, 23.3). Kaynak Tab 1.
- **Tab 2 OTC dağılımı (ng/g fw; <LOQ/2 ile):** MBT <%90 LOQ-altı, ort 0.06 medyan 0.05 (0.05–0.18); DBT %35 LOQ-altı, ort 0.14 medyan 0.12 (0.05–0.36); TBT %1.0 LOQ-altı, ort 0.32 medyan 0.18 (0.03–1.2); TPhT %57 LOQ-altı, ort 0.05 medyan 0.01 (0.01–0.31); toplam-OTC ort 0.56 medyan 0.39 (0.14–1.8). LOQ: MBT/DBT 0.1, TBT/TPhT 0.02. Kaynak Tab 2 + Methods.
- **Tab 3 ağırlık-kazanımı 0–3 ay (ayarlı; kovaryet: maternal-yaş + gebelik-BMI + diyabet + sigara + WGA):** DBT <0.10 N31 0.220 ref; 0.10–0.14 N30 0.222 β 0.016 (−0.011, 0.044) p=0.23; ≥0.15 N41 0.230 β 0.021 (0.000, 0.043) p=0.054. TBT <0.10 N31 0.224 ref; 0.10–0.4 N39 0.217 β 0.005 (−0.018, 0.029) p=0.64; >0.4 N32 0.235 β 0.024 (0.003, 0.044) p=0.024. TPhT <0.02 N60 0.227 ref; ≥0.02 N42 0.220 β 0.005 (−0.016, 0.027) p=0.62. Toplam <0.25 N26 0.220 ref; 0.25–0.50 N31 0.228 β 0.025 (−0.002, 0.052) p=0.065; >0.50 N45 0.225 β 0.018 (−0.001, 0.037) p=0.062. 3–18 ay ağırlık-kazanımı tümünde null (örn. TBT-yüksek −0.011 (−0.024, 0.003) p=0.12). Boy-kazanımı 0–3 ay null; 3–18 ay TBT-orta −0.025 (−0.048, −0.001) p=0.042 (monoton DEĞİL; yüksek −0.014 p=0.22). Kaynak Tab 3.
- **Tab 4 PI (ayarlı):** PI-doğum DBT <0.10 N33 26.8 ref; 0.10–0.14 26.0 β −1.46 (−2.56, −0.35) p=0.010; ≥0.15 27.4 β −0.45 p=0.43 (monoton DEĞİL). TBT <0.10 26.5 ref; 0.10–0.39 26.6 β −1.36 (−2.90, 0.18) p=0.084; ≥0.40 27.5 β −0.26 p=0.71. PI 3-ay/18-ay null (DBT-orta 3-ay −1.35 p=0.063; 18-ay −0.79/−0.93 p>0.09). Ham-analizde PI-anlamlılık YOK (metin). Kaynak Tab 4 + Results-metin.
- **Dağılım ölçüsü:** Tab 3/4 β %95 CI + p; Tab 1/2 medyan + 2.5–97.5 persentil; SD/SEM Tab 1–4'te YOK (persentil-aralık esas).
- **Baz değer ve mutlak ölçek (K8):** K8 KAPANDI (üçlü için): baz OTC (Tab 2 medyan/aralık) + baz antropometri (Tab 1) + referans-kategori mutlak ortalamaları (Tab 3 kg/hafta, Tab 4 kg/m³) + β mutlak-fark CI ile verildi. Sınır: MBT/TPhT'de %90/%57 LOQ-altı → LOQ/2 ikamesi (Tab 2 dipnotu); mutlak-TBT bazı sağlam (%99 >LOQ).
- **Doz-yanıt (K4):** Monoton doz-yanıt YOK. TBT 0–3 ay ağırlık-kazanımı yüksek-vs-düşük anlamlı ama orta-kategori null (0.005 p=0.64); DBT/toplam sınırda (p=0.054/0.062/0.065) ve monoton DEĞİL; PI'de DBT-orta anlamlı ama yüksek null. K4 AÇIK-bırakıldı.
- **Zaman seyri:** 0–3 ay TBT-sinyali VAR (p=0.024), 3–18 ay YOK (tüm p>0.11); PI-doğum/3-ay/18-ay kalıcı-ilişki YOK. Zaman-tutarlılığı YOK.
- **Dropout / kayıp veri:** doğum N=110, 3-ay N=107, 18-ay N=91 (Tab 1/3/4 N'leri); emzirme-indeksi yalnız 80/110'da mevcut (ek-model); TEQ-karıştırıcı ek-modelde log-toplam-TEQ kovaryeti; kayıp-atıf yöntemi bildirilmedi.
- **Raporlanan ama tabloda olmayan:** sağlıklı-erkek-altgrup (n=55) TBT-ağırlık p=0.086'ya zayıflar (metin); emzirme-indeksli ve TEQ-ayarlı ek-modeller sonucu değiştirmedi (metin-cümlesi, sayı-tablo YOK); dioksin/PCB-Spearman TBT-TEQ korelasyonu sayı-tablo YOK.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu sorgu-izde insan organotin-adiposite kohortu TEK adayda bulunur (Rantakokko 2014): plasenta-TBT >0.4 ng/g fw, 0–3 ay ağırlık-kazanımında +0.024 kg/hafta (~+24 g/hafta, ~3 ayda ~+290 g) daha hızlıdır (p=0.024, ayarlı). Bunun dışında ağırlık/boy/PI'da kalıcı-monoton ilişki YOK (3–18 ay null, PI null, K4 monoton DEĞİL).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Tek 0–3 ay sinyali ≠ kalıcı obesojen-programlama (3–18 ay ve PI null); (ii) DBT-orta PI-doğum −1.46 tek-hücresi ≠ sistematik DBT-etkisi (yüksek-kategori null); (iii) TBT-orta boy-kazanımı −0.025 tek-hücresi ≠ sistematik boy-kısalması (yüksek null); (iv) 23520400 kriptorşidizm-sonlanımı ≠ adiposite-kohortu (ayrı-satırda tutuldu); (v) Hayvan-TBT-RXR/PPAR dozu insana taşınmadı (T258 kilidi).
- **Nedensellik etiketi (K6):** KORELE (zayıf-tek-pencere korelasyonu) · **Gerekçe:** prospektif yön VAR (prenatal-maruziyet → postnatal-büyüme) ama tek-zaman-sinyali + monotonluk YOK + küçük-n (110/91) + LOQ-ikamesi + rezidüel balık-diyet/TEQ karıştırıcısı; nedensellik vermez.
- **Ters nedensellik kontrolü (K7):** Yön-güvencesi kısmi: maruziyet doğumda (plasenta) ölçüldü, sonlanım sonra (0–3/18 ay) → ters-nedensellik düşük; AMA postnatal-maruziyet/ emzirme-balığı ve ortak-kaynak (balık → OTC + dioksin/PCB) karıştırıcısı ek-modellerle yoklandı (sonuç-değişmedi cümlesi) — tam ayrıştırma YOK.
- **İnsana çeviri mesafesi:** Doğrudan insan (Finlandiya 1997–1999 erkek-bebekler, iç-içe kriptorşidizm-ağırlıklı örneklem); genelleme-sınırı: yalnız-erkek + küçük-n + tarihsel-maruziyet (TBT-yasağı öncesi) + 18-ay-sonrası adiposite-rebound takibi YOK.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Rantakokko vd.: "Artan plasenta-TBT ile 0–3 ay ağırlık-kazanımı artma-eğilimindedir; ancak hayvan-deneylerindeki obesojenik dozlar katlarca yüksektir ve örneklem sınırlıdır — ihtiyatla yorumlanmalıdır." (Abstract Conclusions + Discussion; Fig-sayıları yukarıdaki VERİ-satırıyla sınırlıdır).
- Bu kaydın iddiası YOKTUR (tek-sinyal + tavan kaydıdır; yazar-ihtiyatı aynen taşındı).

## ZAYIFLIKLAR
- Küçük-n (110 doğum, 91 18-ay) + iç-içe vaka-kontrol ağırlıklandırması (121/55 ve 5677/55) → ağırlıklı-genel-lineer-model varsayımına bağımlı.
- MBT %90 + TPhT %57 + DBT %35 LOQ-altı → LOQ/2 ikamesi; TBT-dışı OTC kolları K8-zayıf.
- Çoklu-karşılaştırma: Tab 3/4'te çok-hücre p'leri; tek p=0.024 + tek p=0.042 + tek p=0.010 monoton-dışı → şişme-riski (düzeltme YOK).
- Kayıp-veri: 18-ay %17 kayıp + emzirme-indeksi 30/110 eksik; atıf-yöntemi bildirilmedi.
- Sorgu yalnızca TITLE_ABS kesişimidir; başlık-dışı organotin-kohortları bu izde yakalanamaz (kapsam-sınırı).
- T258 omurgası kilitli olduğu için RXR/PPAR-mekanizma Fig-düzeyinde çapraz-kantitasyon bu kayda yazılmadı.

## BAĞLANTILAR
- **Omurga:** T258 (TBT-RXR/PPAR-mekanizma) — yeniden-okuma YOK; zincir bu omurgaya varırsa mevcut iddia-no'ya bağlanır.
- **VA-174 zinciri:** Bu kayıt kohort-varlık koludur; kesitsel-satır (23520400) kohort-sütununa taşınmadı.
- **Açtığı veri açığı:** İnsan organotin-adiposite kohortu bu sorgu-izde TEK tarihsel erkek-bebek kohortuna (n=110, 0–18 ay, TBT-ağırlıklı) dayanır; kız-bebek + 18-ay-sonrası (adiposite-rebound/okul-çağı-BMI) + güncel-düşük-maruziyet prospektif kohortu bu izde BULUNAMADI — sorgu-iz + tek-aday kaydı olarak bırakıldı; aday tasarım bu kayıt dışındadır.
