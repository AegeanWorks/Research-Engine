# ÇALIŞMA KAYDI — va189s-seri-avi (T437 VA-189 GERÇEK: kesintisiz-protein-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (protein × trend/"time series" × obesity/BMI/FGF21, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen / Fig açılmayan bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).

---

## KÜNYE
- **Başlık:** Kesintisiz protein-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T437 VA-189)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri-adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır (bu turda tam-metin Fig açılmadı; yalnızca Europe PMC REST lite/core başlık-özet + web özetleri) → **kayıt TASLAK, iddia üretmez**
- **Supplement okundu mu:** uygulanmaz (seri bulunamadı; aday suppl durumu bu turda Yancy'de hasSuppl=N, diğerlerinde core'dan çekilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T437 VA-189 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; analit PLH/FGF21/ABD-protein-oranı)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core/lite) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu 1358 isabet (core); TITLE-üçlü 0; daraltılmış "time series" 19; protein-intake/leverage/ratio 87; FGF21+protein 380; web ~16 tekil aday
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(protein) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI OR FGF21)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 23324441, 21310830) + başlık-özet üç-kavram eşleşme kontrolü + web (tamamlayıcı sorgular)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) protein + trend/"time series" + obesity/BMI/FGF21 eş-zamanlı ölçümü (ulusal-kayıt/NHANES tekrarlı-kesit, claims, sentinel-ağ; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (c) FGF21/protein-oranı kolu ayrıca aranır, (d) tek-zamanlı kesit / RKÇ / fare / derleme / preprint SERİ SAYILMAZ
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması; Fig açılmadı (figür düzeyi hüküm yok → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam, aynen) | — | 1358 kayıt (2026-11-06 Europe PMC REST, resultType=core) — başlık-özet text-mining ağırlıklı, tek-tek Fig taraması yapılmadı | — | — | — | Europe PMC REST (hitCount=1358) |
| TITLE-üçlü (başlıkta üç kavram) | — | 0 kayıt (aynı tarih, lite): `TITLE:(protein) AND TITLE:(trend OR "time series") AND TITLE:(obesity OR BMI OR FGF21)` — başlık düzeyinde üçlü YOK | — | — | — | Europe PMC REST (hitCount=0) |
| Daraltılmış "time series" (katı) | — | 19 kayıt (aynı tarih, lite): `TITLE_ABS:(protein) AND TITLE_ABS:("time series") AND TITLE_ABS:(obesity OR BMI OR FGF21)` — ilk 19 başlık okundu, kesintisiz FGF21/protein-oranı serisi YOK | — | — | — | Europe PMC REST (hitCount=19) |
| Protein-intake/leverage/ratio daraltması | — | 87 kayıt (aynı tarih, lite): `TITLE_ABS:("protein intake" OR "protein leverage" OR "protein ratio") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI)` — ilk 25 başlık okundu, popülasyon FGF21/protein-oranı serisi YOK | — | — | — | Europe PMC REST (hitCount=87) |
| FGF21+protein daraltması | — | 380 kayıt (aynı tarih, lite): `TITLE_ABS:(FGF21) AND TITLE_ABS:(protein) AND TITLE_ABS:(trend OR "time series" OR obesity OR BMI)` — ilk 25 başlık okundu, ≥2 zaman-noktalı popülasyon FGF21 serisi YOK | — | — | — | Europe PMC REST (hitCount=380) |
| Uygun kesintisiz-FGF21/protein-oranı-serisi (≥2 zaman + protein-oranı + BMI/obezite eş-ölçümü) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| En yakın seri-aday-1 (protein-%En × BMI-tabakalı NHANES, Fig açılmadı → TASLAK) | — | Yancy ve ark. Public Health Nutr 2014 (PMID 23324441, PMCID PMC10282219, doğrulanmış; ppublish, geri çekilme YOK): "Time series of cross-sectional surveys" NHANES I (1971-1974) + II (1976-1980) + III (1988-1994) + continuous (1999-2004); erkek enerji 9832→11652 kJ, kadın 6418→8142 kJ (p<0.01, tüm BMI sınıflarında); protein %En erkek %16.4→%15.1, kadın %16.9→%14.7 (p<0.01); survey×BMI etkileşimi anlamsız | protein %En erkek −1.3 puan, kadın −2.2 puan | — | p<0.01 (özet) | özet (tam-metin Fig/Tab açılmadı → TASLAK, iddia yok) |
| En yakın seri-aday-2 (protein-%En × BMI-tabakalı 2-nokta, TASLAK) | — | Austin ve ark. Am J Clin Nutr 2011 (PMID 21310830, doğrulanmış; ppublish, geri çekilme YOK): NHANES I 1971-1975 (n=13.106) vs 2005-2006 (n=4381), 20-74 yaş; obezite erkek %11.9→%33.4, kadın %16.6→%36.5; protein %En %16.5→%15.7, karbonhidrat %44.0→%48.7, yağ %36.6→%33.7; trendler normal/overweight/obez gruplarda özdeş | protein %En −0.8 puan; obezite erkek +21.5 puan, kadın +19.9 puan | — | — (özet, ayarlı regresyon beyanı) | özet (Fig açılmadı → TASLAK) |
| En yakın gıda-arz serisi (obezite kolu YOK, seri-kritere giremez) | — | Csákvári ve ark. Life 2023 (PMID 37240736, PMCID PMC10222698): 38 OECD ülkesi kişi-başı gıda-arz trendi 2000-2019 joinpoint — protein-arz Fig taşır, BMI/obezite eş-ölçümü YOK | — | — | — | özet/başlık (obezite Figi yok) |
| En yakın longitudinal protein-kilo (popülasyon serisi DEĞİL) | — | Rodrigues ve ark. Mol Genet Metab 2025 (PMID 40037212): fenilketonüri hastalarında protein alımı-prevalans 10-yıllık longitudinal — klinik kohort, ulusal protein-obezite serisi değil | — | — | — | özet/başlık (seri değil) |
| FGF21 kolu taraması (hepsi seri DEĞİL) | — | Wali 2026 review (PMID 42570698); Lyster 2026 izokalorik protein-azaltma RKÇ overweight/obez erkek (PMID 42299884, hasSuppl=Y); Godoy-Lugo 2026 düşük-protein-FGF21 fare-yaşlanma (PMID 41023331, hasSuppl=Y); Salmón-Gómez 2025 GDF15/FGF21 obezite/T2D kesit n=~400+ (PMID 40828431); Eriksen preprint PPR1116213 Norveç popülasyon protein-leverage intake'de var BMI'da YOK — hiçbiri ≥2 zaman-noktalı popülasyon FGF21/protein serisi değil | — | — | — | özet/başlık (kesit/RKÇ/fare/derleme; Fig hükmü yok) |
| Aleyhte veri-1 (etkileşim null, TASLAK) | — | Yancy 2014: survey-dönemi × BMI-sınıfı etkileşimi istatistiksel anlamsız; protein-%En düşüşü tüm BMI sınıflarında paralel (özet beyanı; Fig doğrulanmadı → TASLAK) | — | — | anlamsız beyan | abstract (TASLAK, Fig yok) |
| Aleyhte veri-2 (gruplar-arası özdeş trend, TASLAK) | — | Austin 2011: makro-besin trendleri normal/overweight/obez gruplarda özdeş; protein %En düşüşü obezite-artışını BMI-tabakasında ayrıştırmıyor (özet beyanı; Fig doğrulanmadı → TASLAK) | — | — | — | abstract (TASLAK, Fig yok) |
| Aleyhte veri-3 (protein-leverage BMI-null, preprint TASLAK) | — | Eriksen ve ark. medRxiv 2025 (PPR1116213): Norveç popülasyonunda protein-leverage gıda-alımında kanıt, BMI'da YOK (başlık-özet düzeyi; hakemli değil, Fig açılmadı → TASLAK) | — | — | — | preprint başlığı (TASLAK) |
| Tamamlayıcı web araması | — | `protein intake trend obesity BMI time series NHANES` + `FGF21 protein ratio trend obesity 2024 2025` (2026-11-06): dönen tekil adaylar yukarıdakilerle aynı (Yancy, Austin, Ford-Dietz NHANES 1971-2010 protein 78-87 g/d, Shan 2001-2014 protein-trend n=57.980, Salmón-Gómez FGF21/adiponektin oranı Fig5); FGF21/protein-oranı × obezite kesintisiz serisi web'de de YOK | — | — | — | web (2026-11-06) |
| PMID doğrulama | 2/2 bulundu | 23324441, 21310830 — Europe PMC EXT_ID ile doğrulandı; geri-çekilme/düzeltme bayrağı YOK (2/2) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (ortak FGF21/protein serisi yok; aday RKÇ/kesit SD/CI'ları abstracttan taşınmadı — Fig doğrulanmadı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (FGF21/protein-oranı × obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Protein-tekil K8 yalnızca aday-özet düzeyinde kısmi (Yancy baz %16.4/%16.9 + NHANES paydası; Austin baz %16.5 + n=13.106/4381 + obezite %11.9/%16.6) ancak Fig açılmadığı için üçlü-kritere girmez.
- **Doz–yanıt (K4):** uygulanmaz (seri yok)
- **Zaman seyri:** ≥2 zaman-noktalı FGF21/protein-oranı × obezite/BMI eş-serisi 1358+19+87+380+web taramasında YOK. Protein-%En × BMI-tabakalı NHANES serileri 4-nokta (Yancy 1971-2004) ve 2-nokta (Austin 1971-2006) taşır ancak FGF21 kolu taşımaz ve Fig açılmadı.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama %100 (ana-sorgu başlık-özet text-mining ağırlıklı; 1358 isabetin tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, tarama kapsamında kesintisiz (≥2 zaman-noktalı) FGF21/protein-oranı × obezite/BMI eş-serisi YOK. En yakın adaylar protein-%En × BMI-tabakalı NHANES tekrarlı-kesit serileridir (Yancy 2014 dört-dönem, Austin 2011 iki-dönem) ancak FGF21 kolu taşımaz ve Fig açılmadığı için TASLAK adaydır, kırılma-hüküm kurmaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "protein-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca FGF21/protein-oranı eş-seri-kanıtı yok. Yancy/Austin'deki protein-%En düşüşü popülasyon-protein düşüşü olarak OKUNAMAZ (tek-günlük diyet-hatırlatma + raporlama-yanlılığı + IBW-düzeltmesiz %En; yazarların kendi kısıtı). Kohort-içi kesit korelasyonları (örn. FGF21-yüksekliği obezlerde) seri-trend kanıtı değildir. NHANES enerji düşüşü (Ford-Dietz 2003-2004 sonrası) obezite-durması kanıtı değildir (kesitsel tasarım + eksik-bildirim).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: kod-varlığı ≠ tanı-kararlılığı notu burada geçmez; NHANES'te diyet-yöntemi değişimi (tek-hatırlatma → çoklu-pass) + öz-bildirim kayması seri-içi sınıflama-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Yancy ve ark.: enerji/makro trendleri BMI sınıflarında benzer; bireysel yanıt-farkı araştırması önerirler. Austin ve ark.: enerji + obezite dramatik arttı; protein-ikamesi müdahale önerirler. Eriksen preprint: protein-leverage alımda var, BMI'da yok. Hiçbir yazar-iddiasında FGF21/protein-oranı × obezite kesintisiz-serisi yoktur.
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — Fig açılmadı) · **Fark nerede:** tam-metin Fig/Tab okunmadan uyum hükmü verilemez (D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + web; ana-sorgu 1358 isabetin tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Figler yeniden-digitize edilmedi (D4 tavan); NHANES serileri yalnızca öz-bildirim diyet-hatırlatma + yöntem-değişimi + validasyonsuz kesit-tekrarı; FGF21 kolu yalnızca kesit/RKÇ/fare/derleme.
- **İstatistik sorunları:** uygulanmaz (ortak seri yok); aday-özet p/CI'ları iddia üretilmeden taşındı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılar):** arama kaydının kendisi için fon beyanı yok; adayların fon beyanı bu turda okunmadı.
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tarih (2026-11-06) + hitCount'lar (1358 / 0 / 19 / 87 / 380) + PMID-doğrulamalar (2/2) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ortak FGF21/protein serisi bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur; NOT: "kesintisiz FGF21/protein-oranı serisi var" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yancy WS ve ark. 2014 (PMID 23324441, PMCID PMC10282219, açık-erişim) — protein-%En × BMI-tabakalı 4-dönem Fig/Tab K8 adayı (FGF21 kolu YOK, bu turda Fig açılmadı); Austin GL ve ark. 2011 (PMID 21310830) — 2-dönem Fig adayı (FGF21 kolu YOK); Eriksen R ve ark. medRxiv 2025 (PPR1116213) — protein-leverage BMI-null adayı (preprint, seri değil).
- **Açtığı veri açığı:** FGF21/protein-oranı × obezite/BMI eş-zamanlı ulusal-kayıt/sentinel serisi (≥2 zaman noktası, K8'li) YOK; bu açık kapatılmadan VA-189 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)
