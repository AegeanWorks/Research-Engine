# ÇALIŞMA KAYDI — va164-emzirme-seri-L1 (T454 VA-164 emzirme serisi)

> **T454 tek-sorgu kaydı:** `breastfeeding initiation duration secular trend United States 1971-2020 (Fomon OR Ross OR NHANES)` — EN İYİ 1 birincil kaynak, figür+supplement düzeyinde tam-metin okuma. Fomon/Ross kolu (Ryan 2002, PMID 12456906) paywall → tam-metin açılamadı; NHANES kolunun en uzun pencerelisi (1999–2020, supplementli, açık erişim) seçildi.
> **Kural K1:** VERİ sayıları Fig/Tab/tam-metin-gövde + supplement göndermelerinden; abstract cümlesi veri değildir.

---

## KÜNYE
- **Başlık:** Examining Associations Between Sociodemographic Characteristics and Ever Breastfed Children, NHANES 1999–2020
- **Yazarlar / yıl / dergi:** Amezcua J, West LM, Malkami C, Vernon M, Pollard E, Moore JX / 2025 / Int J Environ Res Public Health 22(3):428
- **DOI / PMID:** DOI 10.3390/ijerph22030428 / PMID 40238550 / PMCID PMC11942616
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–5 altyazı+gövde, Tab 1–2 okundu; Fig görüntü-pikseli digitize edilmedi)
- **Supplement okundu mu:** evet (Tab S1–S4: başlık+içerik ana metinde Fig 2–5'e bağlı raporlu; ham zip ikili indirilemedi, sayı düzeyinde metin-tarafı doğrulandı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T454

## SINIFLANDIRMA
- **D kodu:** D3z (insan, gözlemsel kesitsel, öz-bildirim maruziyeti — anne/bakıcı recall; GUIDELINE §3.1)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (davranış prevalansı, doz değişkeni yok) ; insanda ölçülen aralık = uygulanmaz ; oran = kurulamaz
- **İlgili katman(lar):** L9 (erken bebeklik beslenmesi / gelişimsel programlama ekseni — birincil), L1 (organizma düzeyi alım)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir
- **Rakip model bağlantısı:** ana oturum eşleştirir (aday: M-DEV)

## TASARIM
- **Model sistemi:** insan popülasyonu; ABD NHANES 1999–Mart 2020, 0–6 yaş çocuklar; yanıtlayıcı = anne/bakıcı vekili (çocuk başına)
- **n:** toplam 19.830 (ever-breastfed 13.762 ; never 6.068) ; süre analizi n = 13.505 (+257 kayıp) ; **biyolojik replikat** uygulanmaz (gözlemsel) / teknik replikat yok
- **Süre:** kesitsel havuz, 21,3 yıl (2-yıllık NHANES döngüleri; son döngü 2017–2020 Mart 2020'de kesildi)
- **Maruziyet / müdahale:** yok (gözlemsel); incelenen değişkenler: ırk/etnisite, PIR, doğumda maternal yaş, gebelikte sigara, vatandaşlık, sigorta, hane gıda güvencesi, maternal genel sağlık, son-1-yıl ruh-sağlığı başvurusu
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** içsel karşılaştırma grubu = never-breastfed çocuklar
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz (gözlemsel anket)
- **Birincil sonlanım (önceden belirlenmiş):** ever-breastfed prevalansı (ikili: evet/hayır)
- **Ölçüm yöntemi:** yüz-yüze hane görüşmesi (+MEC protokolü); soru-1 "bebek hiç anne sütüyle beslendi mi?", soru-2 "tamamen kesildiğinde kaç günlüktü?" (gün, sürekli → 4 kategori: 0–6 hf / >6 hf–6 ay / >6 ay–1 yıl / >1 yıl)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel sekonder-veri; K9 sonlanım kayması yok — sonlanım baştan sabit)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan kesitsel anketi — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ever-breastfed, toplam eğilim 1999→Mar 2020 | — (baz döngü kesin % metinde yok; S1) | yukarı yönlü artış (Fig 2; süre-katmanlı) | — | — | — | Fig 2 + Tab S1 |
| Ever-breastfed, NHB: 1999–2000 → 2017–2020 | %37,1 (1999–2000) | %69,3 (2017–2020) | +32,2 pp | +86,8 | — | Fig 3 + Tab S2 (metin) |
| Ever-breastfed havuz-içi (ağırlıklı, 1999–2020): NHW | %74,3 (n=4.395) | referans | — | — | — | Tab 2 |
| Ever-breastfed havuz-içi: NHB | %52,3 (n=2.435) | PR ham 0,80 | −22,0 pp (NHW'ye) | −29,6 | %95 CI 0,79–0,82 | Tab 2 |
| Ever-breastfed havuz-içi: Meksika | %76,6 (n=4.053) | PR ham 1,02 | +2,3 pp (NHW'ye) | +3,1 | %95 CI 1,01–1,04 | Tab 2 |
| Ever-breastfed havuz-içi: Diğer Hispanik | %75,3 (n=1.364) | PR ham 1,01 | — | — | %95 CI 0,98–1,04 | Tab 2 |
| Ever-breastfed havuz-içi: Diğer/Çoklu-ırk | %78,1 (n=1.515) | PR ham 1,04 | — | — | %95 CI 1,01–1,07 | Tab 2 |
| Süre dağılımı, ever-içi (n=13.505): 0–6 hf | — | %25,9 (4.387) | — | — | — | Tab 1 |
| Süre dağılımı: >6 hf–6 ay | — | %35,2 (4.885) | — | — | — | Tab 1 |
| Süre dağılımı: >6 ay–1 yıl | — | %23,9 (2.773) | — | — | — | Tab 1 |
| Süre dağılımı: >1 yıl | — | %13,8 (1.460) | — | — | — | Tab 1 |
| Ort. emzirme günü, tüm | — | 202,98 gün | — | — | %95 CI 196,39–209,57 | Fig 4 + Tab S3 |
| Ort. emzirme günü, NHB | — | 170,38 gün | −39,76 gün (NHW'ye) | −18,9 | %95 CI 160,14–180,62 | Fig 4 + Tab S3 |
| Ort. emzirme günü, NHW | 210,14 gün | referans | — | — | %95 CI 200,55–219,74 | Fig 4 + Tab S3 |
| Hane PIR ort, NHW | 2,81 | referans | — | — | %95 CI 2,70–2,91 | Fig 5 + Tab S4 |
| Hane PIR ort, NHB | 1,52 | — | −1,29 (NHW'ye) | −45,9 | %95 CI 1,44–1,60 | Fig 5 + Tab S4 |
| Hane PIR ort, Meksika | 1,48 | — | −1,33 (NHW'ye) | −47,3 | %95 CI 1,42–1,54 | Fig 5 + Tab S4 |
| PIR-katmanlı ever-bf, NHB (PIR≤1 → PIR>3) | %41,9 | %71,1 | +29,2 pp | +69,7 | — | metin + Tab S4 |
| PIR-katmanlı ever-bf, Meksika (tüm PIR) | %75,3–79,5 bandı | — (PIR gradyanı yok) | — | — | — | metin + Tab S4 |
| Doğum ağırlığı ever vs never | 7,05 ± 0,03 lb (never) | 7,34 ± 0,02 lb (ever) | +0,29 lb | +4,1 | p < 0,0001 | Tab 1 |
| Doğumda maternal yaş ever vs never | 26,0 ± 0,15 (never) | 28,4 ± 0,11 (ever) | +2,4 yıl | +9,2 | p < 0,0001 | Tab 1 |
| Hane PIR ever vs never | 1,82 ± 0,04 (never) | 2,52 ± 0,04 (ever) | +0,70 | +38,5 | p < 0,0001 | Tab 1 |
| Gebelikte sigara içme ever vs never | %23,6 içti (never grubu) | %9,2 içti (ever grubu) | −14,4 pp | −61,0 | p < 0,0001 | Tab 1 |
| Model 3 adj PR, NHB vs NHW | 1,00 (referans) | 0,84 | −%16 | −16 | %95 CI 0,82–0,86 | Tab 2 |
| Model 3 adj PR, Meksika vs NHW | 1,00 (referans) | 1,05 | +%5 | +5 | %95 CI 1,03–1,07 | Tab 2 |
| Model 3 adj PR, maternal yaş ≤20 vs 31–35 | 1,00 (referans) | 0,86 | −%14 | −14 | %95 CI 0,83–0,88 | Tab 2 |
| Model 3 adj PR, PIR<1 vs PIR>3 | 1,00 (referans) | 0,88 | −%12 | −12 | %95 CI 0,86–0,91 | Tab 2 |
| Model 3 adj PR, ABD vatandaşı vs değil | 1,00 (referans) | 0,86 | −%14 | −14 | %95 CI 0,81–0,91 | Tab 2 |
| Model 3 adj PR, gebelikte sigara (evet vs hayır) | 1,00 (referans) | 0,82 | −%18 | −18 | %95 CI 0,79–0,84 | Tab 2 |
| Adj PR, çok-düşük gıda güvencesi vs tam | 1,00 (referans) | 1,02 (ns) | — | — | %95 CI 0,99–1,06 (ham 0,92) | Tab 2 |

- **Dağılım ölçüsü:** Tab 1 "Mean (SD)" etiketli; ±0,02–0,15 ölçekli değerler ağırlıklı tahminin SE'si olmalı (SD olamaz) — istatistik uyarılara taşındı
- **Baz değer (baseline) ve mutlak ölçek (K8):** baz = NHB 1999–2000 %37,1 (S2); mutlak ölçek = yüzde + gün; payda = 19.830 çocuk (~27,88M ağırlıklı, Tab 1)
- **Doz–yanıt (K4):** uygulanmaz (doz değişkeni yok; PIR gradyanı doz-yanıt değildir)
- **Zaman seyri:** seküler artış 1999–2020; en büyük mutlak sıçrama NHB'de (%37,1→%69,3) ama grup hâlâ en düşük; Meksika tüm dönemde yüksek-plato
- **Etki büyüklüğü (standardize):** hesaplanmadı (ham kayıt; PR'lar Tab 2'de)
- **Dropout / kayıp veri:** kesitsel — dropout yok; kayıp: süre %1,3 (257/13.762 ever), PIR %8,6, gıda %2,8, sigorta %0,58, maternal yaş %0,3 (ağırlıksız); ruh-sağlığı başvurusu %57 kayıp (6.571/19.830 yanıtsız)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 toplam-döngü yüzdeleri ile Fig 3 ırk×döngü hücreleri ve Fig 4 Meksika/Diğer-grup süre ortalamaları yalnızca S1–S3'te (metin-gövdede yok); Fig 1 akış şeması: 19.830 analitik popülasyon, dışlama basamakları

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 1999–2020 ABD NHANES'te başlatma arttı; artışın en hızlı olduğu grup en düşük bazlı grup (NHB); süre ortalaması ~203 gün, NHB ~40 gün daha kısa; sigara, düşük PIR ve ≤20 yaş annelik ayarlamadan sonra da engel yönünde kalıyor; gıda güvencesi etkisi ayarlamada sönüyor
- **Ne göstermiyor (sık yapılan aşırı-okuma):** artış, herhangi bir müdahalenin nedensel etkisi olarak OKUNAMAZ (ekolojik eğilim); Meksika–NHB farkının PIR'de eşitlenip başlatmada eşitlenmemesi "kültürel neden" kanıtı DEĞİLDİR (ölçülmemiş konfounder: iş-koşulları, vardiya, akkültürasyon, hastane uygulamaları); bu kayıt kilo/BMI/obezite sonlanımı TAŞIMAZ (seri-bazı kaydadır, sonuç kaydı değildir); doğum-ağırlığı farkı (+0,29 lb) emzirmenin etkisi olarak OKUNAMAZ (ağırlık önce gelir)
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesitsel tasarım, vekil-recall, zaman-önceliği ve konfounder kontrolü yok; tek istisna doğum-ağırlığı yönü (öncelik yapısal)
- **Ters nedensellik kontrolü (K7):** eğilim-tanımı için uygulanamaz; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** evren zaten insan (ABD 0–6 yaş, NHANES ağırlıklı); mesafe = recall yanlılığı + 1971–1998 döneminin bu kaynakta olmaması (Fomon/Ross kolu açık değil) + Mart-2020 COVID kesimi

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** NHB başlatma/süre eşitsizliği yapısaldır ("emzirme seçimi illüzyonu"); kölelik-dönemi sütannelik travması dahil tarihsel bağlam, ırksal olarak uyarlanmış destek (BHP programı, Black Breastfeeding Week), ücretli doğum izni ve ACA-sonrası yapısal boşlukların kapatılması öneriliyor; Meksika grubunda akkültürasyonla düşüş uyarısı
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** eşitsizlik-deseni (oranlar, süre, PIR-etkileşimi) veriyle uyumlu; tarihsel-travma mekanizması ve politika reçeteleri bu veride test edilmedi (ölçülmedi), Discussion'dan taşar

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** vekil-recall (0–6 yaş geriye-dönük, yuvarlama riski); sosyal-istenirlik + görüşmeci yanlılığı (yazarlar da sayıyor, s. Limitations); neden başlatılmadığı/erken kesildiği bilgisi yok (yarık damak, galaktozemi, mastitis, laktasyon fizyolojisi, işe dönüş — yazar listesi); istihdam değişkeni yok (süre-konfounderı); veri yalnızca Mart 2020'ye kadar + COVID hastane-uygulama değişimi (yazar notu)
- **İstatistik sorunlar:** (1) metin–tablo uyumsuzlukları: gıda-tam-güvence %70,4/%63,2 (metin) vs %68,3/%61,4 (Tab 1); sigara-içmeme %90,8/%76,2 (metin) vs %90,7/%75,4 (Tab 1); (2) Tab 2'de PIR>3 referans satırı ağırlıklı %61,5 yazıyor — PR=1,00 referansla ve PIR<1 satırındaki aynı %61,5 değeriyle tutarsız (baskı hatası olası, referans prevalans ~%76 olmalı); (3) Tab 1 ağırlıklı evren 27.883.398 vs Tab 2 başlığı 27.942.236; (4) "Mean (SD)" etiketine rağmen ± değerler SE niteliğinde; (5) ruh-sağlığı değişkeni %57 kayıpken MCAR/MAR beyanı test-dökümsüz; (6) Fig 2/3 hücre-yüzdeleri yalnızca supplementte, gövdede yok
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH Ulusal Azınlık Sağlığı ve Sağlık Eşitsizlikleri Enstitüsü K01MD015304 (JXM); fonlayıcının tasarıma etkisi yok beyanı; yazarların çıkar çatışması yok beyanı
- **Tekrarlanabilirlik (K10):** NHANES herkese açık (CDC linki + erişim 12.02.2025); anket-ağırlıklı modified-Poisson (PR), Rao–Scott ki-kare, SAS 9.4; kod paylaşılmadı ama veri + yöntem tekrarlanabilir

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** ana oturum doldurur (seri-bazı kaydı; sonuç iddiası üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** ana oturum doldurur
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Ryan AS ve ark. Pediatrics 2002 (PMID 12456906, DOI 10.1542/peds.110.6.1103) — RLMS 1971–2001 başlatma+süre, Fomon/Ross kolu; bu turda paywall (tam-metin açılamadı, öncelik-2); Wen C ve ark. Int Breastfeed J 2025 (PMCID PMC12866325) — NHANES 1999–2018, başlatma + 3/6/12-ay süre, supplement YOK; Li R ve ark. JAMA Pediatr 2019 (PMCID PMC6802058) — NIS 2009–2015 ırk-trend
- **Açtığı veri açığı:** 1971–1998 Fomon/Ross dönemi başlatma+süre Fig/Tab'ı bu kayıtta YOK (Ryan 2002 tam-metni açılamadı)

---
- **Arama damgası (T454):** verilen TEK dize 2026-11-06'da çalıştırıldı — websearch 4 denemede 429 kotası verdi; PubMed aynen-sorguda 0 isabet; EuropePMC REST ile aynı kavram-kümesi 435 isabetten (OPEN_ACCESS filtresi) en-uzun-pencereli + supplementli NHANES birincil kaynağı seçildi; ikinci aday (Wen 2025) tam-metin okundu, süresi-kısa + suppl-yok diye elendi.
