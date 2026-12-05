# VA113 — Görüntüleme terimli aramalar: 0 insan fruktoz+leptin+beyin protokolü; matris v49

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; negatif sonuç, yokluğun kanıtı olarak abartılmaz.

## 1. CNS kolunu doğrudan test

VA112'de "hipotalamus" terimi aranmıştı. VA113'te bu koşul kaldırılıp yerine görüntüleme terimleri konuldu — böylece hipotalamus kelimesi geçmeyen ama başka bir beyin ölçümü içeren çalışmalar da yakalanabilirdi:

| AND-araması | Sonuç |
|---|---|
| fructose + leptin + **fMRI** | **2** |
| fructose + leptin + **neuroimaging** | **0** |
| fructose + leptin + **cerebral blood flow** | **1** |
| fructose + leptin + **brain imaging** | **2** |

Benzersiz eser: **3**. İkisi zaten bilinen derlemeler; tek yeni eser **PMID 33535094**.

## 2. Tek yeni aday ve yakın-kaçma kararı

PMID 33535094 ("Low-Calorie Sweeteners with Carbohydrate Do Not Impair Insulin Sensitivity in Humans: Re-analysis…") Europe PMC core abstract ile doğrulandı: **Dalenberg ve arkadaşlarının çalışmasının sukraloz + karbonhidrat yeniden-analizi**; birincil fruktoz, leptin veya beyin ölçümü yok. Dolayısıyla bu bir `NEAR_MISS_PROTOCOL` — terimler özette geçiyor ama dört bileşen ölçülmemiş. Grafe 2 kenarla (`mek:leptin`, `mek:fruktoz`) bu şekilde eklendi.

Diğer yeni düğüm (PMID 32002264, zebrafish yöntem derlemesi) mekanizmayla ilgisiz olduğu için bağlanmadı.

**Sonuç:** dört aramanın hiçbiri insan fruktoz + leptin + beyin görüntüleme **birincil** protokolü döndürmedi. VA110 boşluğu artık üç bağımsız yolla doğrulandı: atıf taraması (VA111), konu AND-araması (VA112) ve görüntüleme AND-araması (VA113).

## 3. Dürüst kısıt

- OpenAlex başlık+özet indeksine bağımlı; tam metinde geçen ama özette geçmeyen bir çalışma kaçmış olabilir.
- "0 sonuç" = bu sorgularla bulunamadı; kesin yokluk kanıtı değil.
- `NEAR_MISS_PROTOCOL` pozitif bulgu değil, yakınlık kaydı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v49

| Ölçü | VA112 | VA113 |
|---|---|---|
| Kenar | 358 | **360** (+2) |
| Düğüm | 216 | **217** |

Betweenness: fruktoz 10095.7 > leptin 6241.4 > hipotalamus 5788.7 > POMC-AgRP 5477.9 > iddia2263 3745.8 > üçlü çalışma 2371.5. Sıralama korundu.

## 5. VA44 → VA113 zinciri

VA44–VA112 → **VA113: görüntüleme terimli 4 AND-araması 0 insan fruktoz+leptin+beyin protokolü verdi; tek yeni aday sukraloz yeniden-analizi `NEAR_MISS_PROTOCOL` olarak kaydedildi; 360 kenar/217 düğüm; matris v49**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va113_imaging_arama.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir (ham JSON girdi olarak saklanır).
