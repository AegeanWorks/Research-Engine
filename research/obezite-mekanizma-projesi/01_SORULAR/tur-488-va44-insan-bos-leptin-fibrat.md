# Tur 488 — VA-44 yeniden taraması: insan BOS leptini / fibrat sonlanımı YOK; kemirici halkanın kimlik doğrulaması ve yeni K5 null'ları (İddia 1917–1919)

`#VA-44` `#BOS-leptin` `#fibrat` `#gemfibrozil` `#K5` `#kimlik-dogrulama`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t488.md`](../scratch/k13-t488.md) — arama ve okumalardan **önce** kaydedildi.
**Kapsam:** İddia `672` / VA-44. Europe PMC REST API (`www.ebi.ac.uk/europepmc/webservices/rest/search`), RESULT_TYPE=core, 2026-11-21.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1917–1919 (3) | 672 (kaynak + aleyhte + gerekçe) | 0 (VA-44 açık, gerekçe daraltıldı) | 0 |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan fibrat+BOS leptini çalışması YOK | Daraltılmış `TITLE_ABS` sorgularında yalnızca Banks 2018 (BOS **trigliseridi**) ve Bouaziz-Amar 2025 (AD kohortu, fibrat yok) çıktı | ✅ **Tuttu** |
| **Ö2** | Banks 2004 / Banks 2018 gerçek, ~~28912543~~ alakasız | 3/3 kimlik doğrulandı: 15111494 = Banks 2004 *Diabetes*; 28990588 = Banks 2018 *Int J Obes*; 28912543 = Zhou 2017 fukozilasyon/HepG2 (gerçekten alakasız) | ✅ **Tuttu** |
| **Ö3** | Fenofibrat serum leptinini insanlarda düşürüyor | Bu turda ayrı bir daraltılmış sorgu yapılmadı → **çözülmedi**, 672'deki not korundu ama güçlendirilmedi | ⚠ **Test edilmedi** |
| **En çok yanlış beklenen (Ö1)** | Küçük bir insan çalışması bulunabilir | Bulunamadı; "yok" hükmü **çoklu daraltılmış sorgu + kimlik doğrulaması**yla desteklendi | ✅ **Tuttu** |

## §2 — Arama kaydı (sorgular ve sonuç sayıları)

| # | Sorgu (Europe PMC) | Hit | Hüküm |
|---|---|---|---|
| Q1 | `(fibrate OR fenofibrate OR gemfibrozil) AND leptin AND ("cerebrospinal fluid" OR CSF)` | 216 | Geniş OR; üst sonuçlar derleme — **ayrıştırıcı değil**, K12g kuralı gereği türetilmiş terimlerle hüküm verilmedi |
| Q2 | `EXT_ID:15111494 OR EXT_ID:28990588 OR EXT_ID:28912543` | 3 | Kimlik doğrulaması (§3) |
| Q3 | `fenofibrate AND leptin AND (human OR patients)` | 1134 | Geniş; üst sonuçlar lipodistrofi/olgu — ilgisiz |
| **Q4** | `(TITLE_ABS:gemfibrozil OR TITLE_ABS:fenofibrate OR TITLE_ABS:fibrate) AND TITLE_ABS:"cerebrospinal fluid" AND TITLE_ABS:leptin` | **1** | **Belirleyici negatif:** yalnızca PMID 28990588; insan BOS **trigliserid**, BOS leptini yok |
| **Q5** | `TITLE_ABS:"cerebrospinal fluid leptin" AND FIRST_PDATE:[2018-01-01 TO 2026-12-31]` | **1** | PMID 40883862 — BOS/plazma leptini ölçülmüş ama **fibrat kolu yok** |
| **Q6 (K5)** | `(TITLE_ABS:leptin AND TITLE_ABS:"blood-brain barrier") AND (TITLE_ABS:triglyceride OR TITLE_ABS:gemfibrozil OR TITLE_ABS:fenofibrate) AND FIRST_PDATE:[2018-01-01 TO 2026-12-31]` | **3** | PMID 40418654 (null), 31222048 (vagus-liver), 31926192 (intranasal) — §4 |

## §3 — Kimlik doğrulaması (K12b / lehte geçiş)

- **PMID 15111494** — Banks WA, Coon AB, Robinson SM ve ark. *Diabetes* 2004;53(5):1253-1260, doi:10.2337/diabetes.53.5.1253. Başlık: *"Triglycerides induce leptin resistance at the blood-brain barrier."* Özetten birebir: *"Treatment with gemfibrozil ... reversed both hypertriglyceridemia and impaired leptin transport."* → 672'nin kemirici/in-vitro halkasının **doğru** birincil kaynağı.
- **PMID 28990588** — Banks WA, Farr SA, Salameh TS ve ark. *Int J Obes (Lond)* 2018;42(3):391-397, doi:10.1038/ijo.2017.231. Başlık: *"Triglycerides cross the blood-brain barrier and induce central leptin and insulin receptor resistance."* Özetten: *"Human CSF was determined to contain triglycerides, a finding previously unclear."* ve *"Decreasing serum triglycerides with gemfibrozil improved both learning and memory inversely proportionate to triglyceride levels."* → **Kritik ayrım:** insan BOS ölçümü **trigliseriddir**; leptinin BOS düzeyi veya BOS:serum oranı ölçülmemiştir. Bu yüzden VA-44 kapanmaz.
- **PMID 28912543** — Zhou Y ve ark. *Sci Rep* 2017;7:11563 — 2-fluorofucose / HepG2 fukozilasyonu. T150 §9'da çizilmiş olan bu atfın **gerçekten alakasız** olduğu bağımsız olarak teyit edildi (K12b gerileme yok).

## §4 — K5 aleyhte geçiş (lehte geçişten ayrı, kasıtlı)

1. **PMID 40418654 (Niraula, Hansen, Bullock, Erickson, Banks; *Endocrinology* 2025;166(8):bqaf095)** — fare HFD çalışması. Özetten birebir: *"HFD did not alter the rate of insulin, leptin, or ghrelin transport across the BBB."* Serum TG yükselmemiş; yalnızca lüminal yüzey bağlanması hipotalamusta artmış, diğer beyin bölgelerinde azalmış. → Banks 2004'ün **TG'ye özgü** hükmine karşı **koşul sınırlayıcı**: hipertrigliseridemi olmayan HFD/obezitede leptinin KBB taşınması bozulmaz. (İddia 1918)
2. **PMID 40883862 (Bouaziz-Amar ve ark.; *Clin Chem Lab Med* 2025;63(12):2460-2467, PMC12575012)** — n=140, BOS ve plazma leptini yüksek korelasyonlu (**r=0.79, p<0.0001**); AD biyobelirteci pozitiflerde BOS leptin 74.7 ng/L vs kontrol 120.9 ng/L (p<0.01); yaş/cinsiyet/BMI/eGFR ayarı sonrası amiloid oranıyla negatif ilişki (p<0.01). → **Çift yönlü aleyhte:** (a) insan BOS leptini ölçülebilir → "LP yapılamaz" gerekçesi geçersiz; (b) plazma leptini santral aktiviteyi yansıtıyorsa BOS ölçümünün kendisi gereksiz olabilir → fibrat çalışmasında BOS sonlanımı seçilmemiş olması **mantıklı bir tasarım kararı** da olabilir. VA-44'ün gerekçesi "imkânsızlık"tan "sonlanım tercihi/nedensel test eksikliği"ne daraltıldı. (İddia 1919)
3. PMID 31222048 (Hackl 2019, *Nat Commun*) ve 31926192 (Khafagy 2020, *J Control Release*) tarandı; ikisi de taşıma ölçümü değil (sırasıyla vagus→karaciğer akışı ve intranazal verimlilik), hükme etkisi yok.

## §5 — Ne değişti

- **İddia 672** (kanonik defter): kaynak hücresine doğrulanmış Banks 2004 + Banks 2018 kimlikleri eklendi; aleyhte veri hücresine Niraula 2025 null'u ve Bouaziz-Amar 2025 fizibilite/karşı-yorumu işlendi; durum hücresine T488 yeniden tarama şerhi düşüldü. `~~PMID 28912543~~` çizilmiş hâli korundu (Kural 7).
- **İddia 1917–1919** eklendi: negatif tarama sonucu, K5 null, insan BOS leptini fizibilitesi.
- **VA-44** (veri-aciklari.md): 2026-11-21 tarihli arama kaydı ve daraltılmış gerekçe eklendi; **açık kaldı**.
- Türetilmiş dosyalar `uret.py` + `sentez_uret.py` ile yenilendi.

## §6 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ **açık** — insan fibrat+BOS leptini çalışması yok; artık "yöntemsel imkânsızlık" değil "sonlanım seçilmedi / nedensel test yapılmadı" |
| Ö3 (fenofibrat→serum leptini insan verisi) | Bu tur test edilmedi; 672'deki mevcut not kaynaksız kalmaya devam ediyor → **yeni VA önerisi: VA-198** |

**Kendi hatalarım / kalibrasyon:** İlk geniş sorgular (Q1, Q3) 216 / 1134 sonuç döndürdü; bunlardan "çalışma yok" hükmü çıkarılamazdı (K12g: türetilmiş terimlerle arama). Hüküm yalnızca alan-kısıtlı Q4/Q5/Q6 ile verildi. Bu, ajanın "geniş arama = negatif kanıt" yanılgısına karşı aldığı önlemdir; yanlış alarm üretilmedi.
