# ÇALIŞMA KAYDI — VA-193 göç gradyanı (süre × kuşak, ölçümlü)

## KÜNYE
- **Başlık:** Durational and generational differences in Mexican immigrant obesity: Is acculturation the explanation?
- **Yazarlar / yıl / dergi:** Creighton MJ, Goldman N, Pebley AR, Chung CY / 2012 / Soc Sci Med 75(2):300–310
- **DOI / PMID:** DOI 10.1016/j.socscimed.2012.03.013 / PMID 22575698 / PMCID PMC3595158
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1–5 sayıları alındı; 2026-11-04 doğrulandı)
- **Supplement okundu mu:** hayır (ek anket soruları Appendices 1–4 makale-içi özetli; ham ek dosya indirilmedi — sayı taşımaz)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-193 tarama

## ARAMA KANITI (VA-193 protokolü)
- **Arama dizesi:** TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(generation OR duration OR "age at arrival")
- **Kaynak:** Europe PMC REST (`resultType=core`, `pageSize=50`), tarih damgası 2026-11-04
- **Dönen sonuç sayısı:** hitCount = **179** (ilk 50 + sonraki 100 kayıt çekildi)
- **Seçim gerekçesi:** 179 sonuç içinden süre × kuşak İKİ eksenini birlikte kesen, ölçümlü antropometrili EN GÜÇLÜ tasarımdır. Wang 2020 (omurga, varış-yaşı × süre) kural gereği yeniden okunmadı; bu kayıt onun ABD-Meksika tamamlayıcısıdır (süre × kuşak + akültürasyon aracılık testi).

## SINIFLANDIRMA
- **D kodu:** D3 (öneri) · **Gerekçe:** kesitsel insan epidemiyolojisi; sonlanım eğitimli ölçümle (boy/kilo tartı-stadiometre). NOT: 179/1610 katılımcıda ölçüm yok → öz-bildirimden regresyonla impute edildi; tüm obezite modelleri impute-kuklası içerir (Buttenheim 2013 kaydındaki L.A.FANS ölçümlü-alt-örneklem emsali).
- **E kodu:** E1 (öneri; E4 alternatifi notta) · **Gerekçe:** kullanılan doz = gerçek göç maruziyeti — G1-içi kalış süresi ≤15 vs >15 yıl (süre dozu ≈ ≥2 kat) + sıralı kuşak maruziyeti (G1 < G2 < G3+) ; insanda ölçülen aralık = aynı kohort-içi süre/kuşak gradyanı ; oran = süre için ≈2 kat (kuşak kategorik → E4'e düşürülebilir; Menigoz 2016 kaydındaki E1-kuşak-dozu emsali izlendi).
- **İlgili katman(lar):** L1 (fenotip: BMI/obezite) + L9 (göç maruziyeti / yaşam-seyri)
- **İlgili hipotez kartı/kartları:** T277 göçmen obezite geçişi (S00.10: kuşakça/sürece yakınsama hızı)
- **Rakip model bağlantısı:** M-DEV (birincil — göç doğal deneyi; akültürasyon-aracılık testi negatif) + M-EBM/M-NEAT (yazarın tartıştığı diyet/egzersiz yolu — veri desteklemedi)

## TASARIM
- **Model sistemi:** insan popülasyonu; Los Angeles County Meksika kökenli erişkinler + 3.+ kuşak beyaz/siyah karşılaştırma; yaş ort. 39,9 (G2 ort. 27,8; G1>15 ort. 45,6 — Tablo 1)
- **n:** toplam 1610 (1152 hanede, 65 tract) ; grup başına (ağırlıksız): G1 ≤15y 279 / G1 >15y 471 / G2 258 / G3+ Meks 104 / 3+ beyaz 332 / 3+ siyah 166
- **Süre:** kesitsel (L.A.FANS-2, 2006–08); kuşak × süre karşılaştırması
- **Maruziyet / müdahale:** kuşak tanımı — G1 = dış-doğumlu; G2 = ABD-doğumlu + ≥1 yabancı-doğumlu ebeveyn; G3+ = ABD-doğumlu + yerli ebeveynler; G1-içi süre bandı ≤15 / >15 yıl. VARıŞ-YAŞI BANDI YOK.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** referans = G1 ≤15y (tüm OR'lar buna göre) + 3.+ kuşak beyaz/siyah dış-karşılaştırma
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** kuşağa/süreye göre obezite odds (BMI ≥30; çok-düzeyli random-intercept lojistik, hane + tract)
- **Ölçüm yöntemi:** eğitimli ölçüm (tartı + boy); 179 eksikte öz-bildirimden regresyon-imputasyonu (yaş + cinsiyet + öz-bildirim yordayıcılı)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 yok)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (G1 ≤15y, referans) | Karşılaştırma (ayarlı OR vs G1 ≤15y) | Mutlak fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| Obezite, Model 1 (yaş + cinsiyet) | ref (ham prevalans %29,4) | G1>15y 1,75; G2 2,07; G3+Mex 1,67; Beyaz 1,01; Siyah 2,29 | ham prevalans: G1>15 %42,7 / G2 %34,0 / G3+ %33,3 / Beyaz %34,6 / Siyah %47,7 | CI RAPORLANMAMIŞ; ** p<0,01 (G1>15); *** p<0,001 (G2, Siyah); * p<0,05 (G3+); Beyaz ns | Tab 5 + Tab 1 |
| Obezite, Model 2 (+ sosyal/dilsel akültürasyon) | ref | G1>15y 1,81; G2 2,50; G3+Mex 2,19; Beyaz 1,42; Siyah 3,14 | — | G2 ***, Siyah ***, G3+ *; akültürasyon eklenince OR'lar BÜYÜDÜ | Tab 5 |
| Obezite, Model 4 (full: + SES + diyet + egzersiz) | ref | G1>15y 1,72; G2 2,50; G3+Mex 2,04; Beyaz 1,49; Siyah 2,81 | — | G1>15 **; G2 ***; G3+ *; Beyaz ns; diyet/egzersiz katsayıları ns (porsiyon OR ≈0,94–1,13) | Tab 5 |
| Dilsel akültürasyon skoru (ref G1 ≤15y) | ref | G1>15 +0,135; G2 +0,902; G3+ +1,587; Beyaz +1,663; Siyah +1,822 | Tab 1 ham: G1 ≈ −0,89 / G2 +0,23 / G3+ +0,89 | *** (G1>15, G2, G3+) | Tab 2 + Tab 1 |

- **Eksen kapsamı (3 eksenden):** KUŞAK (G1/G2/G3+) ✓ + SÜRE (G1-içi ≤15/>15) ✓ + VARIŞ-YAŞI ✗ (yok)
- **Ölçüm türü:** ÖLÇÜLMÜŞ (impute-notu yukarıda)
- **Dağılım ölçüsü:** OR lojistik katsayıları; SE/GA raporlanmamış (yalnızca p-yıldızı) ← ana istatistik zayıflık
- **Baz değer (baseline) ve mutlak ölçek:** referans-grup (G1 ≤15y) ham obezite prevalansı %29,4 (n=279) — Tablo 1
- **Doz–yanıt (K4):** kuşak 3 kademe + G1-içi süre 2 kademe; MONOTON DEĞİL — G2 zirve yapar (2,07 > G3+ 1,67; Model 2'de 2,50 > 2,19); ters-U/kuşak-zirvesi örüntüsü
- **Zaman seyri:** kesitsel — süre etkisi ile kohort etkisi ayrışmaz
- **Etki büyüklüğü (standardize):** OR ≈ 1,7–2,5 (orta-büyük); mutlak prevalans farkı G1>15 − G1≤15 = +13,3 puan
- **Dropout / kayıp veri:** kesitsel; 24 antropometri-eksik + 128 değişken-eksik analiz-dışı; madde-kayıp yönetimi belirtilmemiş (impute yalnızca boy/kilo için)
- **Raporlanan ama tabloda olmayan:** Figür yok (makalede şekil yok; tüm sayılar Tablo 1–5)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) Süre-gradıyanı var: G1>15y obezite odds'u G1≤15y'nin ~1,75 katı. (ii) Kuşak-gradıyanı monoton değil: G2 zirve (OR 2,07–2,50), G3+ daha düşük (1,67–2,04) — salt "süreyle yakınsama" modeli G2 zirvesini açıklayamaz. (iii) Akültürasyon (sosyal/dilsel) + SES + güncel diyet/egzersiz, kuşak-süre farkını AÇIKLAMIYOR (kontrol sonrası OR'lar küçülmüyor, büyüyor).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Diyet/egzersiz 1-günlük geri-çağırmadır — "diyet mekanizması çürütüldü" okunamaz; yalnızca güncel-kısa-dönem ölçütlerin aracılık etmediği söylenir. G3+ Meks n=104 — G2>G3+ farkı küçük-örnekleme duyarlı.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** tek-kesit; süre = kohort-karışımlı; seçilim (sağlıklı-göçmen + geri-dönüş) dışlanamaz.
- **Ters nedensellik (K7):** uygulanabilir değil (obezite → kuşak/süre yönü kurulamaz); ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** LA-Meksika örneklemi; ulusal genelleme yok; 2006–08 dönemi (pre-Ozempic, pre-2015 Çin-obezite-artışı bağlamı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Akültürasyon ölçütleri erişkin obezitesindeki göçmen-süre/kuşak/ırk farkını açıkça hesaba katmıyor (account for)"; SES kontrolleri de farkı silmiyor; politika odağı kültürel-yetkinlikten yoksulluğa kaymalı.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** OR-büyümesi (Model 1→2) "açıklamama"yı destekler, ancak yazarın "akültürasyon-ilişkisi" dayanağı güncel-davranış ölçütleridir (uzun-dönem alışkanlık değil); nedensel dil ("etki") kesitsel veriyi aşar.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kesitsel süre = kohort-karışımı (yazar tartışmıyor, Park 2008 tartışıyor); G3+ Meks n=104 (küçük referans-karşılaştırma); 179/1610 boy-kilo imputasyonu (öz-bildirimden; aşağı-yanlılık kalıntısı mümkün); diyet/egzersiz 1-günlük hatırlama + NHIS-vigorous-20dk eşiği (iş/ulaşım aktivitesi eksik).
- **İstatistik sorunlar:** CI/SE RAPORLANMAMIŞ (yalnızca *, **, ***); çoklu modelde düzeltme yok; tract/hane random-effect obezite modellerinde gereksiz çıkmış (LR-test p>0,10) ama tutulmuş.
- **Finansman / çıkar çatışması (K11):** NIH-demografi fonları (çıkar çatışması beyanı yok; veriyi geçersiz kılmaz).
- **Tekrarlanabilirlik (K10):** L.A.FANS kısıtlı-erişim verisi; bağımsız tekrar yok bu kayıtta; örüntü (G2-zirve) Frisco 2016'da bağımsız örneklemde yineleniyor (bu turun 2. kaydı).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defterine yazılmaz — ana oturum işler) T277-S00.10 süre/kuşak yakınsaması + G2-zirve anomalisi
- **Bu çalışmanın zayıflattığı iddia(lar):** "akültürasyon tek-açıklayıcıdır" iddiası (ölçülen sosyal/dilsel akültürasyon için)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Roshania 2008 (varış-yaşı; PMID 18846044 — NHIS öz-bildirimi + tam-metinsiz → taslak, iddia yok); Ro 2015 (kohort × süre, Asyalı; PMID 25879262); Ro & Bostean 2015 (süre × BMI, Latino/Asyalı; PMID 26387078)
- **Açtığı veri açığı:** VARIŞ-YAŞI BANDI YOK — üçlü kesişim (kuşak × varış-yaşı × süre) hiçbir ölçümlü çalışmada yok bu turda; yalnızca Wang 2020 omurgada (varış-yaşı × süre, Yi) + Frisco 2016 (kuşak × güncel-yaş).
