# ÇALIŞMA KAYDI — Driscoll & Gregory 2020, ABD prepregnancy obezite 2016–2019 (NVSS, DB392)

## KÜNYE
- **Başlık:** Increases in Prepregnancy Obesity: United States, 2016–2019
- **Yazarlar / yıl / dergi:** Driscoll AK, Gregory ECW / 2020 / NCHS Data Brief, no 392 (National Center for Health Statistics)
- **DOI / PMID:** DOI yok / PMID 33270551
- **Tam metne erişildi mi:** evet (CDC DB392 sayfası tam metin + PDF; 2026-11-06 doğrulandı; not: öngörülen websearch sağlayıcısı 429 verdiği için aynı arama dizesi OpenAlex/Europe PMC üzerinden çalıştırılıp tam metin ve supplement doğrudan çekildi)
- **Supplement okundu mu:** evet (db392-tables-508.pdf, 4 sayfa — Figür 1–4'ün tamamının yıl × grup veri tabloları)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T455 (VA-165 maternal seri L1)

## SINIFLANDIRMA
- **D kodu:** D9 (ulusal tekrarlı kesitsel doğum-sicil serisi, nüfus sayımı; nedensellik için değil VA-165 zamanlama kapısı için kullanılır)
- **E kodu:** E3 · **Gerekçe:** boy+kilo anne öz-bildirimi (doğum sertifikası sorusu); ölçülmüş antropometri yok, obezite yönünde aşağı-yanlılık bilinir → E1/E2 değil
- **İlgili katman(lar):** L1 (fenotip — maternal prepregnancy obezite prevalansı)
- **İlgili hipotez kartı/kartları:** H22 (doğum ağırlığı), H19/H20/H21 gelişimsel aile; VA-165 maternal seri L1 öncülü
- **Rakip model bağlantısı:** M-DEV (test edilen zamanlama kolu); M-EBM/M-NEAT dışı

## TASARIM
- **Model sistemi:** ABD'de doğum yapan tüm kadınlar (tüm eyaletler + DC; 50 eyalet + DC, 2016 ilk tam-kapsam yılı)
- **n:** toplam ~15.2 milyon canlı doğum kaydı (2016 ~3.95M → 2019 ~3.75M/yıl bandı; NVSS natality dosyası nüfus sayımı) ; **biyolojik replikat** yok (gözlemsel sayım) / teknik replikat yok
- **Süre:** 4 yıl kesitsel tekrar (2016, 2017, 2018, 2019)
- **Maruziyet / müdahale:** takvim dönemi (seküler trend); obezite = BMI ≥30.0 (anne-bildirimli gebelik-öncesi kilo + boy)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel seri); ırk/Hispanik köken, yaş, eğitim alt grup kırılımları var
- **Randomizasyon:** yok · **Körleme:** yok (rutin sicil verisi)
- **Birincil sonlanım (önceden belirlenmiş):** prepregnancy obezite prevalansının 2016–2019 trendi + alt grup ve eyalet kırılımları
- **Ölçüm yöntemi:** anne öz-bildirimi ("bebeğe gebe kalmadan hemen önceki kilonuz? / boyunuz?") → BMI hesabı (kg/m²)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel sürvey; K9 sonlanım kayması yok)

### Tasarım kontrol listesi
- Gözlemsel seri; kontrol-diyeti listesi uygulanmaz. Not: eğitim analizleri 25 yaş+ ile sınırlı; ırk sınıflaması 1997 OMB standardı, tek-ırk tanımı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 2016 | 2019 | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Toplam prepregnancy obezite | %26.1 | %29.0 | +2.9 puan | +%11 | artan trend p<0.05 (Cochran–Armitage); CI/SE raporlanmamış | Fig 1 + Tab 1 (ara yıllar: 2017 %27.1, 2018 %28.1) |
| Non-Hispanik beyaz | %24.1 | %26.6 | +2.5 puan | ~+%10 | trend p<0.05; tüm ırk grupları arası fark p<0.05 | Fig 1 + Tab 1 |
| Non-Hispanik siyah | %36.4 | %39.1 | +2.7 puan | ~+%7 | trend p<0.05; her yıl en yüksek grup | Fig 1 + Tab 1 |
| Hispanik | %28.9 | %32.4 | +3.5 puan | ~+%12 | trend p<0.05 | Fig 1 + Tab 1 |
| Yaş <20 | %18.1 | %20.5 | +2.4 puan | ~+%13 | trend p<0.05; her yıl en düşük grup | Fig 2 + Tab 2 |
| Yaş 20–29 | %27.2 | %30.4 | +3.2 puan | ~+%12 | trend p<0.05 | Fig 2 + Tab 2 |
| Yaş 30–39 | %25.8 | %28.3 | +2.5 puan | ~+%10 | trend p<0.05 | Fig 2 + Tab 2 |
| Yaş 40+ | %28.0 | %30.4 | +2.4 puan | ~+%9 | trend p<0.05 | Fig 2 + Tab 2 |
| Eğitim lise ve altı (25+) | %33.2 | %36.5 | +3.3 puan | ~+%10 | trend p<0.05 | Fig 3 + Tab 3 |
| Eğitim biraz kolej (25+) | %34.2 | %37.5 | +3.3 puan | ~+%10 | trend p<0.05 | Fig 3 + Tab 3 |
| Eğitim önlisans (25+) | %30.7 | %34.1 | +3.4 puan | ~+%11 | trend p<0.05 | Fig 3 + Tab 3 |
| Eğitim lisans (25+) | %19.0 | %21.5 | +2.5 puan | ~+%13 | trend p<0.05 | Fig 3 + Tab 3 |
| Eğitim yüksek lisans+ (25+) | %15.3 | %17.3 | +2.0 puan | ~+%13 | trend p<0.05 | Fig 3 + Tab 3 |
| Eyalet aralığı 2019 | DC %22.6 (en düşük) | Mississippi %37.6 (en yüksek) | — | artış %4–22 bandı | 49 eyalet + DC artış p<0.05; Vermont artış yok (%27.3→%28.6, +%4.8 ns) | Fig 4 + Tab 4 |
| En büyük göreli eyalet artışı | Arkansas %29.0 | %35.5 | +6.5 puan | +%22.4 | p<0.05 | Fig 4 + Tab 4 |

- **Dağılım ölçüsü:** belirtilmemiş (nüfus sayımı; SE/CI raporlanmamış, yalnızca iki-yönlü z-testi ve Cochran–Armitage trend testi p<0.05)
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2016 %26.1 ≈ her 4 doğumdan 1'inden fazla; 2019 %29.0 ≈ 10 kadından ~3'ü
- **Doz–yanıt (K4):** yok (dönem kategorik); tüm kırılımlarda monoton artış (4/4 yıl yükselen çizgiler)
- **Zaman seyri:** yıllık adımlar ~+1.0 puan/yıl (toplam: 26.1 → 27.1 → 28.1 → 29.0)
- **Etki büyüklüğü (standardize):** popülasyon prevalans kayması; 3 yılda +2.9 puan (+%11 göreli)
- **Dropout / kayıp veri:** BMI'si bilinmeyen kayıtların oranı raporda verilmemiş; analiz dışı bırakılmış (oran yok → K8 uyarısı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok — tüm figür değerleri supplement tabloda sayısal mevcut; eyalet tablosu tamamı Tab 4'te (yukarıda uçlar özetlendi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2016–2019'da ABD'de prepregnancy obezite kesintisiz arttı (%26.1→%29.0); artış tüm ırk, yaş, eğitim ve (Vermont hariç) tüm eyaletlerde görüldü. En yüksek mutlak düzey non-Hispanik siyah kadınlarda (%39.1), en hızlı göreli artış en düşük gruplarda (20 yaş altı +%13, lisans+ +%13).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Obezite salgını gebeleri es geçti" demiyor — tam tersi. Ayrıca bu seri tek başına fetal-programlama nedenselliği kurmaz (anne-fetüs karıştırıcıları ayarlanmamış, kesitsel tekrar).
- **Nedensellik etiketi (K6):** KORELE (pozitif seküler trend) · **Gerekçe:** tekrarlı kesitsel nüfus sayımı; bireysel nedensellik kurulamaz ama VA-165'in popülasyon-zamanlama kapısını (maruziyet yaygın ve artıyor) test eder
- **Ters nedensellik kontrolü (K7):** uygulanmaz (prevalans sürveyi; ters yön sorusu yok)
- **İnsana çeviri mesafesi:** doğrudan ABD doğum popülasyonu; çeviri mesafesi yok; ama öz-bildirim BMI gerçek prevalansı düşük gösterir (yanlılık yönü biliniyor: aşağı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "During 2019, almost 3 in 10 (29.0%) women had obesity prior to becoming pregnant, an 11% increase from 2016 that continued the pattern seen prior to 2016." + artışın tüm yaş/ırk/eğitim gruplarında ve Vermont hariç tüm eyaletlerde görüldüğü.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok; özet sayıları supplement tablolarla birebir uyumlu (toplam 26.1→29.0; DC 22.6 / Mississippi 37.6; Arkansas +%22)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** BMI anne öz-bildirimi (boy yukarı, kilo aşağı yanlılığı → obezite prevalansı sistematik düşük tahmin); BMI bilinmeyen kayıtların oranı ve ele alınışı raporda yok; 2016 öncesi ulusal karşılaştırılabilirlik yok (revize doğum sertifikası geçişi — 2016 ilk tam-kapsam yılı); kesitsel tekrar, bireysel takip yok
- **İstatistik sorunları:** CI/SE/dağılım raporlanmamış (nüfus sayımı gerekçesiyle); çoklu alt grup karşılaştırmasında düzeltme belirtilmemiş; eyalet haritası (Fig 4) göreli % değişim vurgulu — mutlak düzey haritası ile birlikte okunmalı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** intramural NCHS; kamu sürveyi, beyan yok
- **Tekrarlanabilirlik (K10):** seri-içi tutarlı (4/4 yıl monoton); önceki serilerle yön uyumlu — Fisher 2013 (20 eyalet, 2003–09 artışı), Deputy 2018 (normal-kilo azalışı 2011–15, ters-yüz doğrulama), Branum 2016 (2014 kesiti); atıf sayısı 149 (Europe PMC)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** VA-165 maternal seri L1 öncülü (maternal prepregnancy obezite yaygın ve 2016–19'da artıyor)
- **Bu çalışmanın zayıflattığı iddia(lar):** "maternal obezite artışı durdu/plato" öncülü
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Fisher SC 2013 Prev Med (20 eyalet 2003–09 trendi); Deputy NP 2018 MMWR (2011–15 normal-kilo trendi); Branum AM 2016 NVSR v65n6 (2014 kesiti); güncel uzatma varsa NVSS natality 2020+ serisi (veri açığı)
- **Açtığı veri açığı:** 2020 sonrası ulusal prepregnancy obezite serisi (bu kayıt 2019'da bitiyor) + BMI bilinmeyen oranı + ölçülmüş-BMI doğrulama alt çalışması
