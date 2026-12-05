# VA57 — Dayanıklı köprülerden açık insan boşluğuna bağlantı haritası

**Tarih:** 2026-11-22
**Soru:** VA56 nihai grafın metriklerini verdi ama "köprüler boşluğa tam olarak nasıl bağlanıyor?" sorusunu yanıtlamadı. Bu rapor **kalıcı köprülerden T578/T588 boşluk iddialarına** en kısa yolları çıkarıp odaklı bir harita kurar.
**Kural:** Ledger'a yazmaz; nihai temiz grafiti okur.

**Çıktılar:** `VA57-kopru-bosluk-yollari.csv`, `VA57-odak-graf.dot` (12 düğüm, 11 kenar), `VA57-odak-betweenness.csv`; jenerator `betik/va57_kopru_bosluk_haritasi.py` (3 çıktı bit-for-bit deterministik).

## 1. Köprü → boşluk yolları

Boşluk düğümleri: 54 T578/T588 iddiası + `mek:leptin` + `mek:hipotalamus`.

| Köprü | En yakın boşluk | Atlama | Yol |
|---|---|---|---|
| **iddia 2258** (insan amniyotik fruktoz/sorbitol) | iddia 2263 (T578/T588) | **2** | 2258 → **mek:fruktoz** → 2263 |
| **katman:ACOT** | `mek:leptin` | **2** | ACOT → iddia 2719 → leptin |
| iddia 929 | `mek:hipotalamus` | 3 | 929 → POMC-AgRP → iddia 152 → hipotalamus |
| iddia 1046 | `mek:hipotalamus` | 3 | 1046 → POMC-AgRP → iddia 152 → hipotalamus |
| iddia 2718 | `mek:leptin` | 3 | 2718 → ACOT → 2719 → leptin |

## 2. Odaklı harita ve betweenness

Yollar üzerindeki 12 düğümden oluşan altgrafın merkezleri:

| Sıra | Düğüm | Betweenness |
|---|---|---|
| 1 | `mek:leptin` | 39 |
| 2 | **iddia:152** | 31 |
| 3 | `mek:POMC-AgRP` | 19 |
| 4 | iddia:2263 | 18 |
| 5 | iddia:2719 | 18 |
| 6 | katman:ACOT | 10 |
| 7 | mek:fruktoz | 10 |

**Yeni ara köprü: iddia 152** — VA56'nın ana grafinda ilk 10'da değildi ama odak haritada 2. sıraya çıkıyor. POMC-AgRP ile hipotalamus düğümü arasındaki tek geçit; yani iddia 929/1046'nın boşluğa erişimi bu iddiadan geçiyor.

## 3. Dürüst yorum — bağlantı ≠ kapanış

Bu harita **köprüleri boşluğun ifadesine** bağlıyor, boşluğu kapatmıyor:

- iddia 2258 → iddia 2263 yolu `mek:fruktoz` üzerinden: amniyotik sıvıda fruktoz/sorbitol ölçülmüş (gerçek), ama **aynı protokolde leptin/iştah sonlanımı yok**. Kenar "fruktoz" kelimesinden geçiyor; ölçümün kendisi üçlüyü içermiyor.
- katman:ACOT → leptin yolu iddia 2719 (ACOT iddiası) üzerinden: yine **fruktoz+hipotalamus+leptin üçlüsü yok**; ACOT katmanının leptin'e yakınlığı arama sorgularından geliyor.
- 929/1046 → POMC-AgRP → 152 → hipotalamus: mekanizma zinciri gerçek ama **insan ölçümü değil**.

Yani **insan CNS+leptin+iştah köprüsü (T578/T588) açık kalmaya devam ediyor**; bu harita tam olarak nerede durduğumuzu gösteriyor: elimizde (a) insan fruktoz/poliyol ölçümü (2258), (b) merkezi iştah mekanizmaları (POMC-AgRP, Cx43/adenozin, ACOT), (c) bunları birleştiren ortak kelimeler — ama **(d) aynı çalışmada üçlü ölçüm yok**.

## 4. Kısıtlar

- Yollar en kısa yol algoritmasıyla bulundu; alternatif yollar raporlanmadı.
- 54 T578/T588 iddiasından en yakını seçildi; diğerlerine olan yollar farklı olabilir.
- K12e/K12g: topolojik bağlantı mekanizma aktarımı değildir. §A.4 korundu.

## 5. VA44 → VA57 zinciri

VA44 iplikler → VA45 ağ → VA46 birleşik graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51–VA55 temizlik → VA56 nihai metrikler → **VA57 köprü→boşluk haritası: 5 köprü 2–3 atlamada boşluğa bağlanıyor, odak haritada yeni ara köprü iddia 152, ama üçlü ölçüm hâlâ yok**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va57_kopru_bosluk_haritasi.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
