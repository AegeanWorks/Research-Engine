# VA70 — Konsolide graf: üçlü kanıt + C40–C51

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Bu tur

- **C40–C51 (12 topluluk)** karakterize edilip `COMMUNITY_LINK` ile bağlandı: TEE/AEE enerji harcaması, **AKR1B10 / DGAT / FOXA2 / seipin** katmanları (son tur denetimleri), insan AgRP hücre kaynağı/E_GABA boşluğu, KHK inhibitörü klinik programı, izokalorik fruktoz kilo-null, AR/AKR1B1 poliyol derlemeleri, sarkozin/folat NADPH, figür-düzeyi veri sorunu, SINTER mastositoz alt kümesi.
- **VA69 üçlü kanıtı** (PMID 25941364 / iddia 2091) `TRIAD_EVIDENCE` kenarıyla haritanın merkezine alındı.
- Kapsama matrisi **v7** ve konsolide DOT üretildi.

## 2. Nihai harita

| Ölçü | Değer |
|---|---|
| Topluluk (grafikte) | **51** (39 önceki + 12 yeni) |
| Düğüm | **87** |
| Kenar | **74** |
| Üçlü hücre | **DOLU** (VA69: aynı insan protokolünde ölçüldü; leptin AUC null, beyin/iştah fruktozda yüksek) |

Kenar türleri ayrı tutuldu: `TRIAD_EVIDENCE` (yeşil), `EVIDENCE_LINK`, `PARTIAL_MEASUREMENT` (mavi kesikli), `MEASUREMENT_ABSENT` (gri kesikli), `NEAR_MISS_PROTOCOL` (turuncu kesikli), `REGISTERED_NO_RESULTS` (kırmızı kesikli), `COMMUNITY_LINK` (siyah). Böylece kanıt, eksiklik ve tasarım birbirine karışmıyor.

## 3. Betweenness (yeniden hesaplandı)

| Sıra | Düğüm | Betweenness |
|---|---|---|
| 1 | **mek:leptin** | **1035** |
| 2 | iddia:152 | 887 |
| 3 | iddia:2263 (artık "boşluk" değil, üçlü kanıtın da bağlandığı düğüm) | 846 |
| 4 | mek:POMC-AgRP | 756 |
| 5 | mek:hipotalamus | 315 |
| 6 | mek:fruktoz | 265 |

Leptin düğümü 755 → 788 → **1035** ile açık ara lider. VA69'da bulunan üçlü kanıtın leptin kolu nötr sonuç vermesine rağmen, veri setinin ağırlık merkezi leptin çevresinde toplandı.

## 4. Dürüst yorum

- 51 topluluktan 39'u boyut ≥ 7 olanlar; 90 topluluğun geri kalanı küçük kuyruk (tekil/çok küçük) — hepsi bağlanmadı, ama bunlar analitik olarak önemsiz.
- "Üçlü bulundu" demek, **pozitif bir fruktoz→hipotalamus→leptin→iştah nedenselliği** demek değil: PMID 25941364'te leptin AUC farkı yok; etki beyin/iştah tarafında görüldü.
- K12e/K12g: ayrı çalışmalar hâlâ birleştirilmiyor; §A.4 korundu.

## 5. VA44 → VA70 zinciri

VA44 iplikler → VA45 ağ → VA46 birleşik graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51–VA68 temizlik + 39 topluluk → **VA69 üçlü kanıt bulundu (ayrı AIKit raporu) → VA70 konsolide graf: 51 topluluk, 87 düğüm, 74 kenar, üçlü hücresi dolu, leptin 1. merkez**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va70_konsolide_graf.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
