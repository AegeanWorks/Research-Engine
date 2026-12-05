# VA79 — Alıntı kümelerinin TAM farkı; matris v15

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. OpenAlex yeniden denendi

`filter=cites:W1854089373` — hem normal hem `mailto=` nazikhavuz rotası — yine **HTTP 429**. Bu yüzden OpenAlex'in 136 kaydı doğrudan okunamadı.

## 2. Bunun yerine TAM küme farkı

Semantic Scholar (ham JSON, 2 sayfa) ve Europe PMC (`/citations`) kayıtları **PMID üzerinden birebir karşılaştırıldı**:

| Küme | PMID | Paylaşılan | Sadece o indekste |
|---|---|---|---|
| Semantic Scholar | **77** | **74** | 29772560, 30576726, 42269609 |
| Europe PMC | **75** | **74** | 34182019 (+ Qeios preprint PPR1155779) |

✅ **"OpenAlex'in 31 fazladan kaydı" sorunu büyük ölçüde bir sayı artefaktı:** iki indeksin gerçek eser kümesi yalnızca **4 PMID + 1 preprint** fark ediyor. 136/105/76 sayıları indekslerin farklı kayıt sayma biçimlerinden geliyor.

## 3. Farkdaki eserlerin doğrulanması

| PMID | Tür | Karar |
|---|---|---|
| 34182019 (EPMC-only) | *Neural mechanisms underlying the role of fructose in overfeeding* — derleme | `REVIEW_LINK` → mek:fruktoz; birincil üçlü yok (K12g) |
| 29772560 (SS-only) | *Impact of sugar on the body, brain, and behavior* — derleme | `REVIEW_LINK` → mek:fruktoz; birincil üçlü yok |
| 30576726 (SS-only) | Çocuklarda sebze resimli hafıza oyunu RCT | İlgisiz alıntı; grafe eklenmedi |
| 42221942 (SS-only) | Bebek maması ekli şeker analizi | İlgisiz alıntı; grafe eklenmedi |
| 42269609 (SS-only) | Fare hipotalamik AgRP (VA77'de zaten bağlı) | `ANIMAL_MECHANISM`, tekrar eklenmedi |
| PPR1155779 (EPMC preprint) | KHK–poliyol aksı; DOI yalnızca künye sayfası, tam metin yok | `PREPRINT_UNVERIFIED`; kanıt sayılmadı |

**Yeni insan üçlüsü: 0.** Üçlü kanıt hâlâ yalnızca PMID 25941364.

## 4. Graf ve matris v15

| Ölçü | VA78 | VA79 |
|---|---|---|
| Kenar | 126 | **128** (+2 derleme bağlantısı) |
| Düğüm | 131 | **133** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: iddia 2263 **2552.5** > POMC-AgRP 2374.5 > fruktoz **2199** > leptin 1679 > iddia 152 1296 > hipotalamus 1132.5. Sıralama VA78 ile aynı; yeni derleme düğümleri fruktozu biraz daha merkeze çekti.

Matris **v15** — üçlü satırı artık `SS/EPMC citation sets differenced (74 shared, 4 unique) -> no new triad` notunu taşıyor.

## 5. Dürüst kısıt

- OpenAlex'in kendi 136 kaydı hâlâ okunamadı; fark, SS ve EPMC arasında hesaplandı, OpenAlex dahil edilmedi.
- Jeneratördeki PMID kümeleri, kaydedilmiş ham SS JSON ve EPMC uç noktasından elle aktarıldı; bağımsız bir küme-farkı hesabıyla çapraz doğrulandı (74 paylaşılan).
- Derlemeler birincil kanıt değil (K12g); K12e ve §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA79 zinciri

VA44–VA78 → **VA79: OpenAlex 429'a rağmen SS/EPMC kümeleri tam farklandı — 74 paylaşılan, 4 benzersiz PMID + 1 preprint; hepsi doğrulandı, yeni üçlü yok; 2 derleme grafe eklendi; 128 kenar/133 düğüm; matris v15 üçlü hücresi DOLU**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va79_kume_farki.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
