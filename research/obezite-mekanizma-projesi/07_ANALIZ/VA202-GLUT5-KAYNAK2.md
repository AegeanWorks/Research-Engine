# VA202 — GLUT5 kaynakça çeşitlendi (2. tur); matris v138

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; GLUT5 varyantları malabsorpsiyonu açıklamıyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:GLUT5` 13 kaynaklı en düşük gruptaydı. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41394425** | **İnsan organoid** | Obez hiperabsorptif organoidlerde CUBN, GIP, SLC5A11 ve **SLC2A5 (GLUT5)** ekspresyonu hiperabsorpsiyonla yüksek korelasyon |
| **35387598** | **İnsan, n=494** | **SLC2A5/GLUT5 varyantları kazanılmış fruktoz malabsorpsiyonuna katkı etmiyor** (35 hastada seq) |
| **40765040** | Fare | Gebelikte Slc2a5 ekspresyonu **bağırsak bölgesi + gestasyon günü** (6.5/12.5/17.5) bağımlı |

Sonuç: farklı kaynak sayısı **13 → 16**; 4 kenar eklendi.

## 2. Destek ve sınır aynı turda

41394425, insan organoidlerinde GLUT5'i hiperabsorpsiyonla ilişkilendiriyor; 35387598 ise genetik varyantların malabsorpsiyonu açıklamadığını gösteriyor. Biri düğüme destek (`EVIDENCE_LINK`), diğeri sınır (`PARTIAL_MEASUREMENT`) olarak eklendi. Birlikte okununca: GLUT5 ifadesi hiperabsorpsiyonda yüksek olabilir ama **kalıtsal GLUT5 varyasyonu tek başına açıklayıcı değil** — ifade düzenlemesi ile genetik varyant farklı şeyler.

Bu ayrım, serinin tekrar eden teması: "var" ile "neden" arasındaki uçurum. Graf, iki kaydı ayrı kenar tipleriyle tutuyor.

## 3. Dürüst kısıt

- 41394425 organoid; korelasyonel, nedensel değil.
- 35387598 494 hastadan 35'i malabsorptif; negatif genetik bulgu.
- 40765040 hayvan, gebelik bağlamı; fruktoz yüklemesi değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v138

| Ölçü | VA201 | VA202 |
|---|---|---|
| Kenar | 1093 | **1097** (+4) |
| Düğüm | 585 | **588** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 81427.5 > iştah 36290.7 > hipotalamus 31137.7 > leptin 23678.5 > POMC-AgRP 16712.9 > inflamasyon 13871.8.

## 5. AIKit iç-işleyiş bulgusu

35 uygulamanın ardından rule 7, bir düğümde aynı turda hem destek hem karşı kanıt üretebiliyor. Bu iyi bir şey: kaynak sayısını artırmak, iddiayı tek yönlü güçlendirmek değil, **iddianın sınırlarını da çizmek** anlamına geliyor. Önemli olan, her iki kenarın da doğru tipte kaydedilmesi — destek `EVIDENCE_LINK`, sınır `PARTIAL_MEASUREMENT`.

## 6. VA44 → VA202 zinciri

VA44–VA201 → **VA202: GLUT5 13→16 kaynağa çıkarıldı (insan organoid SLC2A5, insan genetik olumsuz sonucu, gestasyon zamanlaması); 1097 kenar/588 düğüm; matris v138**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va202_glut5_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
