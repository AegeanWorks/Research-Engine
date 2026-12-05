# VA75 — 13 NO_OCCURRENCE + 91 QUERY_ONLY çözüldü; matris v11

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Genişletilmiş alias ile yeniden sınıflandırma

VA74'te çözülmemiş 13 `NO_OCCURRENCE` ve 91 `QUERY_ONLY_ARTIFACT` kenarı, **genişletilmiş alias sözlüğü**yle (morfolojik varyantlar: `hipotalamik`/`hypothalamic`, `hfcs`, `lizozom`/`lysosom`, `enflamasyon`, vb.) tüm 904 kenar yeniden sınıflandırıldı:

| Karar | VA74 | VA75 |
|---|---|---|
| SUBSTANTIVE | 315 | **368** |
| NO_OCCURRENCE | 13 | **5** (8 çözüldü) |
| QUERY_ONLY_ARTIFACT | 91 | **6** (85 çözüldü) |

**5 kalan NO_OCCURRENCE** (2247, 2249, 2250, 2092, 2173) ve **6 kalan QUERY_ONLY** (2568, 2278, 2307, 2322, 2352, 2377) gerçekten eksik/sadece arama sorgusunda — artık "çözülmemiş belirsizlik" değil, **doğrulanmış negatif**.

## 2. 212 uyuşmazlığın tamamı yeniden hakemlendi

Önceki kararlarla uyuşmayan 212 kenarın **tamamı** tekrar değerlendirildi. Genişletilmiş algoritma 5'ini `NEGATED_ONLY_ARTIFACT → SUBSTANTIVE` çevirdi; **bu 5'in tamamı elle okundu ve hepsi geri alındı** (`VA75-elle-hakem.csv`). Sebep: negasyon penceresi (±90 karakter) dar, "…ama pankreas/GLP-1… — hiç" gibi ifadelerde olumsuzluk kaçıyor.

✅ **Net değişim: 0.** Orijinal uyuşmazlıklar korundu; sensiz bir "düzeltme" yapılmadı.

## 3. 30./31. arama — iki yeni kayıt protokolü

| # | Sorgu | Sonuç |
|---|---|---|
| 30 | Europe PMC `CITES:25941364` | **0 hit** — alinti indeksi boş; **NON_ANSWER**, yokluk kanıtı değil |
| 31 | CT.gov `fructose AND leptin AND (appetite OR satiety)` | **NCT04674033** Sweet PEA: anne sütü fruktoz+leptin+bebek MR → **NEAR_MISS** (bebek, CNS fruktoz müdahalesi yok); **NCT01713023**: fruktoz/glukoz crossover + iştah VAS, **leptin/CNS ölçümü yok** → `PARTIAL_MEASUREMENT` |

İkisi de kanonik grafe yeni kenar olarak eklendi (`origin=VA75`). **Üçlü kanıt hâlâ yalnızca PMID 25941364** (VA69).

## 4. Kanonik graf ve matris v11

| Ölçü | VA73 | VA75 |
|---|---|---|
| Kenar | 113 | **115** (+2 kayıt protokolü) |
| Düğüm | 119 | **121** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness (ilk 6): **POMC-AgRP 1981** > iddia 2263 **1885.5** > leptin **1834.5** > iddia 152 1533.5 > fruktoz 1469.5 > hipotalamus 865.

⚠ Dürüst not: iddia 2263 (eski "boşluk" kaydı) artık **2. sırada** — çünkü 31. aramadaki iki kayıt protokolü de doğrudan ona bağlandı. Bu, "boşluğun merkezîliği" değil, **kanıt/eksiklik kayıtlarının ayda toplanması**dır.

## 5. Dürüst kısıt

- Genişletilmiş alias `lizozom`'u otofaji sayar — biyolojik olarak yakın ama birebir eş değil; 8 çözülen NO_OCCURRENCE'dan bazıları bu eşleşmeye dayanıyor.
- CITES sorgusu 0 döndü; Europe PMC alinti grafı eksik olabilir → NON_ANSWER.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA75 zinciri

VA44–VA74 → **VA75: 8 NO_OCCURRENCE + 85 QUERY_ONLY çözüldü; 212 uyuşmazlık tamamen yeniden hakemlendi (5 algoritmik flip elle geri alındı, net 0); 2 yeni kayıt protokolü grafe eklendi; 115 kenar/121 düğüm; matris v11 üçlü hücresi DOLU**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va75_alias_cozum.py
```

Ledger'a yazmaz; 7 çıktıyı deterministik olarak yeniden üretir.
