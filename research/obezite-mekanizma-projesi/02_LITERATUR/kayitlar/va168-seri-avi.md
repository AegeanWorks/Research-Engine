# ÇALIŞMA KAYDI — va168-seri-avi (T413 VA-168: kesintisiz-öğün-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (öğün-sıklığı/atıştırma × trend/zaman-serisi × obezite/BMI, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).

---

## KÜNYE
- **Başlık:** Kesintisiz öğün-sıklığı/atıştırma-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T413 VA-168)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri/aday VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır (bu turda yeni aday tam-metin Fig açılmadı; yalnızca Europe PMC REST core başlık-özet + core kayıt alanları + mevcut va168 tam-metin kayıtlarından alıntı) → **kayıt TASLAK, iddia üretmez**
- **Supplement okundu mu:** uygulanmaz (seri bulunamadı; aday suppl durumu bu turda core'dan çekilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T413 VA-168 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm yeni sayılar özet/başlık düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; VA-168 öğün-sıklığı ekseni)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (M-EBM adayı; bu turda eşleştime yapılmadı)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core/lite) + web araması (PubMed webfetch + Exa-denemesi); damga tarihi 2026-11-06
- **n:** ana sorgu 54 isabet (core, 54/54 başlık programatik okundu); tamamlayıcı TITLE sorgusu 0 isabet; web ~3 (PubMed sayfası zaman-çizelgesi + Exa kota-hatası)
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:("meal frequency" OR snacking OR "eating frequency") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 17093177, 26468490 — 2/2 bulundu, geri çekilme/düzeltme bayrağı YOK, ppublish) + başlık-özet üç-kavram eşleşme kontrolü + tamamlayıcı TITLE sorgusu + mevcut va168 tam-metin kayıtlarıyla çapraz kontrol (Popkin 2010, Kant 2015, Schultz 2025, El Alam 2026, O'Connor 2015, Cowan 2020, Berry/ZOE 2023)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) öğün-sıklığı/yeme-sıklığı/atıştırma-sıklığı + obezite/BMI/ağırlık EŞ-ZAMANLI ölçümü, (b) ≥2 zaman noktası Fig/Tab (kesintisiz seri: ulusal-kayıt, NHANES-dalga, claims, sentinel-ağ, ekolojik ITS), (c) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (d) tek-maruziyet-pencereli kohortlar + tek-kesitler SERİ SAYILMAZ, (e) maruziyet-TEKİL seriler (obezite kolu yok) SERİ SAYILMAZ
- **Ölçüm yöntemi:** başlık-özet taraması (54/54) + aday özet kontrolü (Kant 2006, Murakami 2015 core-kayıt) + PMID Europe PMC doğrulaması; yeni Fig açılmadı (figür düzeyi hüküm yok → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam) | — | 54 kayıt (2026-11-06 Europe PMC REST, resultType=core, pageSize=100) — 54/54 başlık programatik okundu, üç-kavramı birden taşıyan kesintisiz eş-seri YOK | — | — | — | Europe PMC REST (hitCount=54) |
| Uygun kesintisiz-öğün-obezite-serisi (≥2 zaman + sıklık/atıştırma + BMI/obezite eş-ölçümü) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| 54-başlık dökümü (üç-kavramın nerede geçtiği) | — | kesit/kohort (sıklık-obezite, trend sözcüğü özette: örn. 26468490, 29644954, 28630392, 31112114, 33081125) ~20; derleme/görüş (20112151, 24657181, 8968697) ~5; trend-maruziyetli ama obezite-kolu özette-yan (17093177, 18533071, 35893869, 38053298) ~6; ilgisiz (köpek-BIA 35993073, peynir-ambalaj 38608949, sedanter-derleme 24347578, sitalopram 12934982, MC4R 19153581, HIV 22519164 vb.) ~20+; kalan başlık-düzeyinde elenenler (çocuk-alerji, okul-yemeği, gece-vardiyası vb.) — hiçbirinde eş-zamanlı sıklık-trend + BMI-trend Fig/Tab sinyali YOK | — | — | — | Europe PMC REST 2026-11-06 (54 başlık listesi) |
| En yakın seri-1 (maruziyet-trend + obezite-korelatı, EŞ-SERİ DEĞİL) | — | Kant & Graubard 2006 AJCN (PMID 17093177, PMCID PMC1785328, doğrulanmış ppublish; n=39.094, NHANES 1971–2002, 4 dalga): kadın yeme-epizodu 4,90 (1971–75) → 5,04 (1999–2002; Ptrend=0,002); kahvaltı-bildirimi düşüş (iki cinsiyet Ptrend<0,0001); erkek atıştırma-bildirimi düşüş-yönlü; miktar (g) + enerji-yoğunluğu obezitenin bağımsız pozitif korelatı (Ptrend<0,0001); yazar-sonucu: sıklık/atıştırma/akşam-yemede BÜYÜK artış YOK; miktar/yoğunluk yörüngesi obezite-prevalansına "roughly parallel" (nitel); yöntem-değişimi uyarısı. EŞ-ZAMANLI K8'li Fig/Tab YOK (bu turda Fig açılmadı → TASLAK) | +0,14 epizod (kadın) | ~+%3 | Ptrend yukarıda (özet; TASLAK) | özet (core-kayıt; eş-seri değil) |
| Maruziyet-TEKİL seri-1 (kilo kolu YOK, mevcut tam-metin kayıt) | — | Popkin & Duffey 2010 AJCN (va168-2010-popkin-ogun-sikligi tam-metin kaydı): ABD 1977→2006, EO/gün medyan ~4→~5 (mod 3→5; +1,0 EO/gün, p≤0,001); EO-arası ~4,5→~3,5 sa (−1,0 sa); atıştırma-enerjisi +276 kcal/gün (yetişkin). Obezite/BMI-trend kolu YOK (pencere ölçülmedi, nedensellik kurulmadı) | +1,0 EO/gün | — | p≤0,001 | mevcut tam-metin kayıt Tab 2/Fig 1–3 (eş-seri değil) |
| Maruziyet-TEKİL seri-2 (kilo kolu YOK, mevcut tam-metin kayıt) | — | Kant & Graubard 2015 JAND (va168-2015-kant-yeme-penceresi tam-metin kaydı): ABD 1971–2010, 9 NHANES dalgası n=62.298; pencere erkek 13,2→12,6 sa (−0,6 sa), kadın 12,5→12,0 sa (−0,5 sa; Ptrend<0,0001); atıştırma-enerji-payı erkek +%3, kadın +%5 puan; toplam EO (etiket-tanımı) düz. Obezite-trend Fig YOK | −0,6 / −0,5 sa | ~−%4–5 | Ptrend<0,0001 | mevcut tam-metin kayıt Tab 2–5 (eş-seri değil) |
| Elenebilir pozitif-kesit (seri DEĞİL) | — | Murakami & Livingstone 2015 J Nutr (PMID 26468490, doğrulanmış ppublish): NHANES 2003–12 kesiti n=18.696; EI:EER-ayarlı ≥5 vs ≤3 EF → fazla-kilo/obezite OR erkek 1,54 (1,23–1,93; Ptrend=0,003), kadın 1,45 (1,17–1,81; Ptrend=0,001); santral-obezite OR 1,42 / 1,29. TEK dönem, trend-Fig YOK | — | — | GA/p yukarıda (özet; TASLAK) | özet (kesit; eş-seri değil) |
| Tamamlayıcı TITLE sorgusu (ekolojik seri yakalama) | — | `TITLE:("meal frequency" OR snacking OR "eating frequency") AND TITLE:(trend OR "time series") AND TITLE:(obesity OR BMI)` → 0 isabet (2026-11-06, lite) — başlık-düzeyinde ekolojik eş-seri sinyali YOK | — | — | — | Europe PMC REST (hitCount=0) |
| Aleyhte veri-1 (koruyucu gradyan + kırılganlık, tam-metin) | — | Schultz ve ark. 2025 Eur J Nutr (va168-k5a-2025-schultz-temporal-koruyucu tam-metin kaydı): adölesan ≥6 EO → overweight+obezite OR 0,44 (%95 GA 0,28–0,68); ≤3 EO OR 1,80 (1,45–2,24); misreporter-hariç duyarlılıkta sıklık-ilişkisi NS'e döndü | −%56 odds / +%80 odds | — | GA yukarıda (kayıt Tablo 3–4/Fig 1) | mevcut tam-metin kayıt (kesit null-kırılganlığı; seri-karşıtı) |
| Aleyhte veri-2 (kompozisyon-null, tam-metin) | — | El Alam ve ark. 2026 Cureus (va168-k5a-2026-elalam-ogun-sikligi-null tam-metin kaydı): obez-klinik n=320; yağ% ANOVA F=0,504, p=0,604, η²=0,003; kas% F=2,321, p=0,100, η²=0,012 — SIKLIK-null | ≤1,7 puan fark | — | p/η² yukarıda | mevcut tam-metin kayıt Fig 1–3 (seri-karşıtı) |
| Aleyhte veri-3 (işaret-tersinmesi + tür-ayarıyla null, tam-metin) | — | O'Connor ve ark. 2015 Br J Nutr Fenland (va168-k5b-2015-oconnor-fenland-ters tam-metin kaydı): normal-kiloluda birim-sıklık β −0,41 % yağ (E/K GA null-dışı); obezde +0,80 cm bel (kadın); BMI×sıklık + atıştırmalık-türü ayarıyla TÜM β null ("attenuated all to null, results not shown") | işaret-tabakaya-bağımlı | — | GA Fig 1/Tab 2'de | mevcut tam-metin kayıt (kesit; seri-karşıtı) |
| Aleyhte veri-4 (dört-tanımda çoğunluk-null, tam-metin) | — | Cowan ve ark. 2020 PLoS One NHANES 2013–16 (va168-k5b-2020-cowan-nhanes-tanim tam-metin kaydı): 4 tanımda sıklık BMI-kategorisinde FARKLI DEĞİL; OR'lar P<0,001 eşiğinde TÜMÜ NULL; farklılaşan sıklık değil atıştırmalık-başına-enerji (kadın obez +16,5–18,0 kcal/atıştırma, P<0,001) | +16,5–18,0 kcal/atıştırma | +%21–24 | P<0,001 (enerji-farkı) | mevcut tam-metin kayıt Tab 3–5/Fig 1 (tanım-eseri; seri-karşıtı) |
| Aleyhte veri-5 (sıklık/miktar tam-null, tam-metin) | — | Berry/Bermingham ve ark. 2023/2024 Eur J Nutr ZOE-PREDICT (va168-k5b-2023-berry-zoe-siklik-null tam-metin kaydı): sıklık-BMI-tabakası P=0,43; sıklık/miktar Suppl Tab 3'te TÜM kan+antropometride NULL; sağ-kalan tek gece-HbA1c +0,08 puan (FDR P=0,008) | +0,08 HbA1c (gece) | — | P/Tab yukarıda | mevcut tam-metin kayıt Fig 2C/Suppl Tab 3,9 (seri-karşıtı) |
| Tamamlayıcı web araması | — | PubMed webfetch `"meal frequency" trend obesity time series` (2026-11-06): zaman-çizelgesi 2010:2 / 2015:1 / 2026:0; sayfa-düzeyinde eş-seri sinyali YOK. Exa-websearch denemesi KOTA-HATASI (402: free allowance exhausted $10,02/$10,00) — derin-web tamamlanamadı | — | — | — | web (2026-11-06; kota-hatası notlu) |
| PMID doğrulama | 2/2 bulundu | 17093177, 26468490 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (2/2) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (ortak seri yok; aleyhte OR/β/GA'lar mevcut tam-metin kayıtlardan alıntı, bu turda yeniden-digitize edilmedi; yeni aday özet-sayıları TASLAK)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (sıklık/atıştırma × kilo) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Maruziyet-tekil K8 yalnızca mevcut kayıtlarda kısmi (Popkin: baz ~4 EO/gün + n=36.846/28.404 dalga-paydaları + ~5 mutlak; Kant 2015: baz 13,2/12,5 sa pencere + n=62.298) ancak obezite kolu olmadığı için üçlü-kritere girmez. Kant 2006 özet-bazı (4,90 epizod + n=39.094) Fig/Tab'dan doğrulanmadı.
- **Doz–yanıt (K4):** uygulanmaz (seri yok). NOT (kesit-içi, seri-dışı): Schultz monoton-ters gradyan (≤3/4–5/≥6) + Cowan 0/1/2/3/4+ dalgalı-null + ZOE 0/1/2/>2 düz-null — üçü de tek-dönem doz-kategorisidir, popülasyon-seri doz-yanıtı değildir.
- **Zaman seyri:** ≥2 zaman-noktalı sıklık/atıştırma + BMI/obezite EŞ-SERİSİ 54+0+mevcut-kayıt taramasında YOK. Maruziyet-tekil seriler 30–40 yıllık nokta taşır (Popkin 1977–2006; Kant 1971–2010; Kant-Graubard 1971–2002) ancak kilo kolu taşımaz.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 başlık-düzeyinde (54/54); 54'ün tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir; web derin-kesim kotalı (Exa 402)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı yeni sayı taşınmadı; aleyhte sayılar mevcut kayıtların Tab/Fig'lerinden alıntıdır)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) öğün-sıklığı/yeme-sıklığı/atıştırma + obezite/BMI EŞ-SERİSİ YOK. En yakın isabet (Kant & Graubard 2006, NHANES 1971–2002) gerçek bir maruziyet-trend serisidir ancak obezite kolu yalnızca kesitsel-korelat + nitel-paralellik cümlesidir ("roughly parallel"), K8'li eş-Fig/Tab değildir. Mevcut maruziyet-tekil seriler (Popkin 1977–2006 +1,0 EO/gün; Kant 2015 pencere −0,6/−0,5 sa) kilo kolu taşımaz. Elenebilir pozitif-kesit (Murakami 2015 OR 1,54/1,45) tek-dönemlidir. Tamamlayıcı başlık-sorgusu 0 isabetle yokluğu destekler.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "sıklık-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Kant 2006'daki "büyük artış YOK" sonucu yöntem-değişimi uyarısıyla birlikte okunmalıdır (yazarın kendi kısıtı; erken-dalga kâğıt-kalem vs sonradan bilgisayar-destekli + etiket-kırılması). Popkin (+1,0) ile Kant-2006 (kadın +0,14) / Kant-2015 (toplam-EO düz) arasındaki SAYI-FARKI tanım-eseridir (herhangi-kalorili vs etiket-tanımı; Cowan'da tanım sıklığı ~2 kat oynatır: 1,4→2,9/gün) — tek-tanımdan tarihsel-artış okunamaz. Aleyhte null'lar (Schultz OR 0,44-koruyucu ama misreporter-hariç NS; O'Connor tür-ayarıyla tam-null; Cowan katı-eşikte tam-null; ZOE Suppl-Tab-3 tam-null) seri-null'u olarak OKUNAMAZ (kohort/kesit null'u, seri yokluğundan ayrı); tersine sıklık-öncülüğü (lead-indicator) olarak da OKUNAMAZ (kesitsel + işaret-tersinmesi + tür/enerji-karışması).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: kod-varlığı ≠ tanı-kararlılığı türünden sınıflama-kayması burada anket-tanım-kaymasıdır (etiket-granülarite artışı + AMPM-duyarlılığı + içecek/≥50-kcal eşiği + öz-tanım-kültürü); serilerde yöntem-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Kant & Graubard 2006: miktar + enerji-yoğunluğu obezitenin bağımsız korelatıdır; sıklık/atıştırma/akşam-yemede büyük artış yoktur; miktar/yoğunluk yörüngesi obezite-prevalansına kabaca paraleldir (yöntem-uyarılı). Murakami & Livingstone 2015: yüksek EF/MF/SF fazla-kilo/santral-obeziteyle ilişkilidir (EI:EER-ayarlı; prospektif tekrar gerekli). Hiçbir yazar-iddiasında sıklık × kilo EŞ-SERİSİ yoktur. Mevcut tam-metin kayıtların yazar-iddiaları kendi kayıtlarındadır (Schultz "faydalı olabilir" + O'Connor yön-kararsızlığı + Cowan "çoğunluk null" + Berry "kalite/zamanlama hedeflenebilir" — bu turda yeniden-hüküm verilmedi).
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — yeni Fig açılmadı) · **Fark nerede:** tam-metin Fig/Tab okunmadan uyum hükmü verilemez (D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + TITLE + PubMed-webfetch/kotalı-Exa; 54 isabetin tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); yeni Figler yeniden-digitize edilmedi (D4 tavan); yeni aday özetleri tam-metin doğrulanmadı (TASLAK); aleyhte sayılar mevcut kayıtların Tab/Fig'lerinden alıntıdır (bu turda yeniden-ölçülmedi); NHANES-dalga serileri yanıt-oranı + yöntem-kırılması + etiket-granülarite + tek-gün-recall taşır.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); aday Ptrend/OR CI'ları özet düzeyinde taşındı, iddia üretilmiyor.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama kaydının kendisi için fon beyanı yok; adayların fon beyanı bu turda okunmadı (Kant 2006 core-kayıtta NIDDK R21-DK069413 + intramural; Murakami 2015 MEXT 15K16213 — kayıt-notu, hüküm-değil).
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount'lar (54 / 0) + PMID-doğrulamalar (2/2) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur; NOT: "kesintisiz öğün-sıklığı-obezite serisi var" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Kant AK, Graubard BI 2006 AJCN (PMID 17093177, PMCID PMC1785328, açık-erişim) — maruziyet-trend Fig/Tab K8 adayı (eş-seri değil, bu turda Fig açılmadı); Murakami K, Livingstone MBE 2015 J Nutr (PMID 26468490) — kesit-OR adayı (seri değil); mevcut va168 tam-metin kayıtları (Popkin 2010, Kant 2015, Schultz 2025, El Alam 2026, O'Connor 2015, Cowan 2020, Berry/ZOE 2023) — aleyhte/tanım-eseri Fig kaynakları.
- **Açtığı veri açığı:** öğün-sıklığı/atıştırma + BMI/obezite eş-zamanlı ulusal-kayıt/NHANES-dalga/sentinel serisi (≥2 zaman noktası, K8'li, tanım-sabitli: etiket + ≥50-kcal + içecek-kuralı duyarlılıklı) YOK; bu açık kapatılmadan VA-168 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---
- **Arama damgası:** Europe PMC REST `TITLE_ABS:("meal frequency" OR snacking OR "eating frequency") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI)`, 2026-11-06 (hitCount=54, core, 54/54 başlık okundu); tamamlayıcı `TITLE:("meal frequency" OR snacking OR "eating frequency") AND TITLE:(trend OR "time series") AND TITLE:(obesity OR BMI)` 2026-11-06 (hitCount=0, lite); web 2026-11-06 PubMed-webfetch (2010:2/2015:1/2026:0) + Exa-kota-hatası (402).
