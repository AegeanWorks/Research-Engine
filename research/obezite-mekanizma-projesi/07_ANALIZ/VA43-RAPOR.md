# VA-43: Selenyum × Tiroid Oranı × Adipozite (iddia 199'un insan kolu)

**Durum:** ✅ Tamamlandı · **Tarih:** 2026-10-07
**Betik:** [`va43_selenyum_tiroid.py`](betik/va43_selenyum_tiroid.py) · **Çıktı:** [`cikti/va43_selenyum_tiroid.csv`](cikti/va43_selenyum_tiroid.csv)
**Veri:** NHANES 2011-2012 (THYROD_G × CUSEZN_G × PBCD_G), **n=1.410** birincil modelde

> **★ ÖN-KAYITLI ÖNGÖRÜ: NULL.** [ne-duzeltilebilir-haritasi.md §3](../02_LITERATUR/ne-duzeltilebilir-haritasi.md)'te
> **veri görülmeden** yazıldı (2026-10-07). **Sonuç: öngörü DOĞRULANDI.**

---

## 1. Neden bu analiz

İddia 199: deiodinazların üçü de selenosistein enzimi → **selenyum ortak kofaktör, seçici kol değil.**
İnsan kanıtı **tek bir çalışmadan** geliyordu: **KiSel-10** (n=414, selenyum mayası 200 µg/gün + CoQ10,
48 ay) → fT3 ↑, fT4 ↓, TSH artışı köreltilmiş, **ama rT3 da ↑** (= D3 de arttı).

⚠ O çalışmanın iki zayıflığı: **selenyum-DÜŞÜK** İsveç yaşlı popülasyonu, ve **CoQ10 ile birlikte**
verildiği için kollar ayrışmıyor.

**Soru:** selenyum-**YETERLİ** bir popülasyonda selenyum, FT3/FT4 oranını hiç oynatıyor mu?

## 2. Yöntem notu — iki metodolojik kontrol ÖNCE yapıldı

| Kontrol | Sonuç |
|---|---|
| **Alt-örneklem uyumu** | ★ **THYROD_G (n=2.177), CUSEZN_G'nin (n=2.594) TAM ALT KÜMESİ**; ve **WTSA2YR ikisinde AYNI** (max\|fark\|=0.000000) → **aynı alt-örneklem, tek geçerli ağırlık.** İki ayrı alt-örneklemi birleştirme sorunu **YOK** |
| **Ağırlık seçimi** | **WTSA2YR** (alt-örneklem ağırlığı) kullanıldı — **W_MEC DEĞİL**, çünkü ikisi de assay alt-örneklemi |
| **Küme SE** | TABAKA/PSU kümeli robust ([DUZELTME-2026-10-03](DUZELTME-2026-10-03.md) kural 0) |
| **`KANONIK_SERI`** | **UYGULANMADI** — tek döngü (2011-2012); 2017-2018 / `P_` çift sayım riski yok. (VA-02c dersi: koşulsuz uygulamak n=0 verir) |

## 3. Popülasyon doğrulaması — öngörünün ÖN KOŞULU karşılandı

| Değişken | Ağırlıklı ortalama | n |
|---|---|---|
| **Serum selenyum** | **130.2 µg/L** | 1.474 |
| FT3 | 3.173 pg/mL | 1.430 |
| FT4 | 0.833 ng/dL | 1.433 |
| **FT3/FT4** | **3.908** | 1.430 |
| BMI | 28.77 | 1.454 |

> ★★ **Selenyum yeterlilik kontrolü: serum Se < 80 µg/L olan yalnızca n=1 (%0.07).**
> **Popülasyon neredeyse tamamen selenyum-YETERLİ** → öngörünün dayandığı koşul (*"etki
> eksiklik-özgül olmalı"*) **doğrulanmış bir ön koşul**, varsayım değil.

## 4. Sonuçlar

### Birincil (M1): NULL
| Model | n | β (Se z-skoru başına) | %95 GA | p |
|---|---|---|---|---|
| **FT3/FT4 ~ serum Se** (yaş+cinsiyet+BMI) | 1.410 | **+0.0251** | [−0.0170, +0.0671] | **0.24** |

### İkincil (M2)
| Sonlanım | β | p |
|---|---|---|
| FT3 | +0.0129 | 0.14 |
| FT4 | −0.0015 | 0.76 |
| log(TSH) | +0.0163 | 0.55 |
| **TT3/TT4** | **+0.2103** | **0.043 \*** |

### Sağlamlık
| Model | β | p |
|---|---|---|
| **M3 kan selenyumu** (bağımsız maruziyet, farklı kompartman) → FT3/FT4 | +0.0322 | 0.27 |
| M3 kan Se → FT3 | +0.0005 | 0.97 |
| M3 kan Se → log(TSH) | +0.0209 | 0.42 |
| **M4 + kreatinin** (VA-07 dersi) | +0.0237 | 0.26 |
| **M5 otoimmün belirteç negatif** (n=1.234) | +0.0266 | 0.24 |
| M6 BMI ~ Se | −0.2693 | 0.16 |
| M6 KİLO ~ Se | −0.6872 | 0.25 |
| M7 BMI<30 (n=896) | +0.0222 | 0.42 |
| M7 BMI≥30 (n=514) | +0.0270 | 0.61 |

## 5. ⚠ TEK NOMİNAL ANLAMLI SONUÇ (TT3/TT4, p=0.043) — ve neden deiodinaz kanıtı DEĞİL

İki bağımsız gerekçeyle bu sonuç **kaydedilir ama yorumlanmaz:**

1. **Çokluk düzeltmesini geçmiyor.** M2'de 4 ikincil sonlanım var (Bonferroni p<0.0125);
   betiğin tamamında **14 test** var (p<0.0036). **p=0.043 hiçbirini geçmiyor.**
2. ★★ **Ve asıl gerekçe mekanistik: SERBEST oran null (p=0.24) iken TOTAL oran hareket ediyorsa,
   bu BAĞLAYICI PROTEİN sinyalidir, deiodinaz sinyali değil.** Total T3 ve T4, TBG/albümin
   değişimlerine serbest hormonlardan **çok daha duyarlıdır**. Selenyum durumu genel
   protein/beslenme durumuyla birlikte hareket ettiğinden (selenoprotein P ana taşıyıcı),
   TT3/TT4'teki kayma **deiodinaz aktivitesinde hiçbir değişiklik olmadan** üretilebilir.
   **Parsimonik okuma: bağlayıcı protein, enzim değil.**

## 6. ⚠⚠ YAPISAL SINIR: BU ANALİZ D3 KOLUNU GÖREMEZ

**rT3 NHANES'te YOK** — resmi katalog taramasıyla **doğrulandı** (2026-10-07):
THYROD_E/F/G paneli TSH, T4, T3, FT4, FT3, Tg, TPOAb içeriyor, **ters T3 içermiyor.**

> **rT3, D3 aktivitesini doğrudan bildiren tek rutin belirteçtir.** İddia 199'un asıl dersi
> KiSel-10'da **rT3'ün DE arttığı** — yani selenyumun D2 ile birlikte D3'ü de beslediğiydi.
> **O ders bu veriyle test EDİLEMEZ.** Pozitif bir FT3/FT4 sonucu bile *"selenyum D2'yi
> seçici artırıyor"* demeye yetmezdi.

## 7. KARAR — iddia 199'un insan kolu DARALTILIYOR

> **Selenyum-YETERLİ bir popülasyonda (ABD, ortalama serum Se 130 µg/L, %0.07'si <80 µg/L),
> serum veya kan selenyumu serbest T3/T4 oranını ÖLÇÜLEBİLİR ŞEKİLDE OYNATMIYOR** —
> yaş, cinsiyet, BMI, kreatinin ayarında ve otoimmün belirteç negatif alt grupta da null
> (tüm p ≥ 0.14). **KiSel-10'un etkisi büyük olasılıkla EKSİKLİK-ÖZGÜLDÜR**, bu da selenyumun
> **yalnızca kıt olduğunda hız-kısıtlayıcı hâle gelen bir kofaktör** olduğu okumasıyla tutarlıdır.
>
> ★ **Ve selenyum bu veride bir adipozite belirteci de değil** (BMI p=0.16, kilo p=0.25).

**Kendi değerlendirmem, önceden yazdığım gibi: düşük getirili bir iş kalemiydi ve düşük getirili
çıktı.** Mekanizmayı ilerletmiyor; **bir kapıyı kapatıyor.** Ama öngörü **ön-kayıtlıydı ve
doğrulandı** — bu oturumda öngörülerimin çoğu yanlış çıktığı için bu kayda değer.
