# VA125 — Yeni kaynak: CNS fruktoz metabolizması; mikroglia/astrosit/hipokampus; matris v61

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; hücre tipi düğümleri doğrulanmış özetlerden kuruldu.

## 1. Yeni kaynak hattı

Atıf katmanı tükendikten sonra yeni bir EPMC konu taraması açıldı: `fructose AND (ketohexokinase/ChREBP/SREBP) AND brain` + `OPEN_ACCESS:Y`. Dört sorgudan **8 yeni kayıt** core abstract ile doğrulandı.

## 2. Haritadaki üçüncü büyük kavram boşluğu

VA114–VA123 boyunca metabolik kavram düğümleri eklendi, ama grafikte **mikroglia, astrosit veya hipokampus düğümü hiç yoktu** — oysa CNS fruktoz literatürünün tamamı bu hücre tipleri üzerinden geçiyor. Üç düğüm doğrulandı:

| Düğüm | Dayanak |
|---|---|
| `mek:mikroglia` | 42519336 (GLUT5 mikroglia belirteci), 41843684 (GLUT5 silinmesi glioblastom büyümesini engelliyor — fare), 40089786 (AD'de mikroglia fruktoz metabolizması), 42429375 (nöron/mikroglia fruktoz alımı) |
| `mek:astrosit` | 42658300 (primer sıçan astrositleri fruktoz tüketiyor, KM 2.8 mM), 42589311 (fare NSC'lerde fruktoz → astrosit oranı artışı) |
| `mek:hipokampus` | 42429375 (hipokampal nöronlarda sodyum-duyarlı fruktoz alımı), 43043510 (AD'de hipokampus), 42589311, 40089786 |

Bu, "fruktoz merkezî sinir sisteminde nasıl metabolize ediliyor?" sorusunu haritaya ilk kez somut düğümlerle sokuyor. `mek:GLUT5` (VA123) ile `mek:mikroglia`, `mek:inflamasyon` ile yine mikroglia arasında köprüler kuruldu.

## 3. Kısıtlar

- 41843684, 42658300, 42589311 **hayvan/hücre kültürü**; `ANIMAL_MECHANISM`.
- 40089786, 40297675, 43043510 derleme; `REVIEW_LINK`.
- İnsan 4/4 protokol listesi değişmedi; bu tur mekanizma haritasını genişletti.
- §A.4 korundu; K12e korundu; ledger'a yazılmadı.

## 4. Graf ve matris v61

| Ölçü | VA124 | VA125 |
|---|---|---|
| Kenar | 518 | **539** (+21) |
| Düğüm | 294 | **305** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 25375.9 > hipotalamus 9268.7 > leptin 9123.5 > POMC-AgRP 7820.3 > iştah 5476.5 > iddia2263 5455.8. Hipotalamus leptonun 145 puan önünde — yine eklenecek kenarlara duyarlı bir fark.

## 5. AIKit iç-işleyiş bulgusu

VA114'te poliyol, VA121'de ChREBP, VA122'de KHK, VA123'te SREBP/ACC/DNL/G6PC ve şimdi VA125'te mikroglia/astrosit/hipokampus: **her yeni kaynak hattı, önceki haritanın kör bir noktasını ortaya çıkardı.** Tek bir kaynaktan (atıf listesi) beslenen bir analysis, kendi kavram envanterini hiçbir zaman sorgulamaz; kavram envanteri olmasaydı bu hücre tipleri de "zaten çalışılmış" sanılacaktı.

## 6. VA44 → VA125 zinciri

VA44–VA124 → **VA125: CNS fruktoz metabolizması katmanı eklendi — mikroglia, astrosit, hipokampus düğümleri; 8 doğrulama, 21 kenar; 539 kenar/305 düğüm; matris v61**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va125_cns_metabolizma.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
