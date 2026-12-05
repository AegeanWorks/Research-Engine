# VA71 — C52–C83 küçük kuyruk bağlandı; matris v8

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Bu tur

90 topluluğun C52–C83 arasındaki **32 küçük kuyruk** topluluğu (boyut 5→3) karakterize edilip `COMMUNITY_LINK` ile bağlandı. Öne çıkanlar:

- **kan-hipotalamus bariyeri/glukoz kapısı** (C52), **tanisit laktat→HCAR1→POMC** (C55), **POMC TSC1 hiperfaji** (C58)
- **insan BOS/serum leptini oranı** (Rodrigues 2002, C73) ve **PPARα fibrat+BOS leptini** (C64) — VA44'ün boşluğuna en yakın iki kayıt
- **GLP-1 fruktoz-özgüllüğü insan testi yok** (C60), **endokanabinoid enzimleri** (C61), **spexin/GALR2** (C62)
- son tur katmanları: **FXR (C66), NR4A1 (C67/C77)**, glikojen/PPP (C78), TRP/visfatin (C79), LXR/DAG-PKC (C82)

Böylece 90 topluluğun **83'ü** haritada temsil ediliyor (kalan 7'si tek düğümlü/önemsiz kuyruk).

## 2. Nihai konsolide graf

| Ölçü | Önce (VA70) | Sonra (VA71) |
|---|---|---|
| Topluluk | 51 | **83** |
| Düğüm | 87 | **119** |
| Kenar | 74 | **106** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

## 3. Betweenness (yeniden)

| Sıra | Düğüm | VA70 → VA71 |
|---|---|---|
| 1 | **mek:leptin** | 1035 → **2393** |
| 2 | iddia:152 | 887 → 2007 |
| 3 | iddia:2263 | 846 → 1949 |
| 4 | mek:POMC-AgRP | 756 → 1855 |
| 5 | mek:fruktoz | 265 → **1292** |

Leptin liderliği 189 → **444**'e çıktı; **fruktoz düğümü 265 → 1292 ile en büyük ikinci sıçramayı yaptı** — küçük kuyruktaki fruktoz-kanal boşlukları (C60, C62, C78–C82) fruktoz mekanizmasını merkeze taşıdı. Merkezîlik sırası artık **leptin > iştah-aracı > üçlü kaydı > POMC-AgRP > fruktoz**.

## 4. Dürüst kısıt

- 32 topluluk örnek iddialarla etiketlendi; tam metin okuma yok.
- Kalan 7 tek düğümlü topluluk bilinçli olarak bağlanmadı (analitik değeri yok).
- K12e/K12g korundu; §A.4 korundu; üçlü kanıt VA69'dan (aynı çalışma) geliyor, birleştirme yok.

## 5. VA44 → VA71 zinciri

VA44–VA70 → **VA71: 83/90 topluluk bağlı, 119 düğüm/106 kenar, matris v8 üçlü hücresi dolu, leptin 2393 ile 1. merkez, fruktoz en hızlı yükselen düğüm**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va71_kucuk_kuyruk.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
