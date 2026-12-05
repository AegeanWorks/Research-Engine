# VA59 — Üçlü arandı, bulunamadı; parçalar haritaya bağlandı

**Tarih:** 2026-11-22
**Soru:** İnsan fruktoz+hipotalamus+leptin/iştah üçlüsünü (T578/T588) ölçen bir birincil çalışma var mı?
**Kural:** Ledger'a yazmaz; hiçbir ölçüm uydurulmaz.

## 1. Yeni birincil arama — 12 sorgu, 0 üçlü

T578/T588'de kullanılmamış açılardan 12 Europe PMC sorgusu çalıştırıldı:

| Sorgu (kısaltılmış) | Hit | Sonuç |
|---|---|---|
| fructose AND "blood-brain barrier" AND human AND (leptin OR appetite) | 1315 | derlemeler |
| fructose AND sorbitol AND "cerebrospinal fluid" AND human | 346 | derleme/AD |
| "fructose infusion" AND leptin AND human AND (appetite OR satiety) | 18 | derlemeler |
| fructose AND PET AND hypothalamus AND human | 283 | derlemeler |
| fructose AND leptin AND fMRI AND human | 130 | derlemeler |
| fructose AND MRS AND hypothalamus AND human | 220 | derlemeler |
| fructose AND "arcuate nucleus" AND human AND leptin | 495 | derlemeler |
| fructose AND insulin AND leptin AND "food intake" AND human AND randomized | 1081 | derlemeler |
| "high fructose" AND "brain-derived" AND leptin AND human | 168 | derlemeler |
| fructose AND glucokinase AND human AND (leptin OR hypothalamic) | 836 | derlemeler |
| TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(human OR patients) | 10 | **hepsi hayvan/derleme** |
| fructose AND "ventromedial hypothalamus" AND human | 207 | derlemeler |

En yakın adaylar kontrol edildi: **41760319** (fare HFCS, leptin var ama CNS/iştah yok), **40422864** (sempatik sinir derlemesi), **32524664** (hipotalamus+fruktoz derlemesi, leptin/iştah ölçülmedi), **43041909** (leptin gen terapisi, fare). **Hiçbiri üçlüyü ölçmüyor.** T578/T588 open kalıyor — bu, yeni bir olumsuz kanıt değil, önceki null'un bağımsız tekrarı.

## 2. Üçlünün parçaları ayrı ayrı ölçülmüş — 4 insan iddiası

| İddia | Ölçülen parça | PMID |
|---|---|---|
| 2257 | **CNS fruktozu** (¹H-MRS, 8 kişi; beyin içi fruktoz beyin glukozuyla ilişkili) | 28239653 |
| 2258 | **BOS fruktoz + sorbitol** (25 gebe; plazmanın ~20× / ~9×) | 26035307 |
| 2254 | **İştah VAS + GIP/laktat** (7 erkek, akut; iştah farkı YOK) | 28216550 |
| 2253 | **GLP-1 / insulin** (37 ergen; obezlerde yüksek) | 30938760 |

Üç bileşenin **hepsi insanda ölçülmüş ama ayrı çalışmalarda, ayrı öznelerde, ayrı protokollerde**. K12g gereği birleştirilemezler — iddia 2263 bunu zaten kayıt altına almıştı.

## 3. Haritaya bağlama — `PARTIAL_MEASUREMENT` kenar türü

4 parça, `PARTIAL_MEASUREMENT` (kesikli mavi) kenarıyla **iddia 2263**'e (boşluk kaydının kendisine) bağlandı. Bu kenar türü "ölçüm var" demez; "üçlünün bir bileşeni ölçüldü, diğerleri ayrı çalışmalarda" der.

Genişletilmiş harita: **22 düğüm, 22 kenar** (11 EVIDENCE_LINK + 7 MEASUREMENT_ABSENT + 4 PARTIAL_MEASUREMENT), 1 bileşen.

Betweenness yeniden hesaplandı:

| Sıra | Düğüm | Betweenness |
|---|---|---|
| **1** | **iddia:2263** | **141** |
| 2 | mek:leptin | 134 |
| 3 | iddia:152 | 110 |
| 4 | mek:POMC-AgRP | 57 |
| 5 | mek:hipotalamus | 39 |

**Asıl bulgu:** parçalar eklendiğinde **boşluk kaydı (iddia 2263) grafın 1. merkezine yükseldi** (VA58'de 3., 84 → 141). Yani elimizde üçlünün bileşenleri var; onları bir araya getirememek, veri setinin en merkezi olgusu haline geldi.

## 4. Dürüst yorum

- 12 yeni sorgu T578/T588'deki null'u bağımsız olarak tekrarladı; **yeni bir EVIDENCE_LINK eklenmedi**.
- 4 `PARTIAL_MEASUREMENT` kenarı gerçek ölçümlere dayanıyor ama **tek bileşen** için; birleştirilmiş triad kanıtı değil.
- İnsan CNS+leptin+iştah köprüsü (T578/T588) **açık kalmaya devam ediyor**.
- K12e/K12g: ayrı çalışmaların birleştirilmesi yasak. §A.4 korundu.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va59_parsal_olcumler.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir. (12 sorgunun ham sonuçları bu turun oturum kaydındadır; jenerator haritayı yeniden kurar.)
