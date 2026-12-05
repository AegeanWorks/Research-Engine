# ÇALIŞMA KAYDI — va157-mcas-seri-L1 (T452 tek-sorgu, EN İYİ 1 birincil)

> Arama dizesi (2016-2026, aynen): `mast cell activation syndrome prevalence incidence time series (ICD OR claims OR registry) criteria consensus-2`
> Kural K1: VERİ sayıları yalnızca Figür/Tablo/registry-kaydından; abstract cümlesi veri değildir.
> Kapsam kilidi: T452 — tek arama + EN İYİ 1 birincil (figür+supplement) + bu kayıt. Defter/Z/sentez/chunk/trap yok.

---

## KÜNYE
- **Başlık:** Rapid rise in unspecified mast cell activation diagnosis code usage in the United States
- **Yazarlar / yıl / dergi:** Aleman S, Bystricky OA, Denbow D, Kwan M, Dellon ES, Iweala OI / 2025 / J Allergy Clin Immunol Pract 13(10):2855–2857.e1
- **DOI / PMID:** 10.1016/j.jaip.2025.06.009 / PMID 40532872 / PMCID PMC12439097 (NIHMS2105185)
- **Tam metne erişildi mi:** evet (PMC tam-metin + Fig 1/Fig 2 + ek-şekiller Fig E1/E2)
- **Supplement okundu mu:** evet (çevrimiçi ek-şekiller Fig E1 cinsiyet-yıl + Fig E2 yaş-cinsiyet 2022, PMC sayfasında okundu; ayrı e-tablo yok)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T452

## SINIFLANDIRMA
- **D kodu:** D9 (gözetim/claims kesitsel seri; deneysel maruziyet yok — GUIDELINE §3.1)
- **E kodu:** E4 (maruziyet-karşılaştırması yok; kod-benimsenme/doğrulama-oranı ekolojisi) · **Gerekçe:** kullanılan doz = yok ; insanda ölçülen aralık = kod-prevalans/100.000 (2017→2022) + varsayımsal-doğrulama %2/%4/%10 ; oran = D89.40 7.6x artış (2.47→18.77/100.000) vs varsayımsal-doğrulanmış iMCAS 0.7–3.7/100.000
- **İlgili katman(lar):** L9 (sınıflandırma/kodlama altyapısı) + insan-kohort katmanı
- **İlgili hipotez kartı/kartları:** H37 (histaminerjik modül, MCAS kolu — eşleştirmeyi ana oturum yapar)
- **Rakip model bağlantısı:** M-OBS (gözetim-artefaktı: "kod-artışı = hastalık-artışı" okumasına karşı kanıt taşır)

## TASARIM
- **Model sistemi:** İnsan claims-verisi (ABD ticari sigorta); Medicaid/Medicare/sigortasızlar/>64 yaş hariç
- **n:** kaynak havuz >260 milyon yararlanıcı (MarketScan Commercial Claims 2009–2022; çalışma dönemi 2017–2022) ; yıllık payda = 12-ay sürekli kayıtlılar (yıllık N sayı olarak makalede verilmemiş) ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** 2017→2022, 6 yıl, yıllık prevalans (≥2 zaman noktası SERİ)
- **Maruziyet / müdahale:** Yok (gözetim). Olgu-tanımı = 2017–2022 arasında ≥1 kez ICD-10 kodu: D89.40 (unspecified) / D89.41 (monoklonal) / D89.42 (idiyopatik) / D89.43 (sekonder) / D89.44 (HAT) / D89.49 (diğer) / D47.0 / D47.01 (kutanöz) / D47.02 (sistemik)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Kod-içi karşılaştırıcı: tanımlı-kodlar (SM D47.02, CM D47.01) vs NOS-kod (D89.40); HAT-dahil/HAT-hariç ikili hesap
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (retrospektif gözetim)
- **Birincil sonlanım (önceden belirlenmiş):** Yıllık kod-prevalansı (olgu/100.000) + kod-bazında yıllık trend (Fig 1/Fig 2) + 2022 yaş-cinsiyet + 2020-Sayımı standardizasyonu
- **Ölçüm yöntemi:** Prevalans = olgu-tanımını karşılayan hasta / >12-ay sürekli kayıtlı toplam × 100.000; yıla göre tabakalama; 5'er-yıllık yaş + cinsiyet-yaş (2022); direkt standardizasyon (2020 ABD Sayımı); SAS 9.4; UNC IRB muaf
- **Kayıt (registry) no ve protokol uyumu:** (K9) Claims-gözetim; protokol-kayması yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (insan claims)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan claims)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Tüm mast-hücre-bozukluğu kod-prevalansı 2017→2022 | 2017: 10.5/100.000 | 2022: 36.9/100.000 (HAT-hariç 35.4) | +26.4/100.000 (+24.9 HAT-hariç) | +251% (+237% HAT-hariç; ~3.5 kat) | CI yok (claims-sayımı) | Fig 1 + metin |
| D89.40 (unspecified/NOS) 2017→2022 | 2017: 2.47/100.000 | 2022: 18.77/100.000 | +16.30/100.000 | +660% (7.6x; metin "8-fold") | — | Fig 2 + metin |
| SM (D47.02) 2017→2022 | 2017: 0.81/100.000 | 2022: 4.37/100.000 | +3.56/100.000 | +440% (5.4x) | — | Fig 2 + metin |
| CM (D47.01) 2017→2022 | 2017: 0.70/100.000 | 2022: 5.90/100.000 | +5.20/100.000 | +743% (8.4x, küçük-baz) | — | Fig 2 + metin |
| D89.40 payı (2022 tüm kodlar içinde) | Toplam 36.9/100.000 | D89.40 18.77/100.000 | pay %50.9 (18.77/36.9) | — | — | Fig 2 + Tablo-yerine-metin sayılarından hesap |
| Kadın kod-prevalansı 2017→2022 | 2017: 13.1/100.000 | 2022: 54.7/100.000 (HAT-hariç 52.4) | +41.6/100.000 | +318% | — | Fig E1 (ek-şekil) |
| Erkek kod-prevalansı 2017→2022 | 2017: 7.9/100.000 | 2022: 18.5/100.000 (HAT-hariç 17.7) | +10.6/100.000 | +134% | — | Fig E1 (ek-şekil) |
| 2022 yaş-cinsiyet dağılımı | Erkek-tepe: <5 yaş; her >15 yaş diliminde kadın>erkek | Kadın-tepe: 40–44 yaş | — | — | — | Fig E2 (ek-şekil) |
| 2022 standardize (<65 yaş, 2020 Sayımı) D89.40 | — | 18.1/100.000 → ~49.868 hasta | — | — | — | metin (standardizasyon) |
| 2022 standardize (<65 yaş) tüm klonal+non-klonal | — | 36.6/100.000 → ~100.761 hasta (HAT-hariç 35/100.000 → ~96.531) | — | — | — | metin (standardizasyon) |
| Varsayımsal-doğrulanmış iMCAS ekstrapolasyonu | baz 36.6/100.000 | %2 varsayım: 0.7/100.000; %4: 1.5/100.000; %10: 3.7/100.000 | — | — | — | Discussion (yazar hesabı; varsayım-girdili) |
| Karşılaştırıcı: 2018 yayımlanmamış sigorta-tahmini | — | 6.2/100.000 (30 milyonluk veri-tabanı, yayımlanmamış analiz) | — | — | — | Discussion (ikincil kaynak, VERİ-dışı) |
| Karşılaştırıcı: 2 Avrupa merkezi sevk-doğrulama | — | sevk-edilenlerin %2–4'ü idiyopatik-MCAS kriterini karşıladı | — | — | — | Discussion (Buttgereit-2022 + Zaghmout-2024'e atıf) |

- **Dağılım ölçüsü:** belirtilmemiş (claims-sayımı; CI/güç yok)  ← SEM-değil, çevrim yok
- **Baz değer (baseline) ve mutlak ölçek (K8):** Baz = 2017 kod-prevalansları (10.5; D89.40 2.47; SM 0.81; CM 0.70 /100.000); mutlak ölçek = /100.000 + 2022 standardize mutlaklar (~49.868 D89.40; ~100.761/~96.531 tüm-kodlar, <65 yaş). Kod-düzeyinde K8 karşılanır; HASTA-düzeyi MCAS-validasyonu yoktur (yazarların kendi ifadesi).
- **Doz–yanıt (K4):** doz-seviyesi yok; monotonik değil (doz-yanıt kurulamaz); eğri şekli = D89.40-benimsenme eğrisi (2017→2022 monoton-artış, NOS-baskın ekolojik trend)
- **Zaman seyri:** 6-yıllık yıllık seri (2017→2022); D89.40-artışı tüm dönem boyunca görüldü; HAT-kodu yalnızca 2021'den itibaren mevcut
- **Etki büyüklüğü (standardize):** hesaplanmadı (gözetim-sayımı; mutlak-fark + %fark yukarıda)
- **Dropout / kayıp veri:** uygulanamaz (sürekli-kayıt paydası); Medicaid/Medicare/sigortasız/>64 yaş kapsam-dışı (seçim-kapsamı kısıtı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1/Fig 2 eğri-pikselleri okunmadı (metindeki sayılar alındı); Fig E1/E2 piksel-okuması yapılmadı (metindeki uç-değerler alındı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2017→2022 ABD ticari-sigorta claims-serisinde mast-hücre-bozukluğu kod-prevalansı ~3.5 kat arttı; artışın yarısından fazlası (%50.9) validasyonsuz NOS-kodudur (D89.40 2.47→18.77, 7.6x). Tanımlı SM artışı daha küçüktür (0.81→4.37). Kadın-artışı erkek-artışının ~4 katıdır (mutlak-fark 41.6 vs 10.6/100.000). Yazar-varsayımlı doğrulama (%2–10) uygulanırsa idiyopatik-MCAS 0.7–3.7/100.000 düzeyinde nadir kalır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Kod-artışı hastalık-artışı DEMEK DEĞİLDİR (NOS-benimsenme + farkındalık + konsensus-dışı-kriter-kullanımı üçlüsüyle açıklanır; yazarlar da böyle çerçeveler). %2–10 varsayım-oranları ölçülmüş-doğrulama DEĞİLDİR (ekstrapolasyon-girdisidir). Kadın-ağırlık hormon-mekanizması DEĞİLDİR (ekolojik cinsiyet-farkıdır).
- **Nedensellik etiketi (K6):** KORELE (ekolojik kod-trendi) · **Gerekçe:** Maruziyet-manipülasyonu yok; kod-benimsenme eğrisi yalnızca "artış = kod-kullanımı" okumasını taşır, MCAS-nedeni kurmaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kod-trendi); ayrıştırıcı veri yok. NOT: Hangi kodlu hastanın uzman-konsensus kriterini karşıladığı bilinmiyor (yazar ifadesi) → kod→tanı yönü kurulamaz.
- **İnsana çeviri mesafesi:** Kod-tarafı doğrudan-ABD (ölçülmüş-kod, ticari-sigortalı <65 ağırlıklı); tanı-tarafı uzak (validasyonsuz NOS %50.9 + konsensus-dışı-kriter-kullanımı + Medicaid/Medicare/>64 kapsam-dışı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Büyük idari claims-veri-tabanında mast-hücre-bozukluğu kodlarının prevalansını inceleyen ilk çalışma; 2017→2022'de 3.5 kat artış, artış D89.40-kaynaklı ve kadın-ağırlıklı; D89.40'ın özgül/validate kriteri yok; konsensus-dışı kriterlerle uygunsuz kod-kullanımı olabilir; klinisyenler kodları kesin-tanıya saklamalı; gelecek ICD-10 revizyonunda D89.40 'Concern for mast cell activation' olarak yeniden-sınıflanmalı; %2/%4/%10 varsayımıyla idiyopatik-MCAS nadir kalır."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** Yazarlar artışı hastalık-artışı olarak sunmaz, kod-kullanımı olarak sunar — mekanizma-iddiasına çevrilemez. %17-tipi paydasız prevalans tahminleri bu çalışmada VERİ değildir (çalışma kod-prevalansı ölçer, konsensus-doğrulaması yapmaz).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Kodlar validate değil (yazarların 1. kısıtı; D89.40 kriter-tanımlı değil). (2) Klonal + non-klonal + idiyopatik + HAT aynı sepette gruplandı (2. kısıt; HAT genetik-özellik, bozukluk değil). (3) Hasta-düzeyi granüler veri sınırlı (3. kısıt). (4) Medicaid/Medicare/sigortasız/>64 yaş hariç (4. kısıt). (5) Kodlu hastaların kaçının uzman-konsensus (Valent/ECNM-AIM, Gülen, AAAAI-2019) kriterini karşıladığı bilinmiyor.
- **İstatistik sorunları:** CI/güç/çoklu-karşılaştırma yok (sayımlar); küçük-baz %leri (CM 0.7→5.9) göreli-% şişirir (mutlak-farkla birlikte okunmalı); standardizasyon yalnızca <65 yaş + 2020 Sayımı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH K08 AI141691 (OII), 2020 AAAAI Foundation Faculty Development Award (OII), Thurston Arthritis Research Center (UNC), T35 DK007386, P30 DK034987; Iweala: Allakos/Blueprint/Novartis danışmanı + Genentech endüstri-yayını ortak-yazarı — sayımları geçersiz kılmaz.
- **Tekrarlanabilirlik (K10):** MarketScan Commercial (IBM Watson Health ©2022) + olgu-tanım kod-listesi + SAS 9.4 yöntemi metinde; bağımsız tekrar bu kayıt dışında yapılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur; öneri: kod-eseri hattı — D89.40-NOS-baskınlığı + %2–10 varsayımlı nadirlik)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur; NOT: "kod-artışı = hastalık-artışı" + paydasız-%17-popülasyon-prevalansı okumaları bu kayıtla elenir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (T452 tek-sorgu kilidi — yeni madencilik yok; adaylar: Valent-2022 JAIP PMID 35623575; Gülen-2021 JAIP; Weiler/AAAAI-2019 JACI; Buttgereit-2022 Allergy PMID 35364617; Zaghmout-2024 JAIP-IP PMID 38056692)
- **Açtığı veri açığı:** Konsensus-kriter-validasyonlu (consensus-2) claims-tabanlı MCAS insidans-serisi + popülasyon-temsili yıllık-triptaz/DXA boyuna MCAS-kohortu (HαT-ayrımlı, H1/steroid-doz-ayarlı) — D89.40-validasyonsuz-şişme kapatılmadan retrospektif seri ölçüm-geçerliği sakattır.

*K5-ilişkisi notu (hüküm değil, iz): "Seri yok" hükmü VERİLEMEZ — ICD/claims zaman-serisi VARDIR (Aleman-2025, 6-yıl, Fig 1/Fig 2 + E1/E2); ancak seri KOD-prevalans serisidir, konsensus-validasyonlu MCAS-hasta serisi değildir.*
