# VA-177 registry / konfounder / tavan — emülgatör

## KÜNYE
- Tarih: 2026-11-04
- Alt-soru: VA-177 registry
- Arama-dizesi: (emulsifier OR carrageenan OR carboxymethylcellulose OR polysorbate) AND (weight OR BMI OR obesity)
- Kaynak: ClinicalTrials.gov + EFSA/FDA maruziyet + konfounder/tavan taraması (tek görev)
- Dil: Türkçe kayıt

## SINIFLANDIRMA
- Tip: registry-panel + konfounder/tavan kaydı
- Kapsam: kilo-birincil kayıt varlığı; EFSA/FDA maruziyet aralığı; doz-çevrim tavanı; UPF-konfounderı; mikrobiyom-aracılık kanıtı
- Kural: K1 (PMID/registry-no doğrulama + geri çekilme taraması); K8 (erişilemeyen bulgu TASLAK + K12f); tavanlar her satırda geçerli

## TASARIM (iki-kol)
- KOL-1 Registry/panel: ClinicalTrials.gov'da yukarıdaki dizeyle kilo-birincil (birincil sonlanım = ağırlık/BMI/obezite) kayıt var mı? + EFSA/FDA maruziyet tahminleri (hangi emülgatör, mg/kg/gün aralığı).
- KOL-2 Konfounder/tavan: (a) fare-%1-CMC vs insan-maruziyeti sayısal karşılaştırma; (b) UPF-konfounderı (emülgatör = UPF-vekil-mi?); (c) mikrobiyom-aracılık kanıtı (insan-FMT/transplant yoksa tavan).

## VERİ

### Tablo 1 — KOL-1: registry + panel maruziyeti
| Kayıt / Kaynak | Doğrulama | Birincil sonlanım kilo mu? | Bulgular / Aralık | Tavan |
|---|---|---|---|---|
| NCT03842514 FADiets (Aberdeen; soya-lesitin 7.5 g x2/gün, BMI 27–40, n=20, crossover 2x14 gün, tamamlanma 2020-03-04) | ClinicalTrials.gov API + protokol V4 doğrulandı | HAYIR — birincil: venöz kan bakteri-DNA ile bakteriyel translokasyon; kilo yalnızca düşük-kalorili diyet bağlamı | Yüksek-emülgatör vs düşük-emülgatör; sonuç yayını bu taramada erişilemedi | Tavan: kilo-birincil kayıt DEĞİL; n=20 kısa süreli mekanistik çalışma |
| NCT03440229 FRESH/CMC insan besleme (sağlıklı yetişkin, n=16: 9 emülgatörsüz + 7 CMC 15 g/gün 11 gün) | PMID 34774538 + Gastroenterology 2022;162:743–756 doğrulandı | HAYIR — birincil: mikrobiyota/metabolom; kilo birincil değil | CMC grubunda postprandiyal abdominal rahatsızlık artışı + çeşitlilikte azalma + mikrobiyota/metabolom bozulması | Tavan: n=16, 11 gün, kilo-birincil yok; obeziteye genellenemez |
| NCT06552156 5-emülgatör plasebo-kontrollü (n=60, 2 hf EFD + 4 hf brownie ile CMC/P80/karragenan/lesitin/pirinç-nişastası) | PMID 40816342, Clin Gastroenterol Hepatol 2026;24:1092–1101 doğrulandı | HAYIR — birincil: kardiyometabolik/inflamasyon/geçirgenlik/mikrobiyota; kilo stabil (EFD sonrası ~0.1–0.5 kg kayıp, gruplar arası kilo farkı yok) | Emülgatör kolunda plaseboya göre SCFA düşüşü; serum/kardiyometabolik/inflamasyon farkı yok; karragenanda transselüler geçirgenlik artışı (p=0.04) | Tavan: kilo-birincil yok; kısa süreli, ayaktan, uyum gıda-kaydı ile sınırlı |
| Kilo-birincil tarama sonucu | Dizeyle taramada kilo-birincil emülgatör kaydı bulunamadı | YOK | — | Tavan: yokluk iddiası bu dizeyle sınırlı; tam registry taraması değil |
| EFSA/FDA panel — polisорbatlar (P80/E433 vb.) | JECFA ADI 0–25 mg/kg/gün (1973, 2026 teyit NOAEL 2500); EFSA yeniden-değerlendirme; Shah 2017 PMID 28346062; FSANZ A1137 | — | Ortalama maruziyet: EFSA yetişkin ~0.7, toddler ~25; FSANZ rafine 4.8–10.8 ortalama, 10.7–23.7 p90; ABD P80 ort. ~15 mg/kg/gün (CMC'nin ~yarısı); JECFA 2026 en yüksek 24.5 (1–17 yaş Avrupa) | Tavan: tahminler maksimum-kullanım varsayımına dayanır, marka-seviyesi değişkenlik yüksek |
| EFSA/FDA panel — CMC (E466) | Shah 2017 PMID 28346062; FADiets derlemesi (Partridge 2019) | — | ABD ortalama ~20–30 mg/kg/gün (lesitin/MDG'nin 1/2–1/3'ü); fare-%2-CMC ~66 mg/kg/gün hesabı ABD ortalamasının 2–3 katı olarak raporlandı | Tavan: ABD 1999–2010 verisi; güncel marka-seviyesi maruziyet TASLAK + K12f |
| EFSA panel — lesitin / MDG | Shah 2017 PMID 28346062 | — | Lesitin ort. ~60, MDG ort. ~80 mg/kg/gün (en yüksek iki emülgatör) | Tavan: maksimum-kullanım senaryosu, muhafazakâr üst-tahmin |
| EFSA panel — karragenan (E407) | EFSA 2018 re-evalüasyon (ADI temp 75 mg/kg/gün; NOAEL 3400–3900, kronik 7500'e kadar etkisiz) | — | Rafine brand-loyal senaryoda toddler'da 758.6 mg/kg/güne kadar (ADI'yi aşar); genel tahmin 20–200 mg/gün (~0.3–3 mg/kg) aralığı literatürde | Tavan: yüksek-senaryo aşımı gerçek maruziyeti temsil etmez; ölçüm hatası + artık-kafounder geçerli |

### Tablo 2 — KOL-2: konfounder / tavan
| Başlık | Veri | Tavan |
|---|---|---|
| Doz-çevrim tavanı (fare-%1 vs insan) | Fare: içme-suyunda %1 CMC/P80 12 hf → PMID 25731162 (Nature 2015). Doz: FSANZ hesabı ~1500 mg/kg/gün (suda %1); diyet-%1 ~1200; 20 g fare/5 mL hesabı ~2500. İnsan: CMC ~20–30, P80 ~10–15 mg/kg/gün (Shah 2017). Oran ~50–100 kat (1500/30=50; 1500/15=100; 2500/30≈83). Yorumcular (SMC 2015) 250 kat ADI aşımı benzetmesi yaptı. | Tavan: fare dozu insan maruziyetinin ~50–100 katı; düşük-doz yanıtı (0.1% kolları) dahil olsa da kilo-etkisi yüksek-doz fenotipine dayanır; doğrudan çevrilemez |
| UPF-konfounderı (emülgatör = UPF-vekil-mi?) | NutriNet-Santé emülgatör analizleri (kardiyovasküler PMID 2023 BMJ; diyabet Lancet Diabetes Endocrinol 2024; kanser PLoS Med PMID 38349899) UPF/diyet-kalitesine göre ayarladı ancak yazarlar rezidüel konfounderı kabul eder. NOVA eleştirisi: kimyasal heterojen grup, misklasifikasyon, lif/enerji-yoğunluğu/matris ile birlikte-maruziyet; 2026 derleme: emülgatör katkısını matris etkisinden ayırmak metodolojik olarak çözümsüz. | Tavan: gözlemsel bağ emülgatöre atfedilemez; emülgatör UPF-vekilinden ayrışmadı; nedensellik kurulamaz |
| Mikrobiyom-aracılık kanıtı | Fare: germ-free + fekal transplant ile gereklilik/yeterlilik gösterildi (PMID 25731162: emülgatör-mikrobiyotası alıcıda düşük-dereceli inflamasyon + metabolik sendrom aktardı). İnsan ex vivo: M-SHIME'de CMC/P80 pro-inflamatuar potansiyel artışı. İnsan-içi: CMC-duyarlılığı kişiye özgü; insan-dışkısının fareye aktarımı duyarlılık statüsünü taşır (FRESH/Gut 2025, Inserm 2025 özeti). Doğrudan insan-FMT ile emülgatör→obezite aktarımı YOK. | Tavan: insan-FMT/transplant ile obezite aktarımı yok; aracılık insan için kanıtlanmadı; fare FMT'si insana genellenemez |
| Geri çekilme / düzeltme taraması | PMID 25731162 için düzeltme (Corrigendum) PMID 27144359, Nature 2016;536:238 — geri çekilme YOK. PMID 34774538 ve PMID 40816342 için bu taramada geri çekilme kaydı bulunamadı. | Tavan: tarama PubMed/Nature sayfası ile sınırlı; tam COPE-sorgusu değil |

## VERİDEN ÇIKARDIĞIMIZ
- Dizeyle kilo-birincil emülgatör kaydı YOK; mevcut kayıtlar (NCT03842514, NCT03440229, NCT06552156) bağırsak/metabolik-mekanistik ve kilo-sekonderdir.
- İnsan maruziyeti (CMC ~20–30; P80 ~10–15 mg/kg/gün) fare-%1 dozunun (~1200–2500) ~50–100 kat altındadır.
- UPF-konfounderı ayrışmadı; mikrobiyom-aracılık insan obezitesi için FMT ile kanıtlanmadı.
- FADiets sonuç yayınına bu taramada erişilemedi → TASLAK + K12f.

## YAZAR İDDİASI
- Chassaing vd. (fare, PMID 25731162): CMC/P80 mikrobiyota-bozulması ile düşük-dereceli inflamasyon + obezite/metabolik sendromu teşvik eder; mikrobiyota gerekli ve yeterlidir.
- Chassaing vd. (insan, PMID 34774538): CMC mikrobiyota/metabolomu bozar; işlenmiş-gıda yaygın kullanımının kronik inflamatuar hastalık artışına katkıda bulunmuş olabileceğini öne sürer.
- Wellens vd. (PMID 40816342): Kısa EFD kolesterolü düşürür; emülgatör SCFA'yı düşürür ancak inflamasyon/metabolik uçlarda fark yoktur; emülgatör kısıtlamasının potansiyel bağırsak faydası ileri-araştırma gerektirir.
- Shah vd. (PMID 28346062) / EFSA-FSANZ: Mevcut kullanım düzeylerinde ADI-aşımı endişesi doğurmadığı değerlendirmesi (yüksek-senaryo karragenan hariç).

## ZAYIFLIKLAR
- Registry kolu: kilo-birincil yokluk yalnızca verilen dizeyle geçerli; tam MeSH/EMTREE taraması değildir.
- Maruziyet kolu: Shah verisi 1999–2010 ABD + maksimum-kullanım varsayımı; güncel Türkiye/AB marka-seviyesi maruziyet bu kayıtta YOK → TASLAK + K12f.
- Doz kolu: fare-içme-suyu ile insan-katı/sıvı-gıda kinetiği bir tutulamaz; 0.1% düşük-doz kolları etki-büyüklüğü bu özetten çıkarılamaz.
- UPF kolu: NutriNet-Santé ölçüm hatası + öz-bildirim + seçim yanlılığı taşır; ayarlamaya rağmen rezidüel konfounder kapanmaz.
- FMT kolu: insan-duyarlılık aktarımı fare-alıcıdadır; insan-alıcılı transplant kanıtı yoktur.

## BAĞLANTILAR
- Registry: NCT03842514 (FADiets, lesitin); NCT03440229 (CMC 15 g/gün); NCT06552156 (5-emülgatör)
- PMID: 25731162 (fare-emülgatör); 27144359 (corrigendum, geri çekilme değil); 34774538 (insan-CMC); 40816342 (5-emülgatör RCT); 28346062 (ABD maruziyet); 38349899 (NutriNet-Santé emülgatör-kanser örneği)
- Panel: EFSA 2015 polisорbat / EFSA 2018 karragenan re-evalüasyonu; FSANZ A1137 maruziyet hesabı; JECFA ADI polisорbat 0–25, karragenan temp 75 mg/kg/gün
- Not: Bu dosya dışında defter/ledger/Z-skor/senteze dokunulmadı.
