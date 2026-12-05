# VA169 — Hipotalamik gliosis kaynakça çeşitlendi; matris v105

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; keşifsel bulgu, kesin bulgu gibi sunulmaz.

## 1. Hedef

Yedinci kural ikinci kez uygulandı: `mek:hipotalamik_gliosis` (11 kenar, **6 farklı kaynak**). Dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42443271** | **İnsan, n=159 çocuk (4–7 yaş)** | BMI z-skoru ile **sol hipotalamus**'ta değişmiş difüzyon (RSI) — **keşifsel**, yerel, tek bölge |
| **41065953** | Derleme | Hipotalamik mikroinflamasyonun **üç fazlı zamansal çerçevesi**; mikroglia/astrosit/tanyosit/nöron |
| **40001261** | Fare | HFD **3/7/14/28 gün + 14 hafta**; cinsiyete bağlı hipotalamik glial/inflamatuar belirteçler, arkuat nükleus morfolojisi |
| **40603647** | Derleme | Hipotalamik nöron–glia etkileşimi, glia-merkezli güncelleme |

Sonuç: farklı kaynak sayısı **6 → 10** (`genuinely_new_sources=4`); kuralın bayrağı temizlendi. 6 kenar eklendi (2'si `TEMPORAL_CONTEXT`).

## 2. Dürüst kısıt — bir insan kaynağın sınırları

42443271 bu düğüme gelen **ilk insan birincil kayıt**, ama üç uyarıyla:

1. **Keşifsel** voxelwise analiz; hipotez doğrulaması değil.
2. Yalnızca **sol hipotalamus** — bilateral veya yaygın gliosis iddiası değil.
3. RSI difüzyon ölçümü, doğrudan GFAP/histoloji değil; "gliosis" için **dolaylı** gösterge.

Bu nedenlerle kayıt `EVIDENCE_LINK` olarak eklendi ama rapor ve `VA169-yapi.csv` içinde açıkça sınırlandırıldı. Serinin başından beri yaptığımız gibi, tek bir zayıf insan verisiyle güçlü iddia kurulmadı.

## 3. Graf ve matris v105

| Ölçü | VA168 | VA169 |
|---|---|---|
| Kenar | 926 | **932** (+6) |
| Düğüm | 461 | **464** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 49820.2 > iştah 25204.4 > hipotalamus 19232.6 > leptin 17926.6 > POMC-AgRP 13068.5 > inflamasyon 9872.1.

## 4. AIKit iç-işleyiş bulgusu

Yedinci kuralın ikinci uygulaması, ilkinden farklı bir zorluk çıkardı: **yeni kaynak bulmak kolay, o kaynağın ne kadarını iddia edebileceğinizi belirlemek zor**. 42443271 tam olarak "aranan kaynak"tı — insan, hipotalamus, obezite. Ama keşifsel, tek bölgeli ve dolaylı ölçümlü. Kuralı temizlemek için bu kaynağı "insan gliosis kanıtı" diye sunmak, grafiği güçlendirirken iddiayı zayıflatırdı. Doğru davranış: kaynağı ekle, sınırını da ekle.

## 5. Dürüst kısıt (devam)

- 41065953 ve 40603647 derleme; 40001261 fare modeli.
- 42443271 fruktoz maruziyeti ölçmedi; adipozite–beyin ilişkisi.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA169 zinciri

VA44–VA168 → **VA169: hipotalamik gliosis 6→10 bağımsız kaynağa çıkarıldı (ilk insan pediatrik kayıt keşifsel olarak sınırlandırıldı); 932 kenar/464 düğüm; matris v105**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va169_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
