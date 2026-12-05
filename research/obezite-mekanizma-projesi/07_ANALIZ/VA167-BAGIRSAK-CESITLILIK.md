# VA167 — Bağırsak–beyin düğümü çeşitlendi; matris v103

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; zaman tasarımı olan kaynak, tip çeşitliliği kırar.

## 1. Hedef

Altıncı kural dördüncü ve son uygulamasında `mek:bagirsak_beyin_ekseni`'ni (24 kenar, **3 tip**: `ANIMAL_MECHANISM`, `EVIDENCE_LINK`, `REVIEW_LINK`) hedef aldı. Üç kayıt EPMC core abstract ile doğrulandı; hepsinin **açık zaman tasarımı** var:

| PMID | Tür | Bulgular |
|---|---|---|
| **42997298** | Fare | HFD **8 hafta** + son **4 hafta** müdahale; s-Siglec-9 + egzersiz, depresif davranış ve bağırsak–beyin değişimi, birincil mikroglia |
| **43034441** | Sistematik derleme | GLP-1/GLP-2'nin **besli / aç / uzun açlık** durumlarındaki etkileri, insan ve hayvan kanıtı ayrımı |
| **42380611** | Fare | **7 hafta** glifosat maruziyeti; mikrobiyota, bariyer, davranış; mikrobiyota transferi ile nedensellik |

Sonuç: düğüm `TEMPORAL_CONTEXT` kazandı, tip sayısı **3 → 4** oldu; kuralın bayrağı temizlendi. **6 kenar** eklendi (3 zaman + 3 kanıt); dedup tekrarları filtreledi.

## 2. Bir ret daha

Üç kaydın tam metni bu turda okunmadı; bu nedenle `FULLTEXT_VERIFIED` eklenmedi. Core abstract, yalnızca **zaman tasarımının varlığını** doğrulamak için kullanıldı — fazlası iddia edilmedi. VA166'daki SORDINO ret kararıyla aynı disiplin.

## 3. Graf ve matris v103

| Ölçü | VA166 | VA167 |
|---|---|---|
| Kenar | 915 | **921** (+6) |
| Düğüm | 455 | **458** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 48621.1 > iştah 24461.6 > hipotalamus 19020.4 > leptin 17475.4 > POMC-AgRP 12904.9 > inflamasyon 9542.0.

## 4. Altı kuralın kapanışı

| # | Kural | Bayrağı temizledi mi? | Ders |
|---|---|---|---|
| 1 | Düşük derece (VA137–143) | Evet | Az literatür ≠ yok literatür |
| 2 | Çelişki çiftleri (VA144–150) | Evet | Çelişki çoğu zaman kapsam farkı |
| 3 | Zayıf kanıt merkezleri (VA151–159) | **Hayır** | Sabit nokta: eklenen kenar bayrağı hiç temizlemedi |
| 4 | Doğrulanmamış ilişki çiftleri (VA160–161) | Kısmen | Kalan 14'ü meşru hipotezdi; temizlememek doğruydu |
| 5 | Zaman boşluğu (VA162–163) | Evet | Bayrak ve eklenen kenar aynı dilde olmalı |
| 6 | Kanıt tek-tipliliği (VA164–167) | Evet | Derece/tip/şekil, kanıtın *konusunu* ölçmez |

Altı kuralın tamamı uygulandı. Ortak tema: **grafın görünümü ile kanıtın gerçeği arasındaki uçurum** — yoğun ama dar, bayraklı ama haklı, temizlenebilir ama temizlenmemeli.

## 5. Dürüst kısıt

- 42997298 ve 42380611 HFD/glifosat modelleri; doğrudan fruktoz yüklemesi değil.
- 43034441 derleme; GLP-1/GLP-2 bağırsak kaynaklı sinyal, fruktoz spesifik değil.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA167 zinciri

VA44–VA166 → **VA167: bağırsak–beyin 3→4 kenar tipine çıkarıldı (8+4 hafta, besli/aç/aglik, 7 hafta); altı keşif kuralının tamamı tamamlandı; 921 kenar/458 düğüm; matris v103**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va167_bagirsak_cesitlilik.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
