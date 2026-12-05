# VA229 — NG2-glia kaynakça çeşitlendi (3. tur); matris v165

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; NG2-glia hem bariyeri bozuyor hem nöronu koruyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:NG2_glia` en düşük dereceli (19) düğümlerden biriydi. EPMC tek kayıt HTTPS GET (timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **39043444** | Fare db/db T2DM | NG2-glia **MMP-9** salgılayarak kan–beyin bariyerini bozuyor → BBB düğümüne köprü |
| **42773558** | Fare klon takibi | Progenitör **zamanlaması** (E12/E14/E16/P0) NG2-glia kaderini belirliyor |
| **38802591** | Fare prion | NG2-glia mikroglial PGE2'yi baskılayarak **nörokoruyucu**; kaybı hastalığı ağırlaştırıyor |

Sonuç: farklı kaynak sayısı **17 → 20**; 6 kenar eklendi.

## 2. İki köprü, iki yön

39043444, NG2-glia'nın diyabetik bariyer bozulmasında doğrudan rol oynadığını gösteriyor — MMP-9 salgısı tight junction'ları bozuyor. Bu, aynı kayıttan iki düğüme kenar yazdı: NG2-glia ve **BBB** (yerel hedef, küresel etki).

38802591 ise tam ters yönde: NG2-glia'nın **koruyucu** olduğunu, yokluğunun nörodejenerasyonu hızlandırdığını gösteriyor. `PARTIAL_MEASUREMENT` olarak kaydedildi — "glia zararlı" cümlesi tek başına yanlış. BB'deki (VA221) koruyucu/TH17 dengesi ve mikroglia'daki (VA220) NF-κB aktivasyonundan sonra koruyucu yön üçüncü kez görülüyor.

## 3. Gelişimsel zaman

42773558, NG2-glia'nın kimliğinin **progenitör doğum zamanına** bağlı olduğunu gösteriyor → `TEMPORAL_CONTEXT`. Daha önceki turlarda zaman boyutu diyet süresi (4/12/36 hafta) veya akut/kronik olarak karşımıza çıkmıştı; burada **gelişimsel zaman**.

## 4. Dürüst kısıt

- Üçü de fare; insansal NG2-glia verisi yok.
- 38802591 prion modeli; obezite/fruktoz değil — kapsam notu kaydedildi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v165

| Ölçü | VA228 | VA229 |
|---|---|---|
| Kenar | 1207 | **1213** (+6) |
| Düğüm | 666 | **669** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 103686.2 > iştah 46358.5 > hipotalamus 39240.1 > leptin 28378.8 > POMC-AgRP 19064.5 > inflamasyon 17005.4.

## 6. AIKit iç-işleyiş bulgusu

63 uygulamanın ardından rule 7, **koruyucu yönü** düzenli olarak kaydediyor. NG2-glia düğümü artık bariyeri bozan MMP-9'u ve nöronu koruyan PGE2 baskısını birlikte taşıyor. Graf, aynı hücre tipinin iki zıt rolünü ayrı tip etiketleriyle saklıyor; tek bir "NG2-glia kötü/iyi" cümlesi mümkün değil.

## 7. VA44 → VA229 zinciri

VA44–VA228 → **VA229: NG2-glia 17→20 kaynağa çıkarıldı (diyabetik MMP-9 BBB köprüsü, gelişimsel progenitor zamanı, mikroglial PGE2 nörokoruma); 1213 kenar/669 düğüm; matris v165**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va229_ng2_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
