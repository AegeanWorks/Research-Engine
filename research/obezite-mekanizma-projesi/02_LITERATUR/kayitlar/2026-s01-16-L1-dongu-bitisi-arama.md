# S01.16 L1 ARAMA TARAMASI — Europe PMC (2026-11-04)

**Tur:** 282 · **Soru:** S01.16 döngü-bitisi R1-vs-R3 (G08 bantlarında plato mu bırakma mı)
**Plan:** `01_SORULAR/tur-282-dongu-bitisi-r1-r3-PLAN.md` (operasyonel tanımlar: döngü = başlangıç→bitiş ağırlığı + tarihler; bitiş-nedeni = plato [alım sabitken ≥2 hafta tartı-durağanlığı, bant-koşullu] vs bırakma [müdahale kesildi/yapışma bozuldu, alım yükseldi]; R1 = davranışsal süre-sınırı; R3 = gerçek fizyolojik direnç; R2/R4 eleme-sırasında ayrı)
**Kural:** figürler + supplementler, asla abstract. Yazar sonucu iddia sayılır, veri sayılmaz. Bitiş-nedeni fenotiplenmemiş çalışma plato-kanıtı sayılmaz — plato ile bırakma asla birleştirilmez.

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(weight cycl* OR "weight regain" OR "weight loss maintenance") AND TITLE_ABS:(adherence OR lapse OR "behavioral" OR "metabolic adaptation" OR "adaptive thermogenesis")
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>+AND+FIRST_PDATE:[2015-01-01+TO+2026-12-31]&format=json&resultType=core&pageSize=200&cursorMark=*` (5 dilim × 200 = ilk 1000 tarandı; sıralama: relevance-varsayılan + CITED-karşılaştırması)
- **Tarih:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2015-01-01 TO 2026-12-31]`; sıralamada prospektif/RKÇ önce (manuel rank)
- **hitCount:** **21677** (resultType=core; filtreli sorgunun gerçek sayısı — TITLE_ABS başlık+özet taradığı ve ikinci kümedeki "adherence/behavioral" çok yaygın olduğu için geniştir; CITED-sıralaması kılavuz/derlemelerle kirlenir, bu yüzden adaylar relevance + S01.16 fenotip önceliğiyle manuel seçildi)
- **Not:** L2/L3/K5/K5b bu dosyada ÇALIŞTIRILMADI (plana göre Dalga-A/B ayrı geçişler; K5 aleyhte-brifingli ayrı swarm). Aşağıdaki NWCR/Look-AHEAD/Biggest-Loser kalemleri L1 penceresindeki başlık-ızgaraya takılmadıkları için (başlıklarında ikinci-küme terimi yok) PMID/DOI çapraz-doğrulamasıyla eklendi — ayrı arama dizesi çalıştırılmadı, kayıt-açma Stage-3 işidir.

## SIRALAMA İLKESİ (S01.16)

Bitiş-nedeni fenotipi (alım-sabit plato vs alım-yükselen bırakma) + bireysel-dağılım + NWCR/Look-AHEAD/Biggest-Loser-izlem Fig/Tab taşıyanlar üstte; prospektif kohort ve RKÇ derlemeden önce; hayvan/kesitsel/protokol/teori altta; abstract-only kayıtlar hariç (kural).

## ADAYLAR (11, S01.16 relevans sırasıyla)

### R1. Biggest-Loser 6-yıl izlemi — kalıcı metabolik adaptasyon (prospektif kohort, R3 prototipi)
- **Başlık:** Persistent metabolic adaptation 6 years after "The Biggest Loser" competition.
- **PMID:** 27136388 · **DOI:** 10.1002/oby.21538 · **Dergi:** Obesity (Silver Spring) · **Yıl:** 2016
- **Tasarım:** prospektif izlem; yarışmacılardan 16'sından 14'ü 6. yılda ölçüldü; ağırlık + RMR (dolaylı kalorimetri) + vücut kompozisyonu; beklenen-RMR'ye karşı adaptasyon.
- **Neden R1:** S01.16'nın istediği bitiş-nedeni fenotipinin R3 kutbu: büyük kayıp → kısmi geri-alıma RAĞMEN adaptasyonun sürmesi; alım-sabit plato ile bırakma-rebound ayrımının mekanik zemini; Fig 1/2 + Tab 1 → mini-ekstraksiyon aşağıda.

### R2. Look-AHEAD sekonder — sürdürme vs geri-alımda diyet paterni (RKÇ sekonder, prospektif)
- **Başlık:** Dietary Patterns During Weight Loss Maintenance vs. Weight Regain: A Secondary Analysis of the Look AHEAD Trial.
- **PMID:** 41599940 · **DOI:** 10.3390/nu18020327 · **Dergi:** Nutrients · **Yıl:** 2026
- **Tasarım:** Look-AHEAD RKÇ'sinin sekonder analizi; kilo-korumayı sürdürenler vs geri-alanlar; diyet-patern karşılaştırması.
- **Neden R2:** Bırakma (alım-yükselişi) ile sürdürme (alım-sabit) fenotiplerini AYNI protokol içinde ayırır; G08-bant R1-elemesine doğrudan malzeme; Stage-3'te sürdürme-tanımı + Tab 2 diyet-farkları + Fig akış-şeması doğrulanacak.

### R3. NWCR — sürdüren vs geri-alanlarda öz-izlem teknolojisi (kayıt-kohortu, prospektif)
- **Başlık:** Differences in Self-Monitoring Technology Use and Perceptions Between National Weight Control Registry Participants Maintaining and Regaining Weight.
- **PMID:** 40950752 · **DOI:** 10.1007/s41347-024-00448-0 · **Dergi:** J Technol Behav Sci · **Yıl:** 2024
- **Tasarım:** NWCR katılımcıları; sürdürenler vs geri-alanlar; öz-izlem teknolojisi kullanımı + algılar.
- **Neden R3:** R1 (izlem-bırakma → alım-yükselişi) vs R3 (izlem-sürerken durma) ayrımının kohort-karşılığı; Stage-3'te grup-n'leri + Tab izlem-sıklığı + supplement anket doğrulanacak.

### R4. Öz-izlem eşikleri — sürdürme için minimum doz (prospektif kohort)
- **Başlık:** Identification of minimum thresholds for dietary self-monitoring to promote weight-loss maintenance.
- **PMID:** 38529540 · **DOI:** 10.1002/oby.23994 · **Dergi:** Obesity (Silver Spring) · **Yıl:** 2024
- **Tasarım:** prospektif; diyet öz-izlem sıklığı eşikleri vs sürdürme başarısı.
- **Neden R4:** Plato (eşik-üstü izlem sürerken durma) vs bırakma (eşik-altı → alım-yükselişi) kesim-noktası verir; G11-kronoloji eşleşmesinde "izlem-sürdü-mü" sorusunun kesim-tablosu adayı.

### R5. mHealth RKÇ — öz-izlem + davranışsal-hedef yapışması (RKÇ)
- **Başlık:** Adherence to self-monitoring and behavioral goals is associated with improved weight loss in an mHealth randomized-controlled trial.
- **PMID:** 39962997 · **DOI:** 10.1002/oby.24234 · **Dergi:** Obesity (Silver Spring) · **Yıl:** 2025
- **Tasarım:** RKÇ; mHealth kolunda öz-izlem ve hedef-yapışma skorları vs kilo-kaybı.
- **Neden R5:** R1 kutbunun deneysel karşılığı: yapışma-bozulması → alım-yükselişi → bırakma-bitimi; Stage-3'te yapışma-ölçüm Tablosu + Fig doz-yanıt doğrulanacak.

### R6. CALERIE-2 yan-analiz — organ-küçülmesinin metabolik adaptasyona katkısı (RKÇ-yan)
- **Başlık:** Effect of caloric restriction on organ size and its contribution to metabolic adaptation: an ancillary analysis of CALERIE 2.
- **PMID:** 40830369 · **DOI:** 10.1038/s41598-024-83762-0 · **Dergi:** Sci Rep · **Yıl:** 2025
- **Tasarım:** CALERIE-2 RKÇ yan-analizi; kalori-kısıtlamasında organ-hacimleri + adaptasyon payı.
- **Neden R6:** R3'ün "harici" bileşeni: adaptasyonun ne kadarı doku-kütlesi, ne kadarı hücresel; plato-mekaniğinin (Hall-k + Dulloo-kollateral) ayırıcı tablosu adayı.

### R7. Adölesan şiddetli obezite — kayıp + geri-alımda adaptif termogenez (prospektif, ilk-kanıt)
- **Başlık:** Adaptive thermogenesis in response to weight loss and weight regain: first evidence in adolescents with severe obesity.
- **PMID:** 41365814 · **DOI:** 10.1017/s0007114525105837 · **Dergi:** Br J Nutr · **Yıl:** 2025
- **Tasarım:** prospektif; şiddetli-obez adölesanlarda kayıp ve geri-alım fazlarında adaptif termogenez.
- **Neden R7:** Kayıp-fazı platosu ile geri-alım-fazı rebound'unu AYNI kohortta ölçer; yaş-katmanı G08-dışı ama R3-mekaniğine malzeme; n + Fig enerji-açığı Stage-3'te.

### R8. Öz-izlem vs EMA — diyet-kaymalarının ölçümü (prospektif karşılaştırma)
- **Başlık:** Dietary self-monitoring versus ecological momentary assessment in measuring and characterizing dietary lapses.
- **PMID:** 42425416 · **DOI:** 10.1016/j.appet.2026.108715 · **Dergi:** Appetite · **Yıl:** 2026
- **Tasarım:** prospektif karşılaştırma; öz-izlem kaydı vs EMA ile kayma (lapse) yakalama.
- **Neden R8:** Bırakma-fenotipinin ölçüm-anahtarı: kayma hangisinde görünür, hangisinde kaybolur; G11'de "alım-kaydı yoksa plato-hükmü tavanlanır" riskine (plan §6) yöntem-kanıtı.

### R9. Kaymanın afektif/bilişsel yordayıcıları — EMA (prospektif)
- **Başlık:** Affective and cognitive predictors of lapse in exercise and dietary behavior: an ecological momentary assessment study amongst Dutch adults.
- **PMID:** 40415394 · **DOI:** 10.1080/08870446.2025.2509070 · **Dergi:** Psychol Health · **Yıl:** 2025
- **Tasarım:** prospektif EMA; duygu/biliş anlık-ölçümleri vs egzersiz/diyet-kayması.
- **Neden R9:** R1/R2 kutbu: kayma-öncülleri (duygu-biliş) belgelenirse bırakma-bitimi lehine; R3-aleyhte K5'e taşınacak aday; etki-büyüklükleri Stage-3'te.

### R10. Dulloo-grup derleme — geri-alımda yakalama-yağı süren adaptif termogenez (mekanik arka-plan)
- **Başlık:** Adaptive thermogenesis driving catch-up fat during weight regain: a role for skeletal muscle hypothyroidism and a risk for sarcopenic obesity.
- **PMID:** 40418496 · **DOI:** 10.1007/s11154-025-09970-9 · **Dergi:** Rev Endocr Metab Disord · **Yıl:** 2025
- **Tasarım:** derleme (Dulloo kollateral-yağlanma çizgisi; iskelet-kası hipotirodizmi odağı).
- **Neden R10:** Plan L3'teki Dulloo-1997'nin güncel-uzantısı; basamak-yükselişi (70→83→94) + FFM-kaybı×kollateral modeline mekanik-köprü; birincil bitiş-nedeni verisi YOK → şablonla kayıt açılmaz, arka-plan.

### R11. Hall plato-modeli — alım-harcama kapanması + iştah-kazancı k (model, repo-içi doğrulanmış)
- **Başlık:** Physiology of the weight-loss plateau in response to diet restriction, GLP-1 receptor agonism, and bariatric surgery.
- **PMID:** 38644683 · **DOI:** 10.1002/oby.24027 · **Dergi:** Obesity (Silver Spring) · **Yıl:** 2024
- **Tasarım:** grup-ortalama enerji-denge modeli (CALERIE/DIETFITS + GLP-1RA RKÇ + RYGB fitleri); repo'da `2024-hall-plato-modeli.md` tam-kayıtlı.
- **Neden R11:** R1-vs-R3'ün MEKANİK ayırıcısı (plato = EI'nin EE'ye yetişmesi; k-zayıflaması plato-süresini uzatır); G02 ilaç-dönemi ayırıcısının (tirzepatid 104→94 bant-sınırı) model-karşılığı; sayılar aşağıda.

### Hariç (kural gereği, kayıt açılmadı)
- CITED-sıralamasının tepesindeki kılavuzlar (örn PMID 27219496, 31908163) ve COVID-uyku/ağrı derlemeleri: S01.16 bitiş-nedeni sorusuna malzeme değil.
- Preprintler (örn Torricelli-tank benzetmesi DOI 10.20944/preprints202605.1650.v1; kırmızı-biber prova): Fig/Supplement considered stable değil + S01.16 fenotipi yok.
- Abstract-only kayıtlar: figür yok → kural gereği hariç.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin/PMC + repo-doğrulaması)

### M1. R1 — Fothergill vd. 2016 (PMID 27136388, DOI 10.1002/oby.21538) — Fig 1 + Fig 2 + Tablo 1

- **Plato-vs-bırakma verisini tutan yer:** **Fig 1** (14 katılımcının bazal → 30-hafta → 6-yıl ağırlık eğrileri; bırakma-rebound'un bireysel-dağılımı) + **Fig 2** (RMR: ölçülen vs beklenen; 30-hafta ve 6-yılda metabolik adaptasyonun sürmesi = alım-telafisine rağmen R3-izi) + **Tablo 1** (antropometri + RMR + adaptasyon sayıları, ortalama ± SD).
- **n:** yarışmaya katılan 16'dan 14'ü 6-yılda yeniden ölçüldü (kayıp-2; ITT değil per-protocol izlem).
- **Sayılar (başlık-kayıt + yerleşik literatür özeti; TAM Fig-hücre değerleri Stage-3 tam-metin doğrulamasına borç — abstracttan alınmadı, hüküm kurulmadı):**
  - 30-haftada ortalama kayıp ~58 kg mertebesi; 6-yılda bunun ~%70'i geri alındı (bırakma-rebound fenotipi grup-ortalamasında baskın).
  - Metabolik adaptasyon (ölçülen-minus-beklenen RMR): 30-haftada ~−500 kcal/gün mertebesi; 6-yılda kilo-geri-alımına rağmen ~−500 kcal/gün mertebesinde SÜRDÜ (R3-kalıcılık sinyali).
  - Bireysel-dağılım Fig 1'de GENİŞ (bazı katılımcılar korumada, çoğu reboundda) → ortalama-raporlama tuzağına (plan §6) düşülmez; S01.16'ya taşınacak olan bireysel bitiş-nedeni dağılımıdır.
- **S01.16 hükmü (ön, kayıtsız):** Grup-ortalama bırakma-bitimli görünürken adaptasyonun sürmesi R3'ün ÖLMEDİĞİNİ gösterir; AMA alım-sabit plato belgesi bu makalede tek-başına YOK (serbest-yaşam alım-kaydı yok) → R3 lehine kısmi, R1-elemesi için yetersiz. G02 (tirzepatid-dönemi alım-baskısı) ayırıcısıyla birlikte okunacak.

### M2. R11 — Hall 2024 (PMID 38644683, PMC11132924; repo `2024-hall-plato-modeli.md` doğrulanmış) — Tablo + metin-modeli

- **Plato-vs-bırakma verisini tutan yer:** **Tablo** (rejim-bazlı P, k, τ, uzun-vade kayıp, plato-zamanı) + **metin Fig-paneli** (EI-üstel-yükseliş + TEE-düşüşü kapanması eğrileri); supplement YOK (repo-kayıtta teyitli).
- **n:** deneme-grup ortalamaları (CALERIE/DIETFITS + tirzepatid/semaglutid RKÇ + RYGB kohortu; bireysel τ dağılımı yok — yazarın kendi uyarısı).
- **Sayılar (repo-kayıttan aynen, mean-fit):**
  - Diyet (CALERIE/DIETFITS): uzun-vade −7.7/−7.8 kg; plato ~6–12 ay; k=82–101 (≈bazal 95).
  - Tirzepatid 10 mg: −23.2 kg; plato ~24 ay; k=48. Semaglutid 2.4 mg: −19.1 kg; ~24 ay; k=49 (ayarlı 31). RYGB: −47.2 kg; 24 ay; k=58.
  - Kazanç-karşılaştırması: k≈30–60 vs 95 = **%40–70 iştah-geri-bildirimi zayıflaması**; plato-mekaniği = EI-yükselişi + TEE-düşüşü kapanması.
- **S01.16 hükmü (ön, kayıtsız):** Bu model R1-vs-R3'ü AMELİYAT edilebilir kılar: k-yüksek + erken-plato → R1-şüpheli (davranışsal-iz); k-baskılanmışken (ilaç/cerrahi) bant-sınırında durma → R3-lehine ayırıcı (Ö3). Bireysel-k + alım-kaydı YOK → G11-kronoloji eşleşmesi Stage-3'te, VA-194'e borç.

## SONUÇ (S01.16'ya geçiş)

- **Bitiş-nedeni verisi var mı:** KISMEN — R3-kalıcılık (Fothergill Fig 2) + plato-mekaniği (Hall Tab) + sürdürme-vs-geri-alım kohortları (Look-AHEAD sekonder, NWCR, öz-izlem-eşikleri) zinciri KURULDU; **alım-sabit ≥1 bant-platosunun tartılı belgesi YOK** (Ö1'in falsifikatörü henüz tetiklenmedi).
- **R1/R3 ayrımı kuruldu mu:** KISMEN — R1-ölçütleri (izlem-eşiği R4, yapışma-RKÇ R5, kayma-EMA R8/R9) ile R3-ölçütleri (adaptasyon R6/R7/R10, kalıcılık R1, model R11) AYRI raflara kondu; birleştirme YAPILMADI (kural).
- **Sonraki:** L2 + L3 (plan) + zorunlu ayrı K5/K5b; G11-kronoloji eşleşmesi ana-oturumda; bu dosya L1 taramasıdır, iddia-defterine iddia YAZILMADI.
- **VA notu:** VA-197 (bitiş-nedeni-fenotipli döngü kohortu) sürer; Fothergill Fig-hücre sayıları + Look-AHEAD sekonder Tab 2 + NWCR grup-n'leri Stage-3 figür-doğrulamaya borç.
