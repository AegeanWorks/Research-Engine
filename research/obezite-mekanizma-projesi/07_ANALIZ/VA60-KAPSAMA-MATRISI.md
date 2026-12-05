# VA60 — Bileşen kapsama vs aynı-protokol matrisi

**Tarih:** 2026-11-22
**Soru:** Elimizdeki 4 insan kısmi ölçümü, üçlünün hangi hücresini kapsıyor ve hangi hücre hâlâ boş?
**Kural:** Ledger'a yazmaz; hiçbir hücre uydurulmaz — yalnızca iddia metinlerinden çıkarılır.

**Çıktılar:** `VA60-kapsama-matrisi.csv`, `VA60-bos-hucreler.csv`, `VA60-yapi.csv`; jenerator `betik/va60_kapsama_matrisi.py` (3 çıktı bit-for-bit deterministik).

## 1. Kapsama matrisi (4 iddia × 3 bileşen = 12 hücre)

| İddia (PMID) | CNS-fruktoz/poliyol | İştah örneği | Leptin/GLP-1 | Aynı protokolde üçlü |
|---|---|---|---|---|
| 2257 (28239653) — ¹H-MRS | **MEASURED** | ölçülmedi | ölçülmedi | **HAYIR** |
| 2258 (26035307) — BOS fruktoz/sorbitol | **MEASURED** | ölçülmedi | ölçülmedi | **HAYIR** |
| 2254 (28216550) — iştah VAS | ölçülmedi | **MEASURED** | ölçülmedi | **HAYIR** |
| 2253 (30938760) — GLP-1/insülin | ölçülmedi | ölçülmedi | **MEASURED** | **HAYIR** |

**Dolu hücre: 4 / 12.** Üç bileşenin her biri insanda ölçülmüş (CNS 2 iddiada, iştah 1, hormon 1), ama **hiçbir iddiada birden fazla bileşen yok** — her satırda diğer iki hücre `ölçülmedi`.

## 2. Boş hücrelerin tam listesi

| Hücre | Taşıyıcı | Durum |
|---|---|---|
| CNS-fruktoz/poliyol | 2257, 2258 | ayrı ayrı ölçüldü, **aynı protokolde diğer bileşenler yok** |
| İştah örneği | 2254 | ayrı ölçüldü |
| Leptin/GLP-1 | 2253 | ayrı ölçüldü |
| **TÜM ÜÇÜ BİRLİKTE** | **YOK** | **hiç ölçülmedi — T578/T588 açık** |

Yani eksik olan tek bir hücre değil, **"aynı öznelerde/aynı protokolde üçü birlikte" hücresi**. Bu, K12g'nin tam olarak yasakladığı birleştirmeyi gerektirir: 2257/2258'in CNS ölçümü ile 2254'ün iştah VAS'ı ve 2253'ün hormon değerleri farklı kişilerde, farklı protokollerde alınmış.

## 3. Genişletilmiş haritada yeniden ölçüm

Harita yapısı VA59 ile aynı (22 düğüm, 22 kenar); betweenness yeniden doğrulandı:

| Sıra | Düğüm | Betweenness |
|---|---|---|
| 1 | **iddia:2263** (boşluk kaydı) | **141** |
| 2 | mek:leptin | 134 |
| 3 | iddia:152 | 110 |
| 4 | mek:POMC-AgRP | 57 |

Matris, boşluk kaydının neden 1. merkez olduğunu açıklıyor: üç bileşenin ayrı ayrı ölçülmüş olması, onları birleştirememe kaydını kaçınılmaz olarak merkeze taşıyor.

## 4. Dürüst kısıt

- Matris iddia metinlerindeki "ölçülmedi / CNS ölçümü yok / iştah VAS farkı yok" ifadelerinden çıkarıldı; manuel okuma VA59'da yapılmıştı.
- 2254'te iştah VAS **null sonuç** (fark yok) — yine de "ölçüldü" sayıldı; ölçülmemişten farklıdır (K12f).
- Gebelik (2258) ve ergen (2253) özel popülasyonlar; genelleme yapılamaz.
- K12e/K12g: ayrı çalışmaların birleştirilmesi yasak. §A.4 korundu.

## 5. VA44 → VA60 zinciri

VA44 iplikler → VA45 ağ → VA46 graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51–VA55 temizlik → VA56 son metrikler → VA57 köprü→boşluk → VA58 eksik-kanıt uçları → VA59 12 yeni sorgu + 4 parça → **VA60 kapsama matrisi: 4/12 hücre dolu, "üçü birlikte" hücresi hiç dolmadı — T578/T588 açık**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va60_kapsama_matrisi.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
