# ÇALIŞMA KAYDI — Lim 2026, Malezya ulusal antibiyotik satış serisi 2019–2023 (DDD + harcama)

> VA-162 / T246 tamamlayıcı: T246 omurgasındaki (ABD-ağırlıklı) serilere eklenir, onları tekrarlamaz — YENİ kesit: ABD-dışı (Malezya) ulusal satış/DDD serisi + kamu-özel + birinci-basamak/hastane + AWaRe kırılımı; satış-birimi kanıtı.

---

## KÜNYE
- **Başlık:** Landscape of national antibiotic utilisation in Malaysia: an analysis of national pharmaceutical sales data from 2019 to 2023
- **Yazarlar / yıl / dergi:** Lim AH, Ab Rahman N, Nasarudin SNS, Mohamad Yahaya AH, Kamal M, Mohd Shah MS, Awang NH, Sim BLH, Chidambaram SK, Sivasampu S, Tok PSK / 2026 / J Pharm Policy Pract 19(1):2668477
- **DOI / PMID:** 10.1080/20523211.2026.2668477 / PMID 42180297 (PMCID PMC13195718; Europe PMC ile doğrulandı, 2026-11-04; OA)
- **Tam metne erişildi mi:** evet (PMC tam metin + Fig 1–5, Tab 1–2; tartışmadaki bölgesel DDD karşılaştırması dahil)
- **Supplement okundu mu:** hayır (Suppl Tab S1 AWaRe-kırılım + S2 klinik-karşılaştırma ana metinde özetlendi; ham tablo satır-satır okunmadı — ana Fig/Tab yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va162

## SINIFLANDIRMA
- **D kodu:** D9 (ulusal ekolojik satış/zaman serisi; agregat IQVIA National Sales Audit)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = satıştan türetilmiş DDD/1000/gün agregası ; insanda ölçülen bireysel maruziyet aralığı = yok (içilen doz/süre/endikasyon bilinmiyor) ; oran = hesaplanamaz
- **İlgili katman(lar):** L8 (antibiyotik maruziyeti), L7 (mikrobiyota — ölçülmedi, yalnızca zamanlama kapısı)
- **İlgili hipotez kartı/kartları:** H17 (antibiyotik maruziyeti — kart sonucu tekrar okunmadı)
- **Rakip model bağlantısı:** M-MB (satış-biriminden popülasyon maruziyet kapısı); nedensellik kurmaz

## TASARIM
- **Model sistemi:** insan popülasyonu; Malezya (~33M, 2023), üst-orta-gelir; kamu (MOH + üniversite + ordu) + özel (özel hastane + GP + toplum eczanesi) tüm sektörler; ATC J01 sistemik, 57 molekül, 7 sınıf
- **n:** agregat ulusal satış (hasta-sayısı yok); nüfus paydası Malezya İstatistik Kurumu yıllık tahminleri; birim DDD (WHO ATC/DDD indeksi) + harcama MYR/1000
- **Süre:** 5 takvim yılı, 2019–2023 (yıllık + üç-aylık/quarterly Fig 3); CAGR = (C2023/C2019)^(1/4)−1; eğim anlamlılığı unpaired t-testi
- **Maruziyet / müdahale:** takvim dönemi (seküler trend); tabakalar: sınıf / birinci-basamak-vs-hastane / kamu-vs-özel / oral-vs-parenteral + AWaRe + Access-to-Watch Index (AWI)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel); duyarlılık: yalnızca kamu-klinik + özel-klinik karşılaştırması (eczane hariç, Tab S2)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (agregat satış)
- **Birincil sonlanım (önceden belirlenmiş):** yıllık DDD/1000/gün + MYR/1000 harcama + AWaRe oranı/AWI (tanımlayıcı + CAGR)
- **Ölçüm yöntemi:** IQVIA National Sales Audit (tedarik/satış birim-miktar × birim-fiyat → DDD; harcama nominal + TÜFE-2019-bazlı reel); nüfus standardizasyonu Eq.(1)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel satış analizi; K9 kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Ulusal satış serisi — §3.1 D9.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ulusal DDD/1000/gün: 2019 / 2020 / 2021 / 2022 / 2023 | 10.09 / 9.13 / 8.73 / 9.75 / 9.97 | — | 2023−2019: −0.12 | CAGR −%0.25 | p=0.8688 (ns) | Tab 1a + Fig 3 |
| Nominal harcama MYR/1000: 2019 / 2020 / 2021 / 2022 / 2023 | 3525.90 / 2654.11 / 2674.08 / 3687.87 / 4102.36 | — | +576.46 | CAGR +%3.07 | p=0.3493 (ns) | Tab 1b + Fig 2 |
| Reel harcama MYR/1000 (2019-bazlı): 2019 → 2023 | 3525.90 → 3822.37 | — | +296.47 | CAGR +%1.6 | metin | Fig 2 + metin |
| Bakım-düzeyi DDD payı (2019–23 havuzu): birinci-basamak / kamu-hastane / özel-hastane | %66.3 / %15.5 / %18.2 | — | — | — | — | Fig 1a |
| Aynı harcama payı: birinci-basamak toplam | %25.3 (özel-primer %23.4 + kamu-primer %1.8; hastane özel %48.3 + kamu %26.5) | — | — | — | — | Fig 1b |
| Kamu-primer DDD 2019→2023 / özel-primer / kamu-hastane / özel-hastane | 0.37→0.36 / 5.99→5.84 / 1.70→1.58 / 2.03→2.18 | — | CAGR −%0.52 / −%0.52 / −%1.44 / +%1.51 | — | p=0.18 / 0.11 / 0.63 / 0.95 (tümü ns) | Tab 1a |
| Sınıf sırası (kullanım): penisilinler > sefalosporinler > makrolidler > florokinolonlar; tümü 2020–21 çukur + sonrası toparlanma | — | — | — | — | — | Fig 3a–c |
| AWaRe havuz (2019–23): Access payı | %56.0 (WHO %60 ve 2030 %70 hedefinin altında) | — | — | — | — | Metin + Fig 5 |
| Access payı: birinci-basamak / hastane | %64.5 / %39.2 | — | — | — | — | Metin |
| Access payı: kamu-primer (>%90 sabit) / özel-primer (ort %62.8) / kamu-hastane (ort %66.1, %58.6–71.2) / özel-hastane (%14.8–18.1) | — | — | — | — | Suppl Tab S1 | Metin + Fig 5 |
| AWI genel: 2019 / 2020–21 / 2022–23 | 1.29 / 1.42 / 1.28 | — | — | — | — | Metin |
| AWI: kamu-primer / kamu-hastane / özel-primer / özel-hastane | 13.9 / 2.50 / 1.69 / 0.21 (özel-hastanede Watch %~70) | — | — | — | — | Metin + Fig 5 |
| Reserve payı: kamu %8.8→%2.1 (4-kat düşüş) / özel %6.6→%8.9 (artış) | — | — | −6.7 puan / +2.3 puan | — | — | Metin (Suppl Tab S1) |
| Sınıf-yerleşim: makrolid-DDD'nin %83.9'u + tetrasiklin %77.7 + sefalosporin %65.8 özel-primerde; florokinolon %60.6 özel-hastanede; karbapenem %65.2 kamu-hastanesinde | — | — | — | — | — | Fig 4 + metin |

- **Dağılım ölçüsü:** agregat oran/DDD (dağılım ölçüsü yok); CAGR + unpaired t p (zaman-trendi için zayıf test — yazar yöntemi)
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2019: 10.09 DDD/1000/gün; 2023: 9.97 — mutlak fark −0.12 (≈sıfır)
- **Doz–yanıt (K4):** yok (dönem kategorik)
- **Zaman seyri:** tek çukur 2020–21 (özellikle hastane DDD), 2022–23 rebound; parenteral stabil, oral çukur-takipli (Fig 3c)
- **Etki büyüklüğü (standardize):** popülasyon düzeyi; bireysel etki yok
- **Dropout / kayıp veri:** satış-kayıt eksiksizliği IQVIA kapsamına bağlı; tanı/endikasyon verisi hiç yok (uygunluk değerlendirilemez — yazarlar açıkça belirtir)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3 quarterly eğriler (sınıf/sektör/yol çukur-derinliği görsel); Fig 5 yıllık AWaRe stacked-bar (özel-hastane Watch baskınlığı her yıl); Tab 2 top-10 molekül (örn. özel-hastane #1 moksifloksasin %26.9, kamu-primer #1 kloksasilin %29.0)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Malezya ulusal satış-birimi serisi 2019→2023'te DÜZ (10.09→9.97 DDD, CAGR −%0.25 ns); tek hareket 2020–21 COVID çukuru + 2022–23 rebound. Access %56 ile WHO eşiğinin altında; kamu-primerde >%90 Access'e karşı özel-hastanede Watch ~%70 (AWI 0.21) — maruziyetin niteliği sektöre göre taban-taban zıt.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Tüketim-düzeyi "istikrarı" uygun-kullanım demek değildir (endikasyon yok; özel-sektör 4-kat fazla DDD'ye rağmen ayaktan başvuru payı ~eşit — yazarların atıf yaptığı NHMS 2023: kamu %48.9/özel %51.1); harcama artışı (+%3.1 nominal) tüketim artışı değildir (fiyat-karışımı); satış = içim değildir.
- **Nedensellik etiketi (K6):** KORELE (ekolojik satış trendi) · **Gerekçe:** bireysel eşleşme yok; popülasyon zamanlama kapısını (Z1) test eder
- **Ters nedensellik kontrolü (K7):** uygulanamaz — enfeksiyon yükü, başvuru kayması (özel-hastaneye doğrudan erişim), ödeme-teşviği (fee-for-service) tüketimle karışık; yazarlar supply-side teşvik hipotezini atıfla tartışır, test etmez
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu; ancak satış→maruziyet mesafesi büyük (E4); bölgesel karşılaştırma (Endonezya 5.3, Filipinler 5.0, Tayland 12.4, Vietnam 30.0 DDD — aynı veri tabanı, Browne 2021 atfı) metodolojik heterojenlik uyarısıyla okunmalı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "fairly stable trend"; Access %56 "MyAP-AMR %60 hedefini karşılamıyor ama 2022–26 hedefine yakın"; kamu kısıtlı-formüler + AMS protokolü (2014-sonrası) kamu-özel farkını açıklıyor olabilir; özel-hastane Watch/Reserve yoğunluğu hedefli stewardship gerektiriyor.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** DDD/harcama CAGR ns ve Access <%60 veriyle uyumlu; ancak "AMS başarısı" atfı gözlemseldir (kamu-özel farkı formüler-kısıt + vaka-karışımı + teşvikle karışık; yazarlar uygunluk verisi olmadığını kendileri not eder).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tanı/endikasyon yok; satış=prospektif tüketim vekili (stok, israf karışır); toplum-eczane %20 pay duyarlılıkla benzer (Tab S2) ama hastane-içi ayaktan kayması çözülmedi; 5-yıllık kısa pencere (seküler trend gücü düşük).
- **İstatistik sorunları:** trend testi olarak unpaired t (otokorelasyon/sezonsellik yok); CAGR tek-başlangıç-bitiş metriği (ara-çukuru gizler); alt-grup çokluğu düzeltmesiz.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MOH + IQVIA verisi (Pharmaceutical Services Programme); yazarlar MOH-kurumlu.
- **Tekrarlanabilirlik (K10):** IQVIA ticari veri (kısıtlı); R 4.1.0 analiz; GLASS/MyAP-AMR çerçevesiyle izlenebilir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no yazılmadı — ana oturum hükmü)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Browne 2021 (aynı satış-veritabanı bölgesel DDD); Lim 2023 (Malezya birinci-basamak COVID dönemi); Lim 2024a/b (reçeteleme-pratiği iyileşmesi + kamu-özel karşılaştırma).
- **Açtığı veri açığı:** veteriner tonajı YOK (evren tamamen beşerî-tıbbî satış); bireysel doz-süre/endikasyon yok; 2019-öncesi seküler baz yok (uzun trend için Lombardy 2000–24 tamamlar).

---
- **Birim:** DDD/1000/gün + MYR/1000 (harcama, nominal + 2019-reel) · **Evren:** beşerî-tıbbî farmasötik satış (kamu+özel, primer+hastane) — veteriner YOK · **Dönüm yılı:** 2020–21 (çukur: 8.73 DDD; rebound 2022–23: 9.97; CAGR ns)
- **Arama damgası:** Europe PMC REST `TITLE_ABS:(antibiotic) AND TITLE_ABS:(consumption OR prescription OR sales) AND TITLE_ABS:(trend OR secular OR "time series")`, 2026-11-04; web tamamlayıcı.
