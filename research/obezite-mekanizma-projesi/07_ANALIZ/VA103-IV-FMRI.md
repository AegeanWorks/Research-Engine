# VA103 — IV fruktoz fMRI; 11 leptin-absans kenarı; matris v39

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. PMID 21205113 (core abstract, ledger'da VAR)

9 sağlıklı kişi, IV glukoz/fruktoz/saline infüzyonu, randomize çift-kor crossover, BOLD fMRI:

- Kortikal kontrol alanlarında BOLD glukozda **↑ (p=0.002)**, fruktozda **↓ (p=0.006)** — zıt yönler.
- **Hipotalamik BOLD hiçbir infüzyonda anlamlı değişmedi.**
- Kan: glukoz, fruktoz, laktat, insulin ölçüldü; **leptin ölçülmedi**.

Bu, VA100/VA101'deki insan beyin çalışmalarına bir örnek daha ekliyor: fruktoz+CNS var, ama leptin kolu yok ve hipotalamik sinyal null.

## 2. Konsolide absans deseni

Jeneratör grafi saydı:

| Ölçü | Değer |
|---|---|
| `mek:leptin`'e gelen `MEASUREMENT_ABSENT` kenarı | **11** |
| `mek:hipotalamus`'a gelen `FULLTEXT_VERIFIED` kenarı | **7** |
| `mek:hipotalamus`'a gelen `MEASUREMENT_ABSENT` kenarı | (bkz. VA103-yapi.csv) |

Yani eksiklik haritası artık rastgele notlar değil, **sayılabilir bir yapı**: 11 ayrı kayıtta leptin ölçülmediği için üçlü hücresi doldurulamıyor. Bu, boşluğun neden tek çalışmaya dayandığının nicel açıklaması.

## 3. Graf ve matris v39

| Ölçü | VA102 | VA103 |
|---|---|---|
| Kenar | 248 | **251** (+3) |
| Düğüm | 183 | **184** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz 4753.0 > leptin 4060.6 > POMC-AgRP 3764.1 > iddia 2263 2647.9 > hipotalamus 2611.1. Sıralama korundu.

## 4. Dürüst kısıt

- Yalnızca core abstract (tam metin subscription).
- Leptin ölçülmemiş olması, ölçülüp null çıkmasıyla aynı şey değil; ayrı kenar tipleriyle kodlandı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA103 zinciri

VA44–VA102 → **VA103: IV fruktoz fMRI eklendi; leptin-absans kenarları 11'e ulaştı; 251 kenar/184 düğüm; matris v39 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va103_iv_fmri.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
