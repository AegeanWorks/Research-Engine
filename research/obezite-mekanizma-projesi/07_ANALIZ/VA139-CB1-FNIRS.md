# VA139 — 2. düşük-derece turu: CB1 ve fNIRS; matris v75

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; özyinelemeli denetim sürüyor.

## 1. Hedefler

VA138'den sonra en seyrek düğümler `mek:fNIRS` (2), `mek:CB1` (3), `mek:SREBP-1c` (3), `mek:ACC` (3) idi. Bu tur CB1 ve fNIRS'i hedefledi; **5 kayıt** doğrulandı.

## 2. Ana bulgular

| PMID | Tür | Bulgular |
|---|---|---|
| **40141063** | SİÇAN | Yüksek-yağ **yüksek-fruktoz** diyeti beyninde yem alımı, endokannabinoid sistem ve insulin yolu düzenlemelerini bozuyor; CB1 antagonisti + GLP-1 ile düzeltme |
| **42545988** | **İNSAN** | fNIRS ile medial/frontopolar prefrontal aktivite yemek tercihi ve tüketim sıklığıyla ilişkili |
| 41096816 | Derleme | ECS aşırı aktivasyonu → aşırı yeme, obezite; CB1/CB2 |
| 36926037 | Sıçan | Anne yüksek-yağ diyeti süt endokannabinoidlerini ve yavrularda yem tercihini değiştiriyor |
| 37447336 | İnsan derlemesi | Yeme davranışının fonksiyonel nörogörüntülemesi |

`mek:CB1` derecesi **3 → 6**, `mek:fNIRS` **2 → 4** çıktı. En değerli köprü: CB1 artık doğrudan **yüksek-fruktoz diyetinin merkezi etkilerine** bağlı (40141063); fNIRS ise **insan yemek-tercihi** ölçümüne bağlı (42545988).

⚠ 40141063 ve 36926037 sıçan; `ANIMAL_MECHANISM`. İnsan kanıtı yalnızca fNIRS çalışması ve derleme.

## 3. Graf ve matris v75

| Ölçü | VA138 | VA139 |
|---|---|---|
| Kenar | 701 | **713** (+12) |
| Düğüm | 361 | **366** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 31928.8 > hipotalamus 13610.0 > leptin 13043.0 > **iştah 9861.7** ≈ POMC-AgRP 9840.5 > iddia2263 6494.7. İştah düğümü POMC-AgRP'yi geçmek üzere.

## 4. Dürüst kısıt

- 3/5 kayıt derleme veya hayvan; bir insan birincil çalışma (fNIRS).
- CB1–fruktoz köprüsü sıçan yüksek-yağ+yüksek-fruktoz modelinden; saf fruktoz değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Özyinelemeli denetim ikinci kez çalıştı: bir önceki turun en seyrek düğümlerinden ikisi hedeflendi ve bağlantıları arttı. Yöntem sabit bir kaynak listesine bağlı değil; grafiğin kendi yoğunluğu bir sonraki soruyu belirliyor. Bu, VA44'ten beri tek bir atıf listesiyle beslenen analizin aşamalı olarak **kendi kapsamını genişlettiği** bir döngüye dönüştüğünü gösteriyor.

## 6. VA44 → VA139 zinciri

VA44–VA138 → **VA139: CB1 ve fNIRS düşük-derece hedefleri bağlandı; 713 kenar/366 düğüm; matris v75**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va139_cb1_fnirs.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
