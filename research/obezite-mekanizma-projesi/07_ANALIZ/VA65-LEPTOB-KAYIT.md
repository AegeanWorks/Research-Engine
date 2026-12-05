# VA65 — C13/C14 bağlandı: LEPTOB, "kayıt var sonuç yok" ucu

**Tarih:** 2026-11-22
**Kural:** Ledger'a yazmaz; kayıt var ama sonuç yok — ölçüm uydurulmaz.

## 1. Bağlanan topluluklar

| Topluluk | Boyut | Kimlik | Kenar türü → hedef |
|---|---|---|---|
| C13 | 16 | **purinergik PANX1/ADORA1** (Cx43→ATP→adenozin hattı; PMID 40316705, 40452923, 41710159) | `COMMUNITY_LINK` → `iplik:A_purinergik_ATP_adenozin` |
| **C14** | **14** | **LEPTOB NCT03974139** | **`REGISTERED_NO_RESULTS` → iddia:2263** |

## 2. LEPTOB — neden kritik bir nokta?

NCT03974139 (*Metformin on Leptin Transport in CSF of Obese Patients*, Lille Catholic University, Faz 2, n=31 tahmini, 2020 başlangıç) kaydında:

- **Birincil sonlanım:** aynı hastada **BOS/plazma leptini oranı** (3 ay, within-subject, eş zamanlı örnekler)
- **İkincil:** BOS/plazma glukoz, GLP-1, insulin, ghrelin; **BOS AgRP/POMC/NPY**; çözünür leptin reseptörü; **hipotalamik MRS (GABA, glutamin/glutamat…)**; TFEQ/DEBQ iştah ölçekleri

Yani **üçlünün üç bileşeninin tamamı (CNS, iştah nöropeptidi, leptin) tek bir insan protokolünde tasarlanmış** — şimdiye kadarki en yakın kayıt.

⚠ **Ama:** `hasResults: false`, `resultsSection` yok, `overallStatus: UNKNOWN`, son güncelleme **2023-10**, tahmini bitiş 2024-09 geçmiş olmasına rağmen durum doğrulanmamış. Europe PMC'de kayda dair yayın **0 hit**. Yani **ölçüm yok, sadece tasarım var**.

Bu yüzden yeni bir `REGISTERED_NO_RESULTS` kenar türü kullanıldı: "tasarlandı ama sonuçlanmadı" — ne kanıt, ne saf eksiklik, üçüncü bir durum.

## 3. Kapsama matrisi v5

`VA65-matris-v5.csv` — 7 satır. LEPTOB satırında iştah ve leptin hücreleri `MEASURED` yerine **`PLANNED_NO_RESULT`**:

| Hücre | Durum |
|---|---|
| CNS-fruktoz/poliyol | 2257, 2258 (gerçek ölçüm) — LEPTOB'da **fruktoz kolu YOK** |
| İştah örneği | 2254, 42323164 (gerçek) + LEPTOB **PLANNED** |
| Leptin/GLP-1 | 2253, 1919 (gerçek) + LEPTOB **PLANNED** |
| **Tüm üçü birlikte** | **HÂLÂ YOK** — LEPTOB tasarımda bile fruktoz eksik, sonuç da yok |

## 4. Yeniden ölçüm (tam birikmiş harita)

| Sıra | Düğüm | VA64 → VA65 betweenness |
|---|---|---|
| 1 | **mek:leptin** | 249 → **353** |
| 2 | iddia:2263 (boşluk kaydı) | 204 → 312 |
| 3 | iddia:152 | 224 → 296 |
| 4 | mek:POMC-AgRP | 167 → 227 |

LEPTOB'un eklenmesiyle **leptin düğümü açık ara 1. sırada** (353 vs 312). İnsan leptini ölçüm tasarımı (sonuçsuz da olsa) grafik ağırlığını belirliyor. Boşluk kaydı hâlâ 2. ama artık lider değil.

## 5. Dürüst kısıt

- LEPTOB kaydı veri değil, **kayıt metadatası**; `REGISTERED_NO_RESULTS` bunu kodlar.
- 2023'ten beri güncellenmemiş; çalışma hiç başlamamış/yarıda kalmış olabilir.
- K12e/K12g: tasarım ile ölçüm birbirine karıştırılamaz. §A.4 korundu (metformin kaynak künyesi).
- T578/T588 **açık**; matrisin son hücresi boş.

## 6. VA44 → VA65 zinciri

VA44–VA64 → **VA65: C13 (purinergik) ve C14 (LEPTOB) bağlandı; matris v5'te "kayıt var sonuç yok" ayrı kategori; leptin (353) boşluk kaydını (312) açık ara geride bıraktı**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va65_leptob_kayit.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
