# ÇALIŞMA KAYDI — Hall 2019, inpatient UPF ward RKÇ + ED-eşleşme sorgusu (T283 S01.9 L2)

> **TARAMA NOTU (T283, 2026-11-04):** Tam sorgu dizesi (değiştirilmeden): `TITLE_ABS:(ultra-processed OR UPF OR "food matrix" OR "energy density") AND TITLE_ABS:(Hall OR "inpatient" OR ward OR "randomized")` · Veritabanı + uç: Europe PMC REST `search?query=...&format=json&pageSize=25&resultType=core` · hitCount: **781** · Döndürülen: ilk 25 relevance-sıralı tarandı; bu kayıt yalnızca Fig/Tab-sayılarıyla hüküm kurar (abstract asla kanıt sayılmaz). ED-eşleşmiş ikinciller abstract-seviyesinde listelendi, Fig borcu ayrıdır.

---

## KÜNYE
- **Başlık:** Ultra-Processed Diets Cause Excess Calorie Intake and Weight Gain: An Inpatient Randomized Controlled Trial of Ad Libitum Food Intake
- **Yazarlar / yıl / dergi:** Hall KD et al. / 2019 / Cell Metabolism 30(1):67–77.e3
- **DOI / PMID:** 10.1016/j.cmet.2019.05.008 / PMID 31105044 (PMCID PMC7946062; düzeltme PMID 31269427; editoryal yorum PMID 33027677)
- **Tam metne erişildi mi:** evet (PMC tam metin + Fig 1–4 + Tab 1–3; bu turda okundu)
- **Supplement okundu mu:** hayır (7-günlük menü supplementi sistematik çekilmedi; Table 1 ana metinden alındı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T283 (S01.9, L2)

## SINIFLANDIRMA
- **D kodu:** D1 (insan inpatient randomize çapraz-geçişli RKÇ; n=20; alım tartılan-yiyecek + kompozisyonla, kilo DXA/tartı + DLW/oda ile objektif)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gerçek diyet maruziyeti (UPF %81.3 vs %0 enerji, sunulan ~5435 kcal/gün); insanda ölçülen aralık = aynı popülasyonda ad-lib alım; oran = 1 kat (doğrudan insan)
- **İlgili katman(lar):** L2 (altta L1 enerji dengesi)
- **İlgili hipotez kartı/kartları:** S01.9
- **Rakip model bağlantısı:** M-UPF (EBM-koluna ED-confound üzerinden bağlanır; aşağıda)

## TASARIM
- **Model sistemi:** insan / NIH Clinical Center MCRU yatan hasta; yaş (ort±SE) 31.2±1.6, BMI 27±1.5 kg/m2, kilo-stabil erişkin; 10 erkek + 10 kadın
- **n:** toplam 20 ; grup başına sıra-random 2 kol (önce-UPF / önce-unprocessed) ; **biyolojik replikat** 20 çapraz-geçiş / teknik replikat yok
- **Süre:** 28 gün kesintisiz yatış; her diyet 14 gün, arada washout yok, run-in yok
- **Maruziyet / müdahale:** ad-lib UPF diyet vs ad-lib unprocessed diyet; günde 3 öğün (60 dk/öğün, 7-gün rotasyon) + gün-boyu uygun-snack + su; sunulan miktar ~2× bakım ihtiyacı (1.6× resting EE)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** çapraz-geçişli kontrol (her katılımcı kendi kontrolü); sunulan öğünler kalori + makro + şeker + sodyum + lif + enerji-yoğunluğu (içecek-dahil) açısından eşleştirilmeye çalışılmış (Tablo 1)
- **Randomizasyon:** var (sıra-random) · **Körleme:** katılımcı yok (yemek görünür) / uygulayıcı yok / analiz belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** ad-lib metabolize-edilebilir enerji alımı (registry/sonlanım-kayması bu okumada doğrulanmadı → K9 borç)
- **Ölçüm yöntemi:** tartılan tüketim × besin-kompozisyon tablosu (metabolize-enerji); tartı + DXA (vücut-komp.) + DLW (serbest-yaşam EE) + solunum-odası (24-sa EE/RQ) + CGM + OGTT + açlık-kan paneli
- **Kayıt (registry) no ve protokol uyumu:** (K9 — bu kayıtta doğrulanmadı; sonlanım kayması hükmü yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (insan)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — kısmen (satüre/total + omega-6/3 Tablo 1'de; kaynak-detay supplementte)
- [ ] Sükroz/nişasta eşlenmiş — toplam-şeker eşlenmeye çalışılmış; eklenmiş/total-şeker fraksiyonu eşlenmemiş (aşağıda)
- [ ] Termonötralite belirtilmiş — yok
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — öğün-zamanı var (3 öğün + snack), ışık-döngüsü yok
- [ ] Barındırma (tekli/çoklu) belirtilmiş — koğuş-yatış (MCRU)
- [ ] Her iki cinsiyet — evet (10E/10K; cinsiyet-etkisi p=0.28 NS)

Hücre çalışması ise (§3.4):
- Uygulanamaz (insan RKÇ).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ad-lib enerji alımı (2-hf ort) | unprocessed: baz (fark-tablosu) | UPF: +508±106 kcal/gün | +508 kcal/gün | — | p=0.0001 | Fig 2A/2B + metin |
| Son-hafta enerji alımı | unprocessed | UPF | +459±105 kcal/gün | — | p=0.0003 | metin (washout-yokluğu duyarlılığı) |
| Karbonhidrat alımı | — | UPF | +280±54 kcal/gün | — | p<0.0001 | Fig 2B |
| Yağ alımı | — | UPF | +230±53 kcal/gün | — | p=0.0004 | Fig 2B |
| Protein alımı | — | UPF | −2±12 kcal/gün | — | p=0.85 NS | Fig 2B |
| Öğün-dağılımı (UPF−unprocessed) | — | — | kahvaltı +144±39; öğle +248±39; akşam +108±41 kcal/gün | — | p=0.0014 / p<0.0001 / p=0.017 | Fig 2C |
| Vücut ağırlığı (2-hf) | unprocessed −0.9±0.3 kg | UPF +0.9±0.3 kg | ~1.8 kg (kollar-arası) | — | p=0.007 / p=0.009 | Fig 3A/3D |
| Ağırlık-farkı ↔ alım-farkı korelasyonu | — | — | r=0.8 | — | p<0.0001 | Fig 3B |
| Yağ-kütlesi (DXA) | unprocessed −0.3±0.1 kg | UPF +0.4±0.1 kg | ~0.7 kg | — | p=0.05 / p=0.0015 | Fig 3C/3D |
| Yağsız-kütle (DXA) | unprocessed −0.6±0.3 kg | UPF +0.5±0.3 kg | ~1.1 kg | — | p=0.08 / p=0.09 NS (eğilim) | Fig 3D |
| Tüketilen diyet enerji-yoğunluğu | 1.09±0.02 kcal/g | 1.36±0.02 kcal/g | +0.27 kcal/g | +%~25 | p<0.0001 | metin (tüketilen) |
| Sunulan öğün ED (içecek-dahil) | 1.028 kcal/g | 1.024 kcal/g | −0.004 kcal/g | ~eşleşmiş | — | Tablo 1 (3 öğün) |
| Sunulan öğün non-beverage ED | 1.057 kcal/g | 1.957 kcal/g | +0.90 kcal/g | +%~85 | — | Tablo 1 + metin |
| Sunulan günlük (öğün+snack) non-beverage ED | 1.151 kcal/g | 2.147 kcal/g | +~1.0 kcal/g | +%~87 | — | Tablo 1 |
| Sunulan protein-fraksiyonu (öğün+snack) | %15.6 | %14.0 | −1.6 puan | — | — | Tablo 1 |
| Tüketilen sodyum | 4.6±0.2 g/gün | 5.8±0.2 g/gün | +1.2 g/gün | — | p<0.0001 | metin |
| Tüketilen toplam lif | 45.8±2.3 g/gün | 48.5±2.3 g/gün | +2.7 g/gün | — | p=0.41 NS | metin |
| Tüketilen toplam şeker | 96.6±4.0 g/gün | 93.3±4.0 g/gün | −3.3 g/gün | — | p=0.57 NS | metin |
| Eklenmiş/total-şeker oranı (sunulan öğün) | ~%1 | ~%54 | — | — | — | metin (fraksiyon) |
| Yemek yeme-hızı | unprocessed baz | UPF +17±1 kcal/dk; +7.4±0.9 g/dk | — | — | p<0.0001 her ikisi | Fig 2F |
| Yeme-hızı-farkı ↔ alım-farkı | — | — | r=0.45 | — | p=0.047 | metin |
| Lezzet/tanıdıklık VAS + açlık/tokluk/memnuniyet VAS | — | — | fark yok | — | NS (örn. lezzet +4.8±3.1 p=0.13) | Fig 2D/2E |
| OGTT glukoz/insülin; Matsuda; CGM ort/CV | — | — | fark yok (Matsuda 3.9±0.2 vs 4.5±0.2) | — | p=0.1 (Matsuda); OGTT/CGM NS | Fig 4A–C |
| DLW enerji-harcaması (2-hf ort) | 2385±43 kcal/gün | 2526±43 kcal/gün | +171±56 kcal/gün | — | p=0.006 (denge-durumu farkına atfedildi) | Tablo 2 |

- **Dağılım ölçüsü:** mean±SE (makalede SE; SD'ye çevrilmedi — grup-ortalama hükmü, bireysel SD yok)  ← *(SEM ise SD'ye çevir: SD = SEM × √n)*
- **Baz değer (K8):** kilo-stabil erişkin, BMI 27±1.5; mutlak baz-kilo tablosu bu özet-kayda çekilmedi (Fig 3A eğrisi)
- **Doz–yanıt (K4):** kaç doz seviyesi 1 karşılaştırma (UPF vs unprocessed); monotonik yok; eğrinin şekli yok
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü — Fig 2A'da UPF-kolu 14-gün boyunca yüksek; UPF-kolunda lineer düşüş −25.5±6.4 kcal/gün² (p<0.0001), unprocessed-kolu −7.7±6.4 (p=0.23 NS); kollar-arası eğim-farkı p=0.051
- **Etki büyüklüğü (standardize):** bu kayıtta hesaplanmadı (SE→SD çevrimi + havuz-SD borcu)
- **Dropout / kayıp veri:** dropout bildirimi bu özet-kayda çekilmedi (DLW n=19 — 1 denek QC-dışı, Tablo 2; karaciğer-yağ n=13)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2A günlük-EI eğrileri + Fig 3A günlük-kilo eğrileri (nokta-değer çekilmedi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Koğuş-kontrollü çapraz-geçişte UPF-diyeti ad-lib alımı büyütür (Fig 2A/2B'de +508 kcal/gün; makro-kırılımı KH+yağ, protein sabit) ve 2-haftada ağırlık-farkı alım-farkıyla birlikte yürür (Fig 3B r=0.8). Yeme-hızı UPF-kolunda yüksektir (Fig 2F) ve hız-farkı alım-farkıyla koreledir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) UPF-etkisinin ED'den bağımsız payını göstermiyor: sunulan-öğün ED-eşleşmesi içecek-dahil artefaktıdır (Tablo 1'de 1.024 vs 1.028); non-beverage sunulan ED +%~85 yüksek (1.957 vs 1.057) ve tüketilen ED +%~25 yüksek (1.36 vs 1.09, p<0.0001) — yazarın kendisi non-beverage-ED katkısını olası açıklar (Rolls-atfı). Formal ED-aracılık/mediation sayısı makalede YOK → "UPF etkisinin ED ile açıklanma payı = sayı ile verilemez (bu Fig setinde ayrıştırılmadı)" hükmü zorunludur. (ii) Fruktoz/şeker-fraksiyonunun izole etkisini göstermiyor: tüketilen toplam-şeker ve toplam-lif farksız (p=0.57 / p=0.41); sunulan eklenmiş/total-şeker oranı (%54 vs %1), çözünmez/total-lif oranı (%16 vs %77), satüre/total-yağ ve omega-6/3 oranları eşleşmemiş → fruktoz-özgüllüğü izole edilmedi. (iii) Protein-leverage en-fazla ~%50 açıklar (yazarın kendi tavan-hesabı, tam-leverage varsayımıyla) — izole kanıt değil.
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** randomize-atama altında alım-farkı nedensel yoruma uygun, ancak non-beverage-ED + protein-fraksiyonu + yeme-hızı + lif/yağ-kompozisyonu eşzamanlı farklı olduğundan UPF-etiketi YETERLİ/GEREKLİ sayılamaz; ED-confound ayrıştırması yapılmadan M-UPF'e taşınamaz
- **Ters nedensellik kontrolü (K7):** uygulanabilir (kilo↔alım) ancak 2-haftalık ward-deseninde ters-yön dışlanır: sıra-etkisi p=0.64 NS; ağırlık-farkı alım-farkıyla korele (Fig 3B); kilo→alım ters-yönünü destekleyen ayrıştırıcı veri yok; asıl tehdit ters-nedensellik değil ED-confound'dur (yukarıda)
- **İnsana çeviri mesafesi:** doğrudan insan ama 28-gün koğuş + ücretsiz-hazır-yemek + seçimsiz-menü + zorunlu-hafif-egzersiz bağlamı; maliyet/kolaylık/seçim-mekanizmaları test-dışı (yazarın kendi kısıtı); serbest-yaşam genellenebilirliği yok

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Sunulan kalori, makro, şeker, sodyum, lif eşleştirilmesine rağmen UPF-diyeti ad-lib alımı ve kiloyu artırır; ultra-işlenmiş-gıda kısıtlaması obezite-önleme/tedavisinde etkili strateji olabilir.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** toplam-şeker/lif/sodyum "eşleşmesi" sunulan-öğün düzeyinde ve içecek-dahil ED ile sağlanmış; tüketilen non-beverage-ED, protein-fraksiyonu, lif/yağ-alt-tipleri ve yeme-hızı eşleşmemiş — veri, iddiadaki "eşleşmeye-rağmen" cümlesini tüketilen-diyet için doğrulamaz

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** washout/run-in yok (son-hafta duyarlılığı +459 ile korunsa da); n=20, 2-hafta/kol (kısa); körleme yok; metabolize-enerji hesabı lif-sindirilebilirliğini hafife alabilir — yazarın kendi notu: unprocessed-insolübl-lif ~%77 ile ~330 kcal/gün aşırı-tahmin → gerçek alım-farkı ~500'den BÜYÜK olabilir (dışkı-toplama yok); DXA yağsız-kütle sodyum-sıvı-kaymasıyla bulanık (sodyum-farkı↔FFM r=0.63, ↔kilo r=0.64); oda-günlerinde alım-farkı yok (Tablo 2 — kontrollü-gün artefaktı)
- **İstatistik sorunları:** çoklu-öğün/kan-paneli karşılaştırmalarında düzeltme bu özet-kayda çekilmedi; SE-raporlama (SD çevrimi borç); bireysel-SD/CI şeritleri Fig'den sayısallaştırılmadı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH intramural (yazar beyanı; veriyi geçersiz kılmaz)
- **Tekrarlanabilirlik (K10):** düzeltme PMID 31269427 + yorum PMID 33027677 not edildi; bağımsız ED-eşleşmiş tekrar bu Fig setinde YOK — adaylar abstract-seviyesinde: Robinson 2026 meta (PMID 42746678, 10 RKÇ; alım SMD 0.18–0.44 modele-göre-değişken-anlamlılık; kilo SMD 0.65; yeme-hızı SMD 0.96); Barros 2026 2×2 UPF×ED preload (PMID 42633852); Gama 2026 2×2 UPF×ED gliko-insülinemik (PMID 42588167, PMCID PMC13468057); Ludwig 2026 şerhleri (PMID 41500195; PMID 42063358 — "ED/besin-kompozisyonu-ötesi UPF-etkisi kurulmadı"). Hiçbiri bu turda Fig-düzeyinde okunmadı → Fig borcu.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (bu turda iddia-defterine yazılmadı — tek-dosya kuralı)
- **Bu çalışmanın zayıflattığı iddia(lar):** (bu turda iddia-defterine yazılmadı — tek-dosya kuralı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Robinson E 2026 Crit Rev Food Sci Nutr (PMID 42746678); Barros LM 2026 Appetite (PMID 42633852); Gama IRS 2026 Nutrients (PMID 42588167 / PMCID PMC13468057); Ludwig DS 2026 Cell Metab (PMID 41500195); Ludwig DS 2026 Crit Rev Food Sci Nutr (PMID 42063358)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — bu turda yazılmadı): non-beverage-ED + protein-fraksiyonu eşleşmiş UPF ward-tekrarı; fruktoz-vs-glukoz izole-kol; dışkı-enerjili metabolize-enerji doğrulaması
