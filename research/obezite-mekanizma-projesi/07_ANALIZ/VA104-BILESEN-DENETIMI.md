# VA104 — Bileşen denetimi (VA105 tarafından düzeltilmiş hâliyle okunmalı)

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz.

## 1. Bu turun ürünü

İlk bileşen-tamamlık denetimi: her PMID düğümü için F (fruktoz), C (CNS), L (leptin), A (iştah) bileşenleri sayıldı. Sonuç: 23 çalışma ≥2 bileşenli, 4/4 = 1, 3/4 = 7.

## 2. ⚠ Kusur ve düzeltme

Denetimde **"A" bileşeni `iddia:2091` iddia düğümüyle proxy'lenmişti** — bu, iştah ölçümü olan çalışmaları yanlışlıkla 3/4 sayıyordu. Ayrıca grafikte hiç iştah/davranış düğümü bulunmadığı ortaya çıktı.

Bu kusur **VA105'te düzeltildi**: gerçek `mek:istah_davranis` düğümü 12 doğrulanmış çalışmadan kuruldu ve denetim yeniden yapıldı. Sonuç değişti: **4/4 = 4 (2 insan), 3/4 = 8**.

Bu, kendi analiz aracımızın bir iç-işleyiş bulgusudur: bir bileşeni iddia düğümüyle proxy'lemek, gerçek ölçümü gizler. Bu yüzden VA104 çıktıları **yalnızca VA105 ile birlikte** okunmalıdır.

## 3. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va104_bilesen_denetimi.py
python 07_ANALIZ/betik/va105_istah_dugumu.py
```

Ledger'a yazmaz; her ikisi deterministiktir.
