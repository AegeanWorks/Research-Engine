# VA142 — MRS ve NG2 düğümleri; insan 7T deuterium MRI; matris v78

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; yöntem düğümleri de mekanizma düğümü gibi doğrulanır.

## 1. Hedefler

VA141'den sonra dört düğüm derece 4'te eşitlendi: MRS_BRAIN_FRUCTOZ, PET_beyin_metabolizma, fNIRS, NG2_glia. Bu tur **MRS** ve **NG2** hedeflendi; 5 kayıt doğrulandı.

| PMID | Tür | Bulgular |
|---|---|---|
| **41185142** | **İNSAN, n=15** | 7 Tesla deuterium MRI ile serebral glukoz metabolizması; glukoz-d2 vs glukoz-d7 karşılaştırması |
| **41893947** | **İNSAN** | MRS ile mPFC GABA/glutamat; BMI > 26'da bellek ilişkisinin bozulması |
| 40820229 | Sıçan | Perfüze beyin dilimlerinde DMRS, deuterated laktat oluşumu |
| 41762352 | Derleme | DMI'nin beyin dışı organlara (karaciğer, tümör, pankreas, böbrek, kalp) yayılımı |
| **40603647** | Derleme | Hipotalamik nöron–glia çapraz konuşması: tanycit, astrosit, mikroglia ve **oligodendrocyte lineage (NG2)** |

MRS_BRAIN_FRUCTOZ derecesi **4 → 9**, NG2_glia **4 → 5** çıktı.

## 2. VA126 uyarısıyla etkileşim

VA126'da PMID 41873554, fruktoz sonrası beyin döteryum sinyalinin **vücut metabolizmasından** gelebileceğini göstermiş ve MRS düğümünü `PARTIAL_MEASUREMENT` olarak işaretlemiştik. Bu turdaki 41185142 (insan 7T DMI) ve 41762352 yöntem kaynakları, sinyalin kaynağını ayırma ihtiyacını **doğruluyor**: d2 ve d7 etiketleme farklı sinyaller veriyor. Yani düğümün zayıf derecesi yöntemin önemsizliği değil, **kaynak-atıf sorununun çözülmemiş olması**.

## 3. Graf ve matris v78

| Ölçü | VA141 | VA142 |
|---|---|---|
| Kenar | 737 | **747** (+10) |
| Düğüm | 376 | **381** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 34842.3 > leptin 14650.6 > hipotalamus 14037.9 > iştah 10471.4 > POMC-AgRP 10288.3 > iddia2263 6753.3.

## 4. Dürüst kısıt

- 2/5 kayıt insan (biri yöntem çalışması, biri MRS–BMI ilişkisi); 2'si derleme, 1'i sıçan.
- DMI/MRS kaynakları fruktoz ölçmüyor — glukoz/laktat/GABA ölçüyor; düğüme metodolojik bağlantı olarak eklendi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Düşük-derece denetimi bu kez bir **yöntem düğümünü** hedefletti. MRS_BRAIN_FRUCTOZ'un seyrekliği, literatürde az çalışılmasından değil, sinyal kaynağı belirsizliğinin kenar eklemeyi zorlaştırmasındandı. Doğru terim (`deuterium metabolic imaging`) bulununca düğüm bir turda 4'ten 9'a çıktı. Yöntem düğümleri de içerik düğümleri gibi kör nokta olabilir.

## 6. VA44 → VA142 zinciri

VA44–VA141 → **VA142: MRS ve NG2 düğümleri bağlandı; insan 7T DMI kanıtı eklendi; 747 kenar/381 düğüm; matris v78**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va142_mrs_ng2.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
