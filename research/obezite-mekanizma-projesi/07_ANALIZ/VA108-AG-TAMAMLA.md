# VA108 — Harita tek bağlantı bileşeni oldu; matris v44

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; kanıt ve eksiklik ayrı kenar tipleri.

## 1. Kalan 5 bileşenin bağlanması

VA107'de 6 bileşen kalmıştı. Bu tur, her biri için **kanıt ya da eksiklik** kenarı kullanıldı:

| Düğüm | Kenar | Dayanak |
|---|---|---|
| `mek:inflamasyon` | EVIDENCE_LINK → fruktoz/hipotalamus | VA94/95 tam metin: fruktoz → hipotalamik IL-1β/IL-6/TNF-α, TLR4/NF-κB |
| `iplik:A_purinergik_ATP_adenozin` | EVIDENCE_LINK → fruktoz/AMPK | VA89/98 tam metin: merkezi fruktoz → hipotalamik ATP↓ → AMPK↑ |
| iddia 2707 (LAT1) | MEASUREMENT_ABSENT → fruktoz/hipotalamus | ledger boşluk kaydı |
| iddia 2787 (EGR1) | MEASUREMENT_ABSENT → fruktoz/hipotalamus | ledger boşluk kaydı |
| iddia 961 (H1-AMPK) | EVIDENCE_LINK → iştah düğümü | ledger: H1 anoreksijenik, yem alımını frenliyor |

9 yeni kenar; **bileşen sayısı 6 → 1**, en büyük bileşen **185/185 düğüm**. Yani haritadaki her nokta artık ana ağa bağlı — ama bu, "her bağlantının kanıt olduğu" anlamına **gelmez**: 4 yeni kenar eksikliğin kendisi (`MEASUREMENT_ABSENT`).

## 2. Merkezîlik son etki

| Ölçü | VA107 | VA108 |
|---|---|---|
| Kenar | 277 | **286** |
| Düğüm | 185 | 185 |
| Bileşen | 6 | **1** |
| fruktoz | 6135 | **7621** |
| leptin | 4287 | 4581 |
| POMC-AgRP | 4143 | 4511 |
| hipotalamus | 3481 | 4249 |

fruktoz'un 1. sıradaki liderliği iyice arttı; bu, **eksiklik kayıtlarının da ona bağlanmasından** kaynaklanıyor. Ağ artık "fruktoz merkezli bir kanıt+eksiklik haritası".

## 3. Dürüst kısıt

- Bağlantı = graf komşuluğu, nedensellik değil.
- Eksiklik kenarları kanıt olarak okunmamalı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA108 zinciri

VA44–VA107 → **VA108: 286 kenar/185 düğüm, TEK bağlantı bileşeni; inflamasyon, purinerjik ATP ve üç boşluk kaydı ana ağa bağlandı; matris v44 üçlü hücresi DOLU**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va108_ag_tamamla.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
