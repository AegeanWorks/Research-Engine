# TUR 186 — VA-63: raporun beş "CONFIRMED" mekanizmasının denetimi

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcı — *"Continue checking his work and fixing if needed please"*
**Denetlenen:** `PROJE_RAPORU_FINAL.md`'nin H36, H31, H01, H30, H23 kalemleri
**Yöntem:** rapordaki her nicel hükmü **altındaki betiği yeniden çalıştırarak** ve çıktı CSV'leriyle **birebir** karşılaştırarak · atıf varlığını defter + 175 tur dosyasında sayarak · bir çekinceyi (**VA-69**) kendim hesaplayarak kapatarak

---

## ÖZET KARTI

| | |
|---|---|
| **Yeni iddia** | 765-768 (4 satır) |
| **Kapanan borç** | **VA-63** · **VA-69** (kendi hesabımla) · **VA-65** (T185'te) |
| **Temiz çıkan kalem** | **H23** — 4/4 sayı doğru |
| **Düşen kalem** | **H30** — lif kolu **Z1 + Z4 başarısız**, emülgatör kolu **seçici bildirim** |
| **Temeli sağlam** | **H36, H01** — atıflar gerçek ve entegre (içerik denetimi: VA-71) |
| **Öz-düzeltme** | 1 (§0) |
| **Desen** | özet katmanı kusuru — **üçüncü kez** |

---

## §0 — Önce bir kendi hatam

⛔ *"Open Food Facts projede hiçbir yerde geçmiyor"* dedim → **yanlıştı.** Analiz **var**; grep'im kaçırdı çünkü veri çerçevesinin adı `off` ve betik E433 (polisorbat 80), E466 (CMC), E471 (mono/digliseritler) kodlarıyla çalışıyor. Emülgatör analizi gerçek — sorunu başka yerde (§2).

## §1 — ⛔⛆ H30'un lif kolu: iki ayrı ölçütten de düşüyor (iddia 765)

`va39_lif_emulgator.py` yeniden çalıştırıldı (n=81.979, ağırlıklı).

**(a) Kesitsel kol — ve betiğin KENDİ eşiği:**

| Beşlik | lif/1000 kcal | ağ. BMI | ağ. kcal |
|---|---|---|---|
| Q1 | 3.46 | **27.72** | 2320 |
| Q2 | 5.43 | 27.02 | 2293 |
| Q3 | 6.99 | 26.84 | 2176 |
| Q4 | 9.08 | 26.96 | 2045 |
| Q5 | 14.17 | **27.01** | 1850 |

BMI **monotonik değil** ve Q2'den sonra **düz**; toplam yayılım **0.71 kg/m²** ve neredeyse tamamı Q1→Q2 arasında.

⛔⛆ Betiğin **kendi başlığında ilan ettiği** geçme eşiği:
> *"VE en düşük ile en yüksek beşlik arasında **≥1.0 kg/m² fark** → Z4 '+'"*

Gözlenen **0.71** → **kendi eşiğinin altında. Z4 BAŞARISIZ.** Rapor bunu anmıyor.

WLS katsayısı −0.1406 BMI/birim lif yoğunluğu, p `0.000000` basılıyor. ⚠ Raporun *"p<10⁻¹⁵"*i **çıktının hiçbir yerinde yok**; `.6f` biçimi gerçek değeri gizliyor, n=81.979'da o mertebe **olasıdır ama doğrulanamaz.**

**(b) ⛔⛆ Ve belirleyici olan: Z1 (seküler yön).** Betiğin ikincil bölümü:

| Dalga | lif/1000 kcal | BMI |
|---|---|---|
| 2003-2004 | 6.99 | 26.29 |
| … | … | … |
| 2021-2023 | **8.26** | **27.92** |

Eğilim **+%5.82/10 yıl (p<0.0001)** → lif yoğunluğu **ARTMIŞ**, BMI de **artmış**.

**(c) VA-69 — çekincemi kendim kapattım.** "Yoğunluk bir orandır; kcal düşerken mutlak lif sabit/azalmış olabilir" diye not düşmüştüm. Hesapladım (n=81.602, ağırlıklı, 10 dalga):

| Ölçü | /10 yıl | p | Yön |
|---|---|---|---|
| **Mutlak lif (g/gün)** | **+0.737** (14.80 → 16.06) | 0.058 | **ARTIŞ** |
| lif/1000 kcal | +0.528 | 0.017 | **ARTIŞ** |
| kcal | −64.9 | 0.025 | azalış |
| **BMI** | **+1.047** | <0.0001 | **ARTIŞ** |

→ **Lif ne mutlak ne oran olarak azalmamış; ikisi de artmış.** Z1 başarısızlığı **her iki formülasyonda ayakta.**
★ Ve kcal düşerken BMI'nin yükselmesi projenin bilinen **kalori paradoksu**yla tutarlı.

### → Hüküm
**Lifin koruyucu olmadığı söylenmiyor** — kesitsel katsayı negatif ve muhtemelen gerçek. Çürütülen şey **lif azalmasının salgını sürüklediği**dir: lif azalmamıştır.
→ Raporun **kendi Z1 ölçütüyle**, H30'un lif kolu tam olarak DEHP (−%72/10yıl) ve uyku süresi için *"Z1 FAILED"* dediği gruba aittir.
⛔ **Ve rapor betiğin Z1 bölümünün tamamını atlamış**, yalnız kesitsel ilişkinin p-değerini bildirmiştir.

## §2 — ⛔⛆ H30'un emülgatör kolu: r=0.90 tek karşı-örnek dışlanarak (iddia 766)

Betiğin gerçek çıktısı **iki sonucu birlikte** veriyor:

| Ülke | Emülgatör (‰) | Obezite (%) |
|---|---|---|
| ABD | 47.55 | 40.8 |
| Birleşik Krallık | 24.42 | 29.1 |
| Fransa | 15.89 | 12.6 |
| Almanya | 15.09 | 22.8 |
| **Türkiye** | **9.47** | **42.1** |
| İspanya | 9.34 | 18.5 |

> **Tüm 6 Ülke: Pearson r = 0.4615   p = 0.3569   n = 6** → **ANLAMSIZ**
> **5 Batı Ülkesi: Pearson r = 0.9048   p = 0.0347   n = 5**

Rapor yalnız ikincisini bildiriyor (*"Open Food Facts r=0.90 Western emulsifier gradient"*) ve **null sonucu hiç anmıyor.**

★★★ Dışlanan ülke **Türkiye**'dir ve hipotezin **tek güçlü karşı-örneğidir**: emülgatör en düşük ikinci (9.47‰) ama obezite **altısının en yükseği (%42.1)**. Yani *"Batı"* alt grubu pratikte **"karşı-örnek hariç herkes"** demektir.

⛔ Ek yapısal sorunlar: **n=5** bir korelasyon için aşırı küçük · *"Batı"* **post-hoc** gruplama · veri **ülke düzeyi ekolojik**.

★ **Betik dürüsttür** — iki sonucu da basıyor, ve başlığında şunu yazıyor: *"**Open Food Facts: ürün sayısı ≠ tüketim miktarı**"*. Seçim **raporda** yapılmıştır.

## §3 — ✅ H23 temiz: dört sayı, dördü doğru (iddia 767)

Rapor: *"Walking NULL (p=0.118); VPA −1.39% fat, +0.385 kg/m² FFMI, −10.10 FLI (p<10⁻⁵⁷)"*

| Rapor | `va42_egzersiz_yogunlugu_ozet.csv` | ✓ |
|---|---|---|
| VPA −1.39% yağ | **−1.3942** (p=4.20e-58) | ✅ |
| +0.385 kg/m² FFMI | **+0.38456** (p=3.55e-58) | ✅ |
| −10.10 FLI | **−10.1016** (p=9.39e-121) | ✅ |
| Yürüme NULL p=0.118 | **0.11828** | ✅ |

★ **Raporun denetlenen tek temiz kalemi.**

⚠ **Ama çerçeve aşırı.** Orta düzey aktivite yalnız **vücut kompozisyonunda** nulldür:

| Sonlanım | Orta düzey katsayı | p |
|---|---|---|
| DXA Yağ % | −0.122 | 0.118 (null ✓) |
| DXA FFMI | +0.039 | 0.071 (null ✓) |
| **Bel çevresi** | −0.141 | **0.028** |
| **FLI** | **−2.974** | **4.4e-17** |
| **HOMA-IR (log)** | −0.057 | **2.7e-07** |

→ *"Walking NULL"* genellemesi, **aynı tabloda duran üç anlamlı sonucu** atlıyor. Yürüme karaciğer yağı, bel ve insülin direnci için **hiç de null değil.**
⚠ Ve vigoröz/orta oranı sonlanıma göre **3.4× ile 11.4×** arasında değişiyor → tek bir "yoğunluk eşiği" yok.
⚠ **K12j uyarısı:** p=4.2e-58 / 9.4e-121 değerleri 1e-50 eşiğinin altında; **FLI'nin kendisi hesaplanmış bir indekstir** (BMI, bel, GGT, trigliserid) → aktiviteyi FLI'ye regresyon yapmak kısmen kurguyu kurguya regresyon yapmaktır (**VA-70**).

## §4 — ✅ H36 ve H01: atıflar gerçek ve entegre (iddia 768)

| Atıf | Defterde | Tur dosyalarında |
|---|---|---|
| Yang 2012 | 8 | **41** |
| Parton 2007 | 5 | 28 |
| Hebert 2014 | 6 | 28 |
| Klimentidis | 4 | 13 |

→ **Uydurma değil ve projeye çoktan işlenmiş.** Bu iki kalem, denetlenen diğerlerinden farklı olarak **gerçek bir temele** oturuyor. ⚠ İçerik denetimi (mekanizmanın iddia ettiği gibi kurulup kurulmadığı) **ayrıca yapılmalı** → **VA-71**.

## §5 — VA-63'ün bilançosu

| Kalem | Raporun derecesi | **Denetim hükmü** |
|---|---|---|
| **H23** Aktivite yoğunluk eşiği | ⭐⭐⭐⭐ STRONG | ✅ **sayılar 4/4 doğru**; çerçeve daraltıldı (767) |
| **H36** Hipotalamik çift kilit | ⭐⭐⭐⭐⭐ STRONG | ✅ atıflar gerçek ve entegre; içerik denetimi bekliyor (VA-71) |
| **H01** UPF / gıda matrisi | ⭐⭐⭐⭐ STRONG | ✅ atıflar gerçek ve entegre; içerik denetimi bekliyor (VA-71) |
| **H30** Emülgatör / katkılar | ⭐⭐⭐⭐ STRONG | ⛔ lif kolu **Z1 + Z4 başarısız** (765) · emülgatör kolu **seçici bildirim, ana sonuç anlamsız** (766) |
| **H31** Üç eksenli mimari | ⭐⭐⭐⭐ STRONG | ⚪ **denetlenmedi** — nicel sayı taşımıyor, mimari iddia |

## §6 — ★★★★ Desen üçüncü kez aynı (iddia 768)

| Tur | Kusur |
|---|---|
| **T184** | *"Status: INTERNAL ANALYSIS COMPLETE"* — ~20 iddia denetlenmemişken (757e) |
| **T185** | Betiklerin **kendi çekinceleri** silinmiş (*"VERİ AÇIĞI ÖNEMLİ"*, *"DOLAYLI proxy"*) (762/764) |
| **T186** | **Null sonuç** (r=0.46 p=0.36), **Z1 bölümü** ve **Z4 eşiği** atlanmış (765/766) |

★★★ **Altındaki iş sıklıkla dürüst ve bazen iyi. Rapor onu seçerek güçlendiriyor.**

Üç turda da betikler/analizler kendi sınırlarını **açıkça yazmış**:
- `s19_1b_organ`: *"Gerçek seküler organ kütlesi trendleri İÇİN DOĞRU VERİ YOK … VERİ AÇIĞI ÖNEMLİ"*
- `s19_1_mito`: *"Bu DOLAYLI proxy tahminidir … seküler trend verisi YOK"*
- `va39`: *"Open Food Facts: ürün sayısı ≠ tüketim miktarı"* + *"Kesitsel — ters nedensellik mümkün"*
- `va39` Z1 bölümü: lif **artmış** (ve rapor bunu atlamış)

→ **Bu bir bilgi kusuru değil, bir özetleme kusurudur** — ve §A.4 açısından en tehlikeli olanıdır, çünkü okuyucu yalnız özeti görür.

★ **Rapor tamamen atılmamalı:** H23 temiz, H36/H01 temelli, betikler sıklıkla örnek niteliğinde çekince taşıyor. Ama statüsü **denetlenmemiş taslak** olarak kalmalı.

## §7 — Açık borçlar

| Kod | İçerik |
|---|---|
| ~~VA-63~~ | ✅ **bu turda kapandı** |
| ~~VA-69~~ | ✅ **bu turda kapandı** (mutlak lif de artmış) |
| **VA-70** | FLI hesaplanmış bir indeks — aktivite→FLI regresyonu kısmen kurgu-üstüne-kurgu mu? |
| **VA-71** | H36, H01 ve H31'in **içerik** denetimi (atıflar gerçek, ama mekanizma iddia edildiği gibi mi kurulu?) |
| **VA-66** | Doğru RECS/BRFSS verisiyle AC-obezite analizinin yeniden yapılması (T185) |
| **VA-67** | `va17d_fdc_niasin_kaynak.py`'nin 4 gömülü yüzdesi |
| **VA-68** | Speakman 2023 TEE serisi — BEE düşüşünün bağımsız dayanağı |
| **VA-64** | `s19_1b_organ` print *"Kas +0.085"* vs CSV **0.0325** (~2.6×) |
| **VA-61** | Defterdeki önceden kırık bağlantı |

## §8 — Kalan denetim yükü

**Dördüncü ajandan:** 22 tur dosyası · 89.3 KB README · 13 `va17d_*`/`va55_*` CSV · **H31/H36/H01 içerik denetimi (VA-71)**.
**Üçüncü ajandan:** ~20 iddia (677, 678, 680-682, 685, 687-688, 691-696, 698-701, 704, 713, 715-718, 724-726, 728, 730).

**Öncelik: VA-71.** H36 raporun **tek ⭐⭐⭐⭐⭐** kalemi ve projenin merkezî mekanizma iddiasına (palmitat × ME kapısı × UCP2/mTORC1 × Kir6.2/SUR1) doğrudan dokunuyor. Atıfları gerçek olduğu için **içerik denetimi artık asıl soru.**
