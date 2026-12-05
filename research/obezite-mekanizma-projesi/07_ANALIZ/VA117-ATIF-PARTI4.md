# VA117 — Atıf katmanı tamamlandı: 14 doğrulama, 1'i bilinçli bağlanmadı; matris v53

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; doğrulama ≠ bağlantı.

## 1. Son doğrulama partisi

OpenAlex atıf katmanında PMID'li ve daha önce doğrulanmamış **21** eser kalmıştı. **14'ü** Europe PMC core abstract ile doğrulandı:

- **13'ü bağlandı** (18 kenar, 13 yeni düğüm).
- **1'i bağlanmadı:** PMID 35406040 ("Dysmetabolism and Neurodegeneration") — insulin/beyin sinyali derlemesi; haritada karşılığı olan bir mekanizma düğümü yok. Doğrulanmış olması, zorla kenar eklemek için gerekçe değil. Bu ayrımı kaydetmek için `VA117-dogrulanan.csv` içinde `connected=0` olarak işaretlendi.

## 2. Bağlanan bulguların dağılımı

| Tür | PMID'ler |
|---|---|
| Derleme (7) | 33923531, 31846028, 29501837, 28608806, 41914164, 31927758, 27001641 |
| Hayvan (4) | 33437204 (yüksek fruktoz + yüzme), 40360019 (estradiol → tatlı tercihi), 42446595 (anne diyeti → hipokampus), 39025460 (fruktoz → sirkadiyen/iltihap) |
| İnsan davranış (2) | 28389137 (şeker preload + atıştırma), 26184340 ("meyve şekeri" etiketi — `NEAR_MISS_PROTOCOL`, algı ölçüldü alım değil) |

31846028 ve 41914164 aynı zamanda `mek:bagirsak_beyin_ekseni`'ne bağlandı; 39025460 `mek:inflamasyon`'a bağlandı. 31927758 (190 fMRI çalışmasının meta-analizi) `mek:fMRI_food_cue`'yu destekliyor.

## 3. Atıf katmanı genel durumu

VA111'de 133 atıf eseri okundu; bugüne kadar **58'i** core abstract düzeyinde doğrulandı (17 + 11 + 13 + 14 + 14 kısmi partiler), bunların büyük kısmı grafe bağlandı. Kalan 75 eser ya PMID'siz, ya ilgisiz, ya da hâlâ doğrulanmadı. Bu, "yokluk" değil **kapsam sınırı** olarak kaydedildi.

## 4. Graf ve matris v53

| Ölçü | VA116 | VA117 |
|---|---|---|
| Kenar | 435 | **453** (+18) |
| Düğüm | 255 | **268** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 17437.5 > hipotalamus 7991.0 > leptin 7961.6 > POMC-AgRP 6832.1 > iddia2263 4760.9 > iştah 3973.4. Hipotalamus'un leptin üzerindeki 29 puanlık üstünlüğü korundu — ama bu fark, önceki turda olduğu gibi **arama kapsamına duyarlı bir topolojik ölçü**.

## 5. Dürüst kısıt

- Core abstract düzeyi; tam metin değil.
- `NEAR_MISS_PROTOCOL` pozitif bulgu değil.
- Doğrulanıp bağlanmayan 1 eser, grafiğin "her doğrulama bir kenar üretir" varsayımını kırma örneği olarak tutuldu.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA117 zinciri

VA44–VA116 → **VA117: atıf katmanının son partisi — 14 doğrulama, 13 bağlantı, 1 bilinçli bağlanmama; 453 kenar/268 düğüm; matris v53**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va117_citing_batch4.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (VA111 ham JSON'u girdi olarak saklanır).
