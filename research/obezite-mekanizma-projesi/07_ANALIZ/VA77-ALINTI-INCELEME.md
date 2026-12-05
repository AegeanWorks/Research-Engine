# VA77 — 136 alıntı incelendi; matris v13

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. VA76'da açık kalan soru çözüldü

VA76'da OpenAlex `cited_by_count=136` bulunmuş ama alıntı listesi HTTP 429 ile okunamamıştı. Bu tur **Semantic Scholar'ın DOI anahtarı** (`/paper/DOI:10.1073/pnas.1503358112/citations`) çalıştı:

- `offset=0, limit=100` → 100 kayıt (**abstract'li**),
- `offset=100` → 5 kayıt (başlık),
- **Toplam 105 alıntı eseri tarandı.**

**Sonuç: yeni insan fruktoz+CNS+leptin üçlüsü YOK.** Üçlü kanıt hâlâ yalnızca PMID 25941364 (VA69).

⚠ Dürüst not: üç indeksin sayıları farklı — **OpenAlex 136 / Semantic Scholar 105 / Europe PMC 74**. Semantic Scholar'ın 105'i tükendiğinden, OpenAlex'in fazladan 31 kaydı incelenemedi; bunlar "yok" sayılmadı.

## 2. Dört yeni mekanizma yakin-kacirma

| PMID | Tür | Ölçülen | Eksik |
|---|---|---|---|
| **42269609** (2026 Neuron) | **fare** | fruktoz → hipotalamik **AgRP** aktivitesi (glukozdan daha az baskılayıcı), **PYY→Y2 vagal** yol | leptin, insan |
| 37108533 (2023) | **insan** (31 özne) | IV glukoz/saline crossover, **hipotalamik fMRI** | **fruktoz**, leptin |
| 40653085 (2025) | **fare** | fruktoz → arcuate **NPY/AgRP** sinaptik uyarımı | leptin, insan |
| 26478187 (2016) | insan | fruktoz + iştah (egzersiz sonrası) | CNS, leptin |

Bunlar `ANIMAL_MECHANISM` / `PARTIAL_MEASUREMENT` / `NEAR_MISS_PROTOCOL` olarak kodlandı. **K12e korundu:** fare bulguları insana aktarılmadı; sadece mekanizma düğümlerine bağlandı. En çarpıcısı 42269609: **doğru kompartman (hipotalamus), doğru nöron (AgRP), ama yanlış tür (fare) ve leptin ölçümü yok** — VA69 boşluğunun tam kenarında.

## 3. Graf ve matris v13

| Ölçü | VA76 | VA77 |
|---|---|---|
| Kenar | 116 | **121** (+5 bağlantı) |
| Düğüm | 122 | **126** (+4 PMID düğümü) |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: **POMC-AgRP 2191.5** > iddia 2263 **2132.5** > **fruktoz 1652** > leptin **1539** > iddia 152 1229 > hipotalamus 985.

⚠ **Fruktoz düğümü 1489.5 → 1652 ile leptin'i (1539) geçti ve 3. sıraya çıktı.** Sebep: yeni alıntı bağlantılarının çoğu doğrudan `mek:fruktoz`'a değil, POMC-AgRP ve boşluk kaydına gidiyor; ama fruktoz bu yeni PMID'lerin ortak başlangıç noktası olduğu için dolaylı olarak merkezîleşti. Bu, "fruktoz kanıtı arttı" anlamına **gelmez** — 4 yeni kaydın 2'si fare, 2'si kısmi ölçüm.

Matris **v13** — iddia 2091 satırı artık `105 citing works scanned → no new human triad` notunu taşıyor.

## 4. Dürüst kısıt

- 105 kaydın 100'ü abstract üzerinden, 5'i yalnızca başlık üzerinden sınıflandırıldı; tam metin okunmadı.
- 31 OpenAlex kaydı incelenemedi (Semantic Scholar kapsamı daha dar).
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA77 zinciri

VA44–VA76 → **VA77: 105 alıntı eseri tarandı, yeni insan üçlüsü yok; 4 yeni yakin-kacirma (2 fare AgRP, 1 insan glukoz-fMRI, 1 insan fruktoz-iştah) grafe eklendi; 121 kenar/126 düğüm; fruktoz 3. merkez; matris v13 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va77_alinti_inceleme.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
