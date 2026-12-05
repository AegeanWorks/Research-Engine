# VA119 — Tam metin kararı: TEK OTURUM 4/4 varlık, ama 12h leptin penceresi yok; matris v55

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; tam metin > özet > kayıt.

## 1. PMID 27207544 (PMC5384636) — tam metin

Europe PMC `fullTextXML` okundu. Dört bileşenin **aynı oturumda** ölçüldüğü doğrulandı:

| Bileşen | Tam metin kanıtı |
|---|---|
| Fruktoz | Glukoz ve fruktoz içecekleri; plazma fruktoz **GC-MS/MS** ile ölçüldü |
| CNS | 3T Trio'da baseline **perfüzyon (CBF) taraması**; hipotalamus + ventral striatum |
| Leptin | "`two baseline (−20 and 0 min) serum samples were obtained for insulin, glucose, **leptin**, and adiponectin`" — RIA ile; fasting leptin CBF ANCOVA'sında kovaryat |
| İştah | "`homeostatic appetite regions of the brain (hypothalamus)`"; **hunger ratings** + acyl-ghrelin analizlerde |

⚠ **Ama VA110'un katı kriteri karşılanmadı:** leptin yalnızca **fasting bazal** (−20 ve 0 dk); 12 saatlik postprandiyal zaman serisi yok. Yani:

- **VA105 bileşen-varlığı tanımına göre: 4/4** (yeni, tam metin doğrulamalı, tek oturumlu insan protokolü).
- **VA110 katı tanımına göre: 3/4** (≥12h leptin penceresi eksik).

Bu iki tanım arasındaki fark bilinçli olarak korundu; biri diğerinin yerine geçmedi.

## 2. ⚠ VA118 düzeltmesi: iki yayın aynı örneklem değil

PMID 25139883 (PMC4207200) tam metninde **fruktoz yok**, **perfüzyon/CBF yok**. Bu yayın 25 obez + 15 zayıf ergende food-image fMRI + leptin analizi; 27207544'ün hipotalamik CBF örneklemiyle **ayrı bir alt-örneklem**. VA118'deki "iki DERIVED yayın birlikte 4 bileşeni kapsıyor" yorumu bu turde düzeltiliyor: aynı NCT kaydına bağlı olsalar da tek oturumun kanıtı yalnızca 27207544'ten geliyor.

## 3. AIKit iç-işleyiş bulgusu

Özet düzeyinde 25139883 "leptin + brain reward" görünüp 27207544 "fructose + CBF" görünüyordu; iki ayrı kayıt gibi algılanıyordu. **Tam metin, aynı kayda bağlı yayınların farklı alt-örneklemlere işaret edebileceğini** gösterdi. Kayıt düzeyindeki bağlantı, örneklem düzeyinde bağlantı garanti etmiyor.

## 4. Graf ve matris v55

| Ölçü | VA118 | VA119 |
|---|---|---|
| Kenar | 467 | **474** (+7) |
| Düğüm | 276 | 276 |
| Bileşen | 1 | 1 (korundu) |

7 yeni kenar: 27207544'ten 5 mekanizma düğümüne + `iddia:2091`'e `FULLTEXT_VERIFIED`; 25139883'ten `iddia:2091`'e `NEAR_MISS_PROTOCOL`. Betweenness: fruktoz 19199.3 > leptin 8324.9 > hipotalamus 8090.4 > POMC-AgRP 7040.2 > iddia2263 4879.1 > iştah 4167.2.

## 5. Dürüst kısıt

- Tam metin doğrulaması **iki yayınla** sınırlı; diğer 6 kayıt yayın hâlâ özet düzeyinde.
- Hunger ratings/ghrelin, food-cue göreviyle aynı şey değil; iştah bileşeni dolaylı.
- §A.4 korundu; K12e korundu; ledger'a yazılmadı.

## 6. VA44 → VA119 zinciri

VA44–VA118 → **VA119: tam metin 27207544'ü TEK OTURUM 4-bileşen varlığı olarak doğruladı (≥12h leptin yok); 25139883 ayrı örneklem olarak düzeltildi; 474 kenar/276 düğüm; matris v55**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va119_fulltext_dogrulama.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
