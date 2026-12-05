# VA141 — STAT3 ve ürik asit; leptin yeniden 2. sırada; matris v77

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; düşük-derece denetimi sürüyor (azalan verimle).

## 1. Hedefler

VA140'dan sonra altı düğüm derece 4'te eşitlendi: MRS_BRAIN_FRUCTOZ, STAT3, PET_beyin_metabolizma, fNIRS, ürik_asit, NG2_glia. Bu tur **STAT3** ve **ürik asit** hedeflendi; 5 kayıt doğrulandı.

## 2. Bulgular

| PMID | Tür | Bulgular |
|---|---|---|
| **42564187** | HÜCRE | Aldehit gıda katkıları, **leptin-indüklü STAT3 transkripsiyon aktivitesini** doza bağlı azaltıyor (JAK2/STAT3 yolu) |
| **42942356** | **İNSAN, n=147** | Serum **ürik asit**, leptin/adiponektin oranı ve TNF-α HOMA-IR ile ilişkili |
| 42883940 | Fare | POMC nöronlarında α7nAChR silinmesi leptin-indüklü anoreksijenik yanıtı bozuyor |
| 43019150 | Sıçan | 12 hafta yüksek-fruktoz diyeti, kardiyometabolik parametreler |
| 42515672 | Derleme | İştah peptidleri ağı (ghrelin, GLP-1, PYY, leptin, insulin) |

STAT3 derecesi **4 → 5**, ürik asit **4 → 6** çıktı. En değerli iki köprü: `STAT3 → leptin` (42564187, sinyal okuması olarak STAT3) ve `ürik asit → leptin` (42942356, insan kohortunda birlikte HOMA-IR ilişkisi).

⚠ 42564187 hücre kültürü, 42883940 fare, 43019150 sıçan; yalnızca 42942356 insan.

## 3. Merkezîlikte yeni salınım

| Düğüm | VA140 | VA141 |
|---|---|---|
| fruktoz | 33407.9 | 33841.7 |
| **leptin** | 13158.4 | **14365.3** ↑ |
| hipotalamus | 13731.3 | 13791.0 |
| iştah | 9989.1 | 10353.1 |
| POMC-AgRP | 9980.4 | 10154.6 |

Leptin, hipotalamusun **575 puan** önüne geçti. Bu, serinin sekizinci turudur centrality sıralamasının eklenen kenarlara göre değiştiği; biyolojik bir sonuç değil, **sorgu kapsamının gölgesi** olarak okunmalı.

## 4. Dürüst kısıt

- 4/5 kayıt derleme/hayvan/hücre; tek insan kohortu kesitsel.
- STAT3 yalnızca 5'e çıktı — azalan verim sürüyor.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA141 zinciri

VA44–VA140 → **VA141: STAT3 leptin sinyal okuması ve insan ürik asit–leptin ilişkisi eklendi; 737 kenar/376 düğüm; matris v77**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va141_stat3_urik.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
