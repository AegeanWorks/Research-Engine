# S01.06 T296 L1 FLINT-VAS VALIDASYON — Europe PMC (2026-11-04)

**Tur:** 296 · **Soru:** S01.06 Flint-VAS bataryası (tekrarlanabilirlik + alım-öngörüsü) · **Katman:** L1 (ölçüm)
**Kural:** figürler + supplementler, asla abstract. Yazar cümlesi (abstract/discussion) VERİ sayılmaz, iddia sayılır. Abstract-only kayıt taslak sayılır, iddia üretmez.
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-04). VERİ ilkesi bu taramaya uygulandı: sayı yalnızca Fig/Tab/supplement/metinden alınır; abstracttan alınan sayı VERİ tablosuna girmez, ayrıca etiketlenir. KÜNYE/SINIFLANDIRMA/TASARIM/VERİ/YAZAR İDDİASI/ZAYIFLIKLAR/BAĞLANTILAR mantığı aday bloklarında korunur.

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(Flint) AND TITLE_ABS:(visual analogue scale OR VAS) AND TITLE_ABS:(appetite OR satiety)
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Flint)%20AND%20TITLE_ABS:(visual%20analogue%20scale%20OR%20VAS)%20AND%20TITLE_ABS:(appetite%20OR%20satiety)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=25&resultType=core`
- **Tarih:** 2026-11-04
- **Filtre:** `PUB_YEAR:[2000 TO 2026]` (2000–2026; VA-194 plan filtresi)
- **hitCount:** **0** (resultType=core; `resultList.result = []`; webfetch ile aynı endpointte doğrulandı)
- **Kayıt:** `02_LITERATUR/kayitlar/2026-s01-06-T296-L1-flint-validasyon.md`
- **Not:** Bu dosyada YALNIZCA yukarıdaki tek dize çalıştırıldı. L2/K5/K5b bu dosyada ÇALIŞTIRILMADI. Bu tarama iddia-defterine iddia YAZMAZ.

## SIRALAMA İLKESİ (S01.06-T296-L1)

Tekrarlanabilirlik (test-retest CR/ICC/kappa, güç/n hesabı) + alım-öngörüsü (VAS vs ölçülen ad-lib kcal/g, r/beta, Fig/Tab) taşıyanlar üstte; wanting-tek-başına ve intake-yok kayıtlar ayrı etiketlenir; derleme/kesitsel/hayvan alta; abstract-only hariç (kural). Sorgu 0-hit verdiği için sıralanacak aday yoktur; aşağıdaki §ADAYLAR sorgu-sonucunu (0) + Fig-çapası bağlam kayıtlarını (sorgu-dışı, açık etiketli) ayrı tutar.

## ADAYLAR (sorgu-dili: 0)

### Sorgu-sonucu: 0 aday

- Europe PMC `TITLE_ABS:(Flint)` yazar-adını yakalamaz (Flint başlık/özette geçmez; alan-dışı). Bu nedenle kanonik Flint 2000 kaydı (`PMID 10702749`) bu dizeyle dönmez. Bu bir yokluk-hükmü DEĞİLDİR; sorgu-kapsam notudur.
- En-yakın ıskalar (kural gereği kayıt açılmadı, Fig-sayısı YAZILMADI):
  - `TITLE_ABS:(Flint) AND TITLE_ABS:(appetite OR satiety)` → 3 hit, üçü de Flint-michigan/Flint-J-ilaç-yazarlı ıskalar (Flint-VAS değil).
  - `TITLE_ABS:(Flint) AND TITLE_ABS:(VAS)` → 1 hit (Eckerberg 2004 uyku-ailesi, Flint-VAS değil).
  - Serbest-alan `Flint AND (visual analogue scale) AND (appetite OR satiety)` → 179 hit, başı flint-mısır/Flint-SW-stigma ıskaları (TITLE_ABS kısıtı kalkınca özgüllük çöker).

### Fig-çapası bağlam kayıtları (sorgu-dışı; VA-194 Fig-kanıtı için bakıldı, sorgu-hiti diye YAZILMADI)

#### R0. Flint vd. 2000 — kanonik VAS validasyonu (taslak; tam-metin borcu)

- **Başlık:** Reproducibility, power and validity of visual analogue scales in assessment of appetite sensations in single test meal studies.
- **PMID:** 10702749 · **DOI:** 10.1038/sj.ijo.0801083 · **Dergi:** Int J Obes Relat Metab Disord 24:38–48 · **Yıl:** 2000
- **Tasarım (abstract-düzeyi; hükme girmez):** 55 sağlıklı erkek (25.6±0.6 yaş, BMI 22.6±0.3); iki test günü aynı koşullar; açlık + 4.5 saat postprandiyal 30-dk VAS (açlık/tokluk/dolgunluk/prospektif-tüketim/yağlı-tuzlu-tatlı isteği/lezzet) + ad-lib öğün alımı.
- **ARAMA-KAPSAMI (şablon-bölümü):**
  - Nasıl bulundu: sorgu-hiti DEĞİL; `02_LITERATUR/kayitlar/2000-flint-vas-validasyon.md` kanonik kaydı + `EXT_ID:10702749` Europe PMC doğrulaması (2026-11-04).
  - Tam-metne erişim: HAYIR. Europe PMC: `isOpenAccess N`, `inPMC N`, `hasPDF N`, tek fullTextUrl DOI-subscription. Cambridge/DOI paywall önizlemesi açıldı, Fig/Tab görülmedi.
  - Supplement: yok (`hasSuppl N`).
  - Fig kontrolü: YAPILAMADI (borç). Aşağıdaki sayılar abstract-düzeyidir, VERİ sayılmaz.

#### R-A1. Stubbs vd. 2000 — VAS güvenilirlik/geçerlik derlemesi (aleyhte-çapa; Fig-borcu)

- **Başlık:** The use of visual analogue scales to assess motivation to eat in human subjects: a review of their reliability and validity with an evaluation of new hand-held computerized systems for temporal tracking of appetite ratings.
- **PMID:** 11103211 · **DOI:** 10.1017/s0007114500001719 · **Dergi:** Br J Nutr 84:405–415 · **Yıl:** 2000 (derleme)
- **ARAMA-KAPSAMI (şablon-bölümü):**
  - Nasıl bulundu: sorgu-hiti DEĞİL; R0 kaynak-madenciliği + `EXT_ID:11103211` doğrulaması.
  - Tam-metne erişim: KISMEN. Europe PMC `hasPDF N`/`inPMC N` ama Unpaywall-Cambridge PDF `Free` görünüyor; bu turda PDF Fig-seviyesinde açılmadı → Fig-borcu.
  - Fig kontrolü: YAPILAMADI (borç). Aşağıdaki cümle YAZAR İDDİASI'dır, VERİ değildir.

#### R-A2. Dakin vd. 2023 — EBT meta-analizi (bu soruya Fig-malzemesi DEĞİL; düzeltme notu)

- **Başlık:** Do eating behavior traits predict energy intake and body mass index? A systematic review and meta-analysis.
- **PMID:** 36305739 · **PMCID:** PMC10078190 (açık erişim) · **Dergi:** Obes Rev 24:e13515 · **Yıl:** 2023
- **ARAMA-KAPSAMI (şablon-bölümü):**
  - Nasıl bulundu: sorgu-hiti DEĞİL; önceki `2000-flint-vas-validasyon.md` atfının kontrolü.
  - Tam-metne erişim: EVET (PMC10078190 fullTextXML çekildi, 294512 karakter).
  - Fig kontrolü: YAPILDI (metin-taraması): XML'de `Flint` 0, `visual analogue` 0 geçti. Bu nedenle bu meta-analiz Flint-VAS Fig-kanıtı DEĞİLDİR; önceki kayıttaki "Dakin ile doğrulandı" cümlesi bu soruya taşınmaz. Sayıları bu dosyaya VERİ diye YAZILMADI.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız Fig/Tab görülen; abstract değil)

### M0. R0 — Flint 2000 (Fig YOK; abstract-düzeyi sayılar — VERİ değil, tavan D4/E3)

- **Sayıları tutan yer:** Fig/Tab YOK (tam-metin borcu). Sayılar Europe PMC `abstractText` + önceki kanonik kayıttan aynen:
  - **Tekrarlanabilirlik:** CR aralığı 20–61 mm; fasting + pik/nadir > mean-4.5s (daha dar). Diyet standardizasyonu hiçbir parametreyi iyileştirmedi.
  - **Güç:** paired dizayn, güç 0.8 → açlıkta 10 mm, mean-4.5s'te 5 mm fark için n=18 yeterli; spesifik-yiyecek-isteği veya unpaired dizaynda daha çok denek gerekir.
  - **Alım-öngörüsü:** 4.5-saat mean VAS vs sonraki enerji alımı r=±0.50–0.53, p<0.001.
- **S01.06 hükmü (tavanlı):** Akut laboratuvar iştahı için reprodüktibl + ad-lib alımla korele (r~0.5). Plato öngörüsü YOK (çalışmada plato penceresi yok); serbest-yaşam tahmini YOK; obez popülasyon validasyonu YOK. Bu dosyadan S01.06 iddiası ÜRETİLMEZ (taslak).

### M-A1. R-A1 — Stubbs 2000 (Fig YOK; derleme-hüküm — VERİ değil)

- Fig/Tab doğrulanmadı (borç). Yazar-hüküm (abstract, aynen anlam): VAS beslenme-davranışıyla korele AMA enerji-alımının vekili (proxy) olacak kadar güvenilir öngörmez; öğün-başlatmayı öngörür; lab-koşulunda duyarlı + tekrarlanabilir, tekrar-protokollerinde tekrarlanamaz bulan da var; within-subject repeated-measures + diğer ölçümlerle birlikte önerilir; EARS vs kâğıt-kalem birbirinin yerine kullanılmamalı (EARS daha kısıtlı skala-kullanımı).
- **S01.06 hükmü:** Alım-öngörüsü tavanı koyar (proxy-yasağı). Flint r~0.5 ile çelişmez, tamamlar: korelasyon ≠ vekil.

## ALEYHTE-BULGULAR (ayrı başlık — VA-194)

1. **Stubbs-kısıtı (proxy-yasağı):** VAS alımla korele ama alım-vekiline dönüştürülemez; tek-başına alım-öngörüsü iddiası bu derlemeyle tavanlanır. Kaynak: Stubbs 2000 abstract-hüküm (Fig-borcu; VERİ sayılmaz).
2. **Diyet-standardizasyonu-null:** Flint'te test-öncesi diyet standardizasyonu tekrarlanabilirliği iyileştirmedi (abstract-düzeyi; Fig-borcu).
3. **Spesifik-istek + unpaired varyans-cezası:** Yağlı/tuzlu/tatlı-isteği parametreleri + unpaired dizayn daha geniş varyans → daha büyük n gerekir (abstract-düzeyi; Fig-borcu).
4. **Dakin-düzeltmesi (yokluk değil, kapsam-düzeltmesi):** Dakin 2023 EBT meta-analizi Flint-VAS içermez (fullTextXML'de 0 geçiş); bu sorunun alım-öngörüsü Fig-kanıtı olarak kullanılamaz. Önceki atıf bu dosyada Fig-kanıtı sayılmadı.

## FİG-BORCU (ulaşılamayan tam-metinler; sayı UYDURULMADI)

- **Flint 2000 tam-metni (PMID 10702749):** DOI-subscription; Europe PMC `isOpenAccess N`, `hasPDF N`, `inPMC N`. CR Fig/Tab'ı + VAS-vs-kcal saçılımı + güç-tablosu Stage-3'e borç.
- **Stubbs 2000 tam-metni (PMID 11103211):** Unpaywall-Cambridge PDF Free görünüyor ama bu turda açılmadı; reliability/validity Fig/Tab'ları + EARS-vs-P&P Fig'i Stage-3'e borç.
- **PMCID PMC6561307 / PMID 31036959 atfı (önceki kayıttan):** Doğrulanamadı — `EXT_ID:31036959` Nature Methods görüntüleme makalesine çözülüyor (iştah-VAS değil); `EXT_ID:PMC6561307` hit 0. Bu atıftan sayı TAŞINMADI; önceki kayıttaki "n=12 crossover replikasyon" cümlesi bu dosyada VERİ sayılmaz, düzeltme-borcu olarak `2000-flint-vas-validasyon.md` dosyasına işlenmelidir.
- **Dakin 2023 supplementleri:** Bu soruya malzeme olmadığı için taranmadı (borç değil, kapsam-dışı).

## SONUÇ (S01.06'ya geçiş; bu dosyada iddia-defterine iddia YAZILMADI)

- **Sorgu-sonucu:** 0 hit. Yokluk-hükmü DEĞİL (TITLE_ABS yazar-adı alan-dışı).
- **Tekrarlanabilirlik Fig-kanıtı var mı:** HAYIR (Fig-borcu). Abstract-tavan: CR 20–61 mm, n=18 (10 mm açlık / 5 mm mean-4.5s, paired, güç 0.8).
- **Alım-öngörüsü Fig-kanıtı var mı:** HAYIR (Fig-borcu). Abstract-tavan: r=±0.50–0.53, p<0.001 (mean-4.5s vs sonraki EI). Proxy-yasağı (Stubbs) ile birlikte okunur.
- **Sonraki:** R0 + R-A1 tam-metin Fig-kayıtları (`99_SABLONLAR/calisma-kaydi.md` ile makale-başına birer Fig-kaydı) Stage-3'e borç; en son ana-oturum S01.06-hükmü + VA-194 notu.
- **VA notu:** Bu tur L1-ölçüm taramasıdır; plato-prodrom ölçüm seti (VA-194) için VAS akut-laboratuvar çapası abstract-tavanında kalır, plato-çıkarımı YAPILMAZ.
