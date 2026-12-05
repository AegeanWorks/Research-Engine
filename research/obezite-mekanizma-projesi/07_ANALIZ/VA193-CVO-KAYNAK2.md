# VA193 — CVO yeniden kaynakça çeşitlendi; matris v129

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı ilacın iki farklı devresi, tek bir "iştah baskılama" değil.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CVO` hâlâ 11 kaynaklıydı. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41638399** | **İnsan + fare** | CVO'lerde GCGR/GLP1R ekspresyonu; işaretli survodutide **doğrudan CVO'lere erişiyor**, BBB'yi yaygın geçmeden |
| **42742987** | Fare | NTS/AP GLP1R nöronları; NTS nöronları **normal yeme kısıtlamasına** katkıda ama **ilaç kaynaklı kilo kaybını aracılamıyor** |
| **40904345** | Fare | Median eminence ve area postrema fenestre damarları MSG'ye **farklı** yeniden modelleme gösteriyor |

Sonuç: farklı kaynak sayısı **11 → 14**; 4 kenar eklendi.

## 2. Devre ayrışması

42742987 bu turun en önemli bulgusu: aynı reseptör (GLP1R) farklı beyin sapı bölgelerinde **farklı işlev** görüyor. NTS nöronları normal tokluk sinyalini taşıyor ama ilaçla kilo kaybını sağlayan devre değil; AP devresi ayrışıyor. Bu yüzden kayıt hem `ANIMAL_MECHANISM` hem `PARTIAL_MEASUREMENT` ile eklendi — "GLP-1 iştahı baskılar" ifadesi bu veriyle fazla basitleşiyor.

Bu, VA190'daki AMPK akut/kronik ayrımının bir başka örneği: **aynı molekül, farklı devre/zamanda farklı sonuç**. Graf bunu ayrı kenar tipleriyle tutuyor.

## 3. Dürüst kısıt

- 41638399 ilaç mekanizması; §A.4 uyarınca tedavi önerisi değil.
- 42742987 ve 40904345 fare modelleri; fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v129

| Ölçü | VA192 | VA193 |
|---|---|---|
| Kenar | 1056 | **1060** (+4) |
| Düğüm | 558 | **561** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 73555.9 > iştah 34779.6 > hipotalamus 28101.3 > leptin 22332.2 > POMC-AgRP 15907.7 > inflamasyon 12754.5.

## 5. AIKit iç-işleyiş bulgusu

Kaynak yoğunluğu kuralı, bir düğümün **içdifferentiation** düzeyini de ortaya çıkarabilir: CVO artık tek bir "kan–beyin penceresi" değil, farklı bölgeleri (ME, AP, SFO, OVLT) farklı moleküller ve devreler taşıyan bir yapı. 14 kaynak, düğümün heterojenliğini de yansıtıyor. Tek bir ortalama iddia ("CVO X yapar") yerine, kayıt düzeyinde ayrım gerekiyor.

## 6. VA44 → VA193 zinciri

VA44–VA192 → **VA193: CVO 11→14 kaynağa çıkarıldı (insan CVO ilaç erişimi, NTS/AP devre ayrışması, damar yeniden modelleme); 1060 kenar/561 düğüm; matris v129**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va193_cvo_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
