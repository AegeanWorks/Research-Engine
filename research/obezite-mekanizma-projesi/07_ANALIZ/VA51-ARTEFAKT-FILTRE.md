# VA51 — Artefakt kenarları çıkarıldıktan sonra bağlantı yeniden ölçüldü

**Tarih:** 2026-11-22
**Soru:** VA50, üç köprü→leptin kenarını `KEYWORD_ARTIFACT` olarak işaretledi (iddia 1943/2258/2718 — leptin olumsuzlama/arama dizesi). Bu rapor o **3 sahte kenarı grafikten çıkarır**, substantive olanları korur ve bağlantıyı yeniden hesaplar.
**Kural:** Ledger'a yazmaz; VA46 + VA48 CSV'lerinden okur.

**Çıktılar:**
- [`cikti/VA51-filtreli-kenarlar.csv`](cikti/VA51-filtreli-kenarlar.csv) — filtre sonrası dereceler + çıkarılan kenarlar
- [`cikti/VA51-filtreli-kopruler.csv`](cikti/VA51-filtreli-kopruler.csv) — filtre sonrası Brandes sıraları
- [`cikti/VA51-baglanti-ozet.csv`](cikti/VA51-baglanti-ozet.csv) — önce/sonra özet
- [`betik/va51_artefact_filtre.py`](betik/va51_artefact_filtre.py) — deterministik jenerator (3 çıktı bit-for-bit)

## 1. Önce / sonra

| Ölçü | Önce (VA50 grafi) | Sonra (VA51 filtreli) |
|---|---|---|
| Kenar | 4.068 | **4.065** (−3 artefakt) |
| Bileşen | **1** | **2** |
| En büyük bileşen | 1.813 | **1.801** |
| Yeni ada | — | **12 düğüm** |
| `iddia:1943 → mek:leptin` | 1 (artefakt) | **kopuk** |
| `iddia:2258 → mek:leptin` | 1 (artefakt) | **3 (gerçek yol)** |
| `iddia:929 → mek:leptin` | 3 (substantive) | **3 (değişmedi)** |

## 2. Yeni ortaya çıkan 12 düğümlük ada — asıl bulgu

Filtre sonrası grafikten ayrılan ada:

```
PMID:1131683 · PMID:42360635 · PMID:8238983
iddia:1943 · 1944 · 1947 · 1948 · 1960 · 1980 · 1981 · 1989 · 2016
```

Bu, **mastositoz / DXA kemik-kütlesi kümesi**. Ana grafa **tek bağlantısı** iddia 1943'ün `mek:leptin`'e giden artefakt kenarıymış (iddia metninde leptin yalnızca *"T488'deki fibrat+BOS leptini deseni"* olarak geçiyor — başka bir vakanın çapraz atfı). O kenar kaldırılınca küme tamamen kopuyor.

⚠ Bu küme, VA48'in yeniden bağladığı 10 adadan **biri değildi** — yani VA48 "11 bileşen → 1" derken bu küme sahte bir kenarla tutuluyordu. **Gerçek bağlantı sayısı 11→2**; 10. ada hâlâ açık.

Ayrıca **PMID 42360635** (VA47'de betweenness sırası 10 olan köprü) bu adada — yani o köprü de artefakt kenara dayanıyordu.

## 3. Filtre sonrası betweenness

| Sıra | Düğüm | Betweenness | Derece |
|---|---|---|---|
| 1 | `mek:leptin` | 540.275 | 676 |
| 2 | `mek:fruktoz` | 514.440 | 740 |
| 3 | `mek:hipotalamus` | 509.199 | 665 |
| 4 | `mek:POMC-AgRP` | 500.007 | 403 |
| 5 | `mek:inflamasyon` | 63.701 | 111 |
| 6 | `iddia:2258` | 39.387 | 4 |
| 7 | `iddia:929` | 36.773 | 3 |
| 8 | `iddia:1046` | 34.568 | 6 |

Mekanizma omurgası ilk 5'te sabit kaldı. **iddia 2258 (insan amniyotik fruktoz/sorbitol ölçümü) 6. sıraya yükseldi** ve leptine artefakt olmayan 3-atlamalı bir yolla bağlı — yani bu köprü filtreye dayanıklı, gerçek.

## 4. Kritik yorum

"Graf tek bileşen" iddiası (VA48) **koşulluymuş**: yalnızca leptin kelimesinin olumsuzlama/arama-dizesi olarak geçtiği kenarlar dahil edilirse doğru. Artefaktlar temizlenince:

- mastositoz/DXA kümesi gerçekten kopuk,
- insan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık** — ama artık bu, ölçüm eksikliğinin yanında **yapısal bir kopukluk** olarak da görülüyor,
- dayanıklı köprüler: iddia 2258 (fruktoz-poliyol insan ölçümü), iddia 929/1046 (POMC-AgRP üzerinden).

Bu, K12f/K12g'nin graf analizindeki karşılığı: **kelime geçişi ≠ kanıt bağlantısı**.

## 5. Kısıtlar

- Artefakt sınıflandırması VA50'nin `link_quality` alanından geliyor; otomatik olumsuzlama tespiti eksikliğe uğrayabilir.
- Yalnızca 3 leptin kenarı çıkarıldı; diğer mekanizma kenarlarında benzer artefaktlar olabilir (gelecek iş).
- K12e/K12g: topolojik bağlantı mekanizma aktarımı değildir. §A.4 korundu.

## 6. VA44 → VA51 zinciri

| | katkı |
|---|---|
| VA44–VA49 | iplikler, ağ, birleşik graf, yeniden bağlama, güncel metrikler |
| VA50 | yol gücü + `KEYWORD_ARTIFACT` tespiti |
| **VA51** | **artefaktlar çıkarıldı: 1→2 bileşen, 12 düğümlük gerçek ada, dayanıklı köprü iddia 2258** |

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va51_artefact_filtre.py
```

Ledger'a yazmaz; VA46 + VA48 CSV'lerinden 3 çıktıyı deterministik olarak yeniden üretir.
