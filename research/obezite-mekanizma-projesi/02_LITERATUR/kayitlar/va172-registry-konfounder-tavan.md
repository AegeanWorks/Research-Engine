# VA-172 Registry / Panel + Konfounder / Tavan — Tek Tarama Kaydı

## KÜNYE (2026-11-04 / VA-172 registry)
- Tarih: 2026-11-04
- Kod: VA-172 registry
- Arama-dizesi: (sucralose OR aspartame OR saccharin OR "non-nutritive sweetener") AND (weight OR BMI OR obesity)
- Kollar: KOL-1 Registry/panel + KOL-2 Konfounder/tavan
- Dil: Türkçe. Statü: TASLAK + K12f (erişim-kısıtlı noktalar işaretli)

## SINIFLANDIRMA
- Tür: registry + panel + konfounder/tavan taraması
- Kapsam: ClinicalTrials.gov + NHANES besin-paneli dokümantasyonu + web
- K1: nedensellik iddiası yok; kayıt/panel/tavan doğrulaması
- K8: PMID/registry-no doğrulaması + geri çekme taraması yapıldı
- Tavanlar: her satırda geçerli; uzun anlatı yok

## TASARIM (iki-kol)
- KOL-1: ClinicalTrials.gov kilo-birincil kayıt taraması + NHANES NNS-tüketim değişkenleri ve dönemleri
- KOL-2: ters-nedensellik + bazal-BMI-ayarı-yeterliliği + tat/kompanzasyon + mikrobiyom-aracılık (Suez-tavanı)
- Doğrulama: registry-no sayfa-başlığı + PMID/PMCID/DOI + geri çekme notu araması
- Eksik: TASLAK + K12f ile işaretlenir

## VERİ

### Tablo A — KOL-1 Registry / NHANES paneli
| # | Kaynak | Bulgu | No/DOI | Durum |
|---|--------|-------|--------|-------|
| A1 | Higgins-RCT | 4 LCS vs sukroz 12-hf, fazla-kilolu/obez n=154; kilo-birincil; sukroz +1.85 kg, sakkarin +1.18 kg; sukraloz yönsel-negatif, diğer LCS'ten ≥1.37 kg düşük | NCT02928653 / PMID:30997499 | doğrulandı |
| A2 | Mikrobiyom-glisemi | yapay-tatlandırıcıların bağırsak-mikrobiyotası ve glukoz-metabolizması etkisi; 7-gün aspartam/sukraloz; kilo-birincil değil | NCT02569762 | doğrulandı |
| A3 | Sukraloz-stevia-mikrobiyom | sukraloz/stevia, bağırsak-mikrobiyomu ve glukoz-metabolizması; kilo-birincil değil | NCT02800707 | doğrulandı |
| A4 | T2D-sukraloz-sakkarin | T2D'de sukraloz/sakkarin kısa-dönem kan-şekeri + mikrobiyota; çapraz-geçişli | NCT07124585 | doğrulandı |
| A5 | NHANES 2007-2012 | 2×24-saat geri-çağırım + NCI-olağan-alım; ≥19 y n=14098; 2-günde LCS ≥1 ürün %47.8; içecek %31.9, FBA %25.2, gıda %9.3 | PMID:30283913 / PMCID:PMC6163106 | doğrulandı |
| A6 | NHANES 2007-2016 | ilk-24-saat yeme-epizodu; LCS-tüketen düşük-toplam-kalori, yüksek-lif; LCS daha-yüksek-BMI ile birlikte | PMID:32847041 / PMCID:PMC7551388 | doğrulandı |
| A7 | NHANES 1999-Mart2020 | ilk-24-saat NSS-tüketim trendi; n=51703; %29.3 (1999-2000) → %37.5 (2005-2006) → %24.1 (2017-Mart2020), doğrusal-dışı | PMID:39214515 | doğrulandı |
| A8 | NHANES yöntem-paneli | What-We-Eat-in-America 2×24-saat (yüz-yüze + 3-10 gün telefon) + USDA-FNDDS kodlaması; içecek/gıda/FBA-masaüstü ayrımı | CDC:WWEIA / FNDDS | doğrulandı |
| A9 | SWITCH-kilo | NNS-içecek vs su, davranışsal-kilo-programında kilo-koruma; bu taramada registry-no eşleşmedi | PMID:TASLAK+K12f | TASLAK |
| A10 | Geri çekme | A1-A8 için fetch edilen kayıtta retraction bayrağı görülmedi | 2026-11-04 taraması | doğrulandı |

Not-A: kilo-birincil kayıt VAR (A1); A2-A4 glisemi/mikrobiyom-birincil, kilo-tavanlı.
Not-sayı: dinamik ClinicalTrials.gov toplam-sayı doğrulanamadı; TASLAK + K12f.

### Tablo B — KOL-2 Konfounder / Tavan
| # | Başlık | Bulgu | Kaynak | Durum |
|---|--------|-------|--------|-------|
| B1 | Ters-nedensellik | obez/diyabet-riski → diyet-içeceğe-yönelme; prevalan-kohort NNS-obezite bağı şişer; WHO önerisi koşullu | WHO-2023-NSS / DOI:10.1038/s41430-023-01314-7 | doğrulandı |
| B2 | Bazal-BMI-ayarı-tavanı | tek-zamanlı BMI-ayarı yetersiz; değişim/ikame-analizi + adipozite-ayarı gerekir; prevalan-analiz yüksek-yanlılık | DOI:10.1038/s41430-023-01314-7 / WHO-SRMA | doğrulandı |
| B3 | Kalori-telafisi | sukroz-vs-sukraloz içecek 162 kcal fark; paralel-grup %64, çapraz-geçiş %36 telafi; tatlılık tek-başına alımı-artırmaz | PMID:27567550 / PMID:26747054 | doğrulandı |
| B4 | Eksik-telafi-bandı | NNS-ikamesi eksik-telafi; günlük-enerji %5-15 düşük; NNS-vs-şeker −175 kcal/gün, NNS-vs-su +29.9 ns | PMCID:PMC2650084 / PMID:39606579 | doğrulandı |
| B5 | Suez-tavanı | n=120, 2-hf ADI-altı; sakkarin+sukraloz glisemiyi-bozar, aspartam/stevia NS; kilo-sonlanımı yok; etki kişi-özgü mikrobiyom-bağımlı | PMID:35987213 | doğrulandı |
| B6 | Kilo-yok-tavanı | 20-hf fare NNS (normal + yüksek-yağ): suya-vs kilo/yem-alımı artışı yok; aspartam-lean hafif-glisemi-bozulması obezde yok | PMID:38977130 | doğrulandı |
| B7 | Geri çekme | B5-B6 için taramada retraction/erratum bayrağı görülmedi | 2026-11-04 taraması | doğrulandı |

Not-B: kohort-pozitifliği nedensel-kapanış değil; telafi-eksikliği kısa-dönem bandı.
Not-PMID: PMID/PMCID fetch-ile doğrulandı; erişilemeyenlerde TASLAK + K12f.

## VERİDEN ÇIKARDIĞIMIZ
- Registry-var: kilo-birincil RCT kaydı mevcut (A1: NCT02928653).
- Panel-var: NHANES'te NNS içecek/gıda/FBA değişkenleri 1999-Mart2020 bandında mevcut (A5-A8).
- Ters-nedensellik + bazal-BMI-ayarı-yetersizliği kohort-sinyalini şişirir (B1-B2).
- Telafi eksiktir ama tam değildir; NNS-vs-su farkı yok (B3-B4).
- Suez-tavanı: glisemi-var/kilo-yok; kilo-mekanizması mikrobiyomdan kapanmaz (B5-B6).

## YAZAR İDDİASI
- Higgins/Mattes: sakkarin kilo-artırır, sukraloz yönsel-negatif; LCS'ler tek-sınıf-değil (RCT-iddiası).
- WHO-2023: NNS kilo-kontrolü için önerilmez, koşullu-öneri (kılavuz-iddiası).
- Khan/Lee: prevalan-kohort yüksek-yanlılıklı; ikame/değişim-analizi gerekir (yöntem-iddiası).
- Suez: NNS-etkisi kişi-özgü mikrobiyom-aracılı glisemik-bozulma (RCT-iddiası, kilo-dışı).
- Bu-kayıt: yazar-iddiasını doğrulamaz; yalnızca kaydı listeler.

## ZAYIFLIKLAR
- Dinamik registry toplam-sayı doğrulanamadı; TASLAK + K12f.
- SWITCH registry-no eşleşmedi; TASLAK + K12f.
- Doz-marka-altgrup (asesülfam-K/siklamat/neotam) bu taramada ayrışmadı.
- Gözlemsel-panelde ters-nedensellik/kalıntı-karıştırıcı ayrışmaz.
- Fig-sayısı taşınmadı (K12f tavanı).

## BAĞLANTILAR
- NCT02928653 / NCT02569762 / NCT02800707 / NCT07124585
- PMID:30997499 / PMID:35987213 / PMID:38977130 / PMID:27567550
- PMID:26747054 / PMID:30283913 / PMID:32847041 / PMID:39214515 / PMID:39606579
- PMCID:PMC6163106 / PMCID:PMC7551388 / PMCID:PMC2650084 / PMCID:PMC11598426
- DOI:10.1038/s41430-023-01314-7 / DOI:10.1093/ajcn/nqy381 / WHO-2023-NSS
