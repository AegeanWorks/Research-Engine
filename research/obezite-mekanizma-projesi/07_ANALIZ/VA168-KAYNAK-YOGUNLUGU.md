# VA168 — Yedinci kural: kaynak yoğunluğu; matris v104

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; çok kenar, az bağımsız kaynak olabilir.

## 1. Yeni kural

Altı kural tükendikten sonra yeni bir boyut tanımlandı:

> **Derecesi ≥ 10 olmasına karşın farklı birincil kaynak (PMID/DOI/PPR) sayısı düşük olan `mek:` düğümleri.**

Bu, altıncı kuraldan farklı: rule 6 kenar **tipi** çeşitliliğini, rule 7 ise kaynak **bağımsızlığını** ölçüyor. 13 düğüm aday çıktı; en uç olan `mek:hipokampus`: **10 kenar, yalnızca 6 farklı kaynak**.

## 2. Doğrulama

Üç kaynak EPMC core abstract ile doğrulandı (hepsi grafte yeni):

| PMID | Tür | Bulgular |
|---|---|---|
| **42082725** | Sıçan | 4 hafta fruktoz; CA1'de **spine yoğunluğu, PSD uzunluğu, perforated synapse sıklığı değişmedi**; sadece küçük spine alanı azalması |
| **42106599** | Sıçan | Fruktozlu diyet + *Shouchella clausii*; hipokampus/frontal korteks moleküler değişimleri, **deoksikolik asit–TGR5 bağırsak–beyin yolu** |
| **42831040** | Derleme | T2DM'de BDNF; hipokampus özellikle duyarlı; insan klinik çalışmaları + hayvan verisi |

Sonuç: hipokampusun farklı kaynak sayısı **6 → 9** (`genuinely_new_sources=3`); kuralın bayrağı temizlendi. 5 kenar eklendi; dedup tekrarları filtreledi.

## 3. Kısmi sonucun onurlandırılması

42082725, serinin en dürüst kayıtlarından biri: çoğu ölçüm **değişmedi**. Bunu `EVIDENCE_LINK` olarak ekleyip "fruktoz hipokampusu değiştirir" izlenimi vermek yanlış olurdu. Bu nedenle `PARTIAL_MEASUREMENT` kenarı eklendi — mevcut bir kenar tipi (23 kullanım). Bu, grafın **olumsuz ve kısmi bulguları da taşıma** geleneğinin devamı (bkz. `MEASUREMENT_ABSENT`, `NEAR_MISS_PROTOCOL`, `REGISTERED_NO_RESULTS`).

## 4. Graf ve matris v104

| Ölçü | VA167 | VA168 |
|---|---|---|
| Kenar | 921 | **926** (+5) |
| Düğüm | 458 | **461** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 49603.8 > iştah 24668.1 > hipotalamus 19142.7 > leptin 17554.5 > POMC-AgRP 12987.6 > inflamasyon 9603.5.

## 5. Dürüst kısıt

- 42082725 ve 42106599 hayvan; 42831040 derleme. Yeni **insan birincil** kaynak eklenmedi.
- 42082725 kısa süreli (4 hafta); kronik etki iddiası taşımıyor.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Rule 6 "kenar tipleri az" demişti; rule 7 "kenarlar aynı birkaç makaleden geliyor" diyor. Bunlar farklı kırılganlık türleri: bir düğüm 20 farklı tip kenarla ama 2 makaleden beslenebilir, ya da 20 makaleden ama tek tip kanıtla. **Bağımsız kaynak sayısı, tip çeşitliliğinin yerine geçmez.** Ayrıca bu tur, bir kuralın bayrağını temizlerken olumsuz sonucu da aynı özenle kaydetmenin gerektiğini gösterdi — aksi halde "kaynak eklemek" sadece olumlu yanı sayısını artırmak olur.

## 7. VA44 → VA168 zinciri

VA44–VA167 → **VA168: kaynak yoğunluğu kuralı tanıtıldı; hipokampus 6→9 bağımsız kaynağa çıkarıldı, kısmi sonuç `PARTIAL_MEASUREMENT` ile kaydedildi; 926 kenar/461 düğüm; matris v104**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va168_kaynak_yogunlugu.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
