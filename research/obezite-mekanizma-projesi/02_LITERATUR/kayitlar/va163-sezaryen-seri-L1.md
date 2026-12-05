# ÇALIŞMA KAYDI — va163-sezaryen-seri-L1 (T453 VA-163)

> Arama dizesi (1990-2026): `cesarean delivery rate time series country (United States 1970-2020 OR OECD) elective emergency` — 2026-11-06 çalıştırıldı; web-arama sağlayıcı kotası (402 ×2) nedeniyle doğrudan birincil-kaynak tam-metnine geçildi; EN İYİ 1 birincil kaynak figür+supplement düzeyinde okundu.
> Kural K1: Aşağıdaki VERİ sayıları Fig/Tab/tam-metin-gövdeden gelir; abstract cümlesi veri değildir.

---

## KÜNYE
- **Başlık:** The Increasing Trend in Caesarean Section Rates: Global, Regional and National Estimates: 1990–2014
- **Yazarlar / yıl / dergi:** Betrán AP, Ye J, Moller A-B, Zhang J, Gülmezoglu AM, Torloni MR / 2016 / PLoS One 11(2):e0148343
- **DOI / PMID:** 10.1371/journal.pone.0148343 / PMID 26849801
- **Tam metne erişildi mi:** evet (PLOS açık-erişim tam metin; Fig 1 + Fig 2 lejantları + Tablo 1 + Tablo 2 + Yöntem/Sonuç gövdesi okundu)
- **Supplement okundu mu:** kısmen (S1 File ülke-nokta + kaynak listesi ve S2 File analiz-veriseti varlık/açıklama düzeyinde doğrulandı; PDF hücreleri yeniden-digitize edilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T453 VA-163

## SINIFLANDIRMA
- **D kodu:** D0 önerisi (ekolojik ulusal-hız zaman-serisi + bölgesel ağırlıklı tahmin; birey-düzeyi maruziyet yok — GUIDELINE §3.1, ana oturum hükmeder)
- **E kodu:** E4 önerisi · **Gerekçe:** kullanılan doz = yok (popülasyon sezaryen hızı %) ; insanda ölçülen aralık = ülke-hızları %0,9–%56,4 aralığı ; oran = kurulamaz (ekolojik)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: ülke sezaryen-hız serisi; VA-163 sezaryen ekseni arka-planı)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir
- **Rakip model bağlantısı:** M-OBS (gözlemsel ekolojik; endikasyon-karıştırıcısı ayrıştırılmamış)

## TASARIM
- **Model sistemi:** insan popülasyonu; 150 ülke güncel-hız (2010 canlı-doğum ağırlıklı) + 121 ülke trend-analizi (1990–2014); gelişmiş ülkelerde vital-istatistik/ulusal rapor, gelişmekte olanlarda DHS/MICS, Avrupa'da WHO-HFA-DB
- **n:** toplam 150 ülke (%96,1 canlı-doğum kapsamı); trend-kümesi 121 ülke (%90 canlı-doğum); ülke başına ≥2 nokta ve ≥10-yıl açıklık şartı ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** 1990–2014 (24 yıl); güncel-kesit için 2005–2014 arası en-son nokta kullanıldı
- **Maruziyet / müdahale:** takvim-zamanı (ekolojik); doz/müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tek-kollu seri; Gine/Nijerya düşüş + Zimbabve sabit doğal-karşıtlar olarak metinde)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (gözlemsel derleme)
- **Birincil sonlanım (önceden belirlenmiş):** ulusal sezaryen hızı = sezaryen-doğum / canlı-doğum ×100; bölgesel ağırlıklı-ortalama + mutlak-fark + yıllık-ortalama-artış-hızı (AARI = [(an/am)^(1/(n-m))]−1)
- **Ölçüm yöntemi:** ulusal-temsili hız derlemesi + canlı-doğum-ağırlıklı bölgesel ortalama + lineer-interpolasyonla Fig 2 eğrileri (1990-verisi yoksa ilk-hıza sabit, 2014-verisi yoksa son-hıza sabit varsayımı)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel derleme; K9 ön-kayıt yok; veri-toplama kapanışı 15-04-2015

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan ekolojik seri — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Küresel ortalama hız, güncel-kesit (150 ülke) | — | %18,6 (en-az-gelişmiş %6,0; daha-gelişmiş %27,2) | — | — | — | Tablo 1 + gövde §3 |
| Küresel trend 1990→2014 (121 ülke) | %6,7 (1990) | %19,1 (2014) | +12,4 puan | AARI %4,4/yıl | — | Tablo 2 + Fig 2 |
| Kuzey-Amerika trendi (ABD'yi içerir) | %22,3 (1990) | %32,3 (2014) | +10,0 puan | AARI %1,6/yıl (en-düşük bölge) | — | Tablo 2 + Fig 2 |
| ABD güncel-hız (ülke-noktası) | — | %32,8 | — | — | — | gövde §3 + S1 File (ülke-satırı) |
| Bölgesel güncel-hızlar | — | Latin-Amerika/Karayipler %40,5; Okyanusya %31,1; Avrupa %25,0; Asya %19,2; Afrika %7,3 (Kuzey-Afrika %27,8 vs Sahra-altı %3,5) | — | — | — | Tablo 1 + Fig 1 + Fig 2 |
| En-yüksek ülke-hızları (bölge-liderleri) | — | Dominik %56,4; Brezilya %55,6; Mısır %51,8; Türkiye %47,5; İtalya %38,1 (Avrupa-lideri); Yeni-Zelanda %33,4 | — | — | — | gövde §3 + S1 File |
| En-düşük-artış ülkeleri | — | Finlandiya +<%2 puan (AARI %0,4); Zambiya +%0,5 puan; Norveç/İzlanda ~+%4,5 puan | — | — | — | gövde §3 |
| Azalan/sabit ülkeler | — | Gine %3,3→%2,4; Nijerya %2,9→%2,0 (azalan); Zimbabve %6 sabit | −0,9/−0,9/0 puan | — | — | gövde §3 + S1 File |
| Elektif vs acil ayrımı | — | YOK: bu makalede elektif/acil (pre-labour vs intrapartum) tabakası verilmedi; yalnızca gelecek-standart olarak Robson-10-grup (doğum-başlangıcı: spontan/indüklenmiş/pre-labour-CS) önerisi | — | — | — | Tartışma §4 + WHO-RHR-15.02 atfı |

- **Dağılım ölçüsü:** hızlar % (ağırlıklı-ortalama); CI/dağılım raporlanmadı
- **Baz değer (baseline) ve mutlak ölçek (K8):** KURULDU: küresel baz %6,7 (1990); Kuzey-Amerika baz %22,3; payda = ülke canlı-doğumları (2010 WPP ağırlığı); ABD baz-hücresi bu makalede 1970'e inmez
- **Doz–yanıt (K4):** uygulanamaz (0 doz-seviyesi; ekolojik zaman tek-ekseni)
- **Zaman seyri:** 24-yıllık yıllık-interpolasyonlu eğriler (Fig 2); 2014-sonrası düzleşme yazar-uyarısıyla interpolasyon-artefaktıdır (stabilizasyon olarak okunamaz)
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** trend-kapsamı %90 (güncel %96,1); Sahra-altı + en-az-gelişmişlerde boylamsal-kapsam düşük (%81,8 Afrika-trend, %74,5 en-az-gelişmiş); Okyanusya güncel-kapsam %62,3 (Avustralya+Y-Zelanda-ağırlıklı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 ülke-harita hücreleri + Fig 2 yıl-hücreleri yeniden-digitize edilmedi (lejant + Tablo karşılıkları taşındı); S1/S2 hücre-hücre taşınmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 1990–2014'te sezaryen-hızları Gine/Nijerya hariç tüm trend-ülkelerinde arttı; küresel +%12,4 puan, Kuzey-Amerika +%10,0 puan ile en-yavaş-yıllık-artışlı bölge; ABD %32,8 ile Kuzey-Amerika ortalamasına yapışık; bölgesel-makas (Latin-Amerika %40,5 vs Afrika %7,3) VA-163 arka-planı için ülke-seviyesi baz verir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** ABD 1970–2020 tam-serisini GÖSTERMİYOR (bu L1 yalnızca 1990–2014 penceresini kurar; 1970–1990 + 2014–2020 için NCHS/OECD vital-istatistik gerekir); elektif/acil ayrımı GÖSTERMİYOR (Robson-önerisi veri değildir); Fig 2-sonu düzleşmesi stabilizasyon DEĞİLDİR (yazarın kendi interpolasyon-uyarısı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ekolojik hız-derlemesi; birey-düzeyi maruziyet-sonlanım bağı kurulamaz
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon-hızları; mekanizma/doz yok; DHS/MICS anket-penceresi (doğumdan 2–5 yıl önce) ile vital-istatistik-karışımı taşınabilirliği sınırlar

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** küresel sezaryen-kullanımı "unprecedented levels"e ulaştı; en-az-gelişmişler dışındaki hızlar tıbben-gerekçelendirilebilir eşiğin üstünde; gereksiz-sezaryenlerin akılcı-azaltılması zaman ve çaba gerektirir; tesis-seviyesinde Robson-sınıflaması küresel-standart olarak izlenmeli.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** artış-tanımı Tablo 2 + Fig 2 ile tutarlı; ancak "gerekçelendirilebilir eşik-üstü" klinik-eşik hükmü bu makalenin hız-verisinden değil WHO-2015 eşik-tartışmasından gelir.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** çok-kaynaklı derleme (DHS/MICS anket-penceresi vs vital-istatistik); ülke-içi tek-kaynak kuralı kaynak-içi-tutarlılık sağlar ama kaynaklar-arası heterojeniteyi gidermez; lineer-interpolasyon + uç-değer-taşıma Fig 2'de yapay-düzleşme üretir; 2005-öncesi veri dışlama + 2005–2008 son-noktalı ülkelerde düşük-tahmin eğilimi (yazar-beyanı).
- **İstatistik sorunları:** hızlara CI yok; çoklu-karşılaştırma yok; standardize-etki yok; bölgesel-ortalamalar ülke-içi eşitsizliği gizler (Kuzey vs Sahra-altı-Afrika örneği).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon beyanı yok; çıkar-çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** ülke-nokta + kaynak S1 File'da, analiz-veriseti S2 File'da; veri-kapanış 15-04-2015 damgalı; bu kayıtta bağımsız tekrar yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** ana oturum doldurur
- **Bu çalışmanın zayıflattığı iddia(lar):** ana oturum doldurur
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Betrán 2021 BMJ Glob Health (1990–2018 + 2030-projeksiyonu; 1970–1990 ABD uzantısı için değil); Martin/Osterman NCHS Natality (ABD 1970–2020 vital-seri); OECD Health Statistics caesarean (OECD ülke-serisi); Vogel 2015 Lancet Glob Health (21-ülke Robson-trendi; elektif/acil-vekil adayı)
- **Açtığı veri açığı:** ABD 1970–2020 kesintisiz vital-seri + OECD ülke-paneli + Robson Grup-2b (pre-labour) vs intrapartum ayrımlı elektif/acil serisi bu L1'de YOK
