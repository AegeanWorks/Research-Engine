# VA49 — Yeniden bağlı grafta betweenness ve topluluklar (VA47 metrikleri güncellendi)

**Tarih:** 2026-11-22
**Sorun:** VA47'nin betweenness ve topluluk sonuçları **VA46** grafinda (1.708 düğüm, 11 bileşen) hesaplanmıştı. VA48 10 adayı bağlayıp grafi **1.813 düğümlük tek bileşene** taşıdı — dolayısıyla VA47 metrikleri **bayattı**. Bu rapor onları yeni grafta yeniden hesaplar ve karşılaştırır.
**Kural:** Ledger'a yazmaz.

**Çıktılar:**
- [`cikti/VA49-yeni-kopruler.csv`](cikti/VA49-yeni-kopruler.csv) — ilk 60, her düğümün eski/yeni sırası
- [`cikti/VA49-karsilastirma.csv`](cikti/VA49-karsilastirma.csv) — VA47 ilk 60'ının yeni sırası
- [`cikti/VA49-topluluklar.csv`](cikti/VA49-topluluklar.csv) — yeni topluluklar
- [`betik/va49_yapisal_karsilastirma.py`](betik/va49_yapisal_karsilastirma.py) — deterministik jenerator (3 çıktı bit-for-bit)

## 1. Yeni graf

| Ölçü | VA47 (eski, VA46) | VA49 (yeni, VA48) |
|---|---|---|
| Düğüm | 1.708 | **1.813** |
| Kenar | 3.638 | **4.068** |
| Bileşen | 11 | **1** |
| Topluluk | 60 (CSV'de ilk 40) | **60** |
| En büyük topluluk | 1.071 | **1.048** |
| 2. topluluk | 209 | **204** |

## 2. Yeni oluşan köprü düğümleri — asıl bulgu

**İlk 60'ta 26 düğüm VA47'de hiç yoktu** — yani yeniden-bağlama (VA48) yeni yapısal köprüler **yarattı**:

| Yeni sıra | Düğüm | Betweenness | Derece | İçerik |
|---|---|---|---|---|
| **6** | **iddia 2258** | 44.059 | 5 | **İnsan amniyotik sıvısında fruktoz plazmanın ~20 katı, sorbitol ~9 katı; fruktoz glukoz (ρ0.45) ve sorbitol (ρ0.75) ile korele** (PMID 26035307) |
| 8 | iddia 1046 | 34.285 | 6 | Sigara bırakma: sürücü değil, uzaklaştırma amplifikatörü |
| 9 | iddia 2718 | 33.162 | 7 | ACOT manipülasyon kanalı (nöronal ACOT7) |
| 10 | iddia 961 | 30.061 | 9 | Histaminerjik modül / H1-AMPK freni / MCAS |
| 11 | iddia 1399 | 24.504 | 22 | Hawkins sibling-null kohort (emzirme/sezaryen) |
| 12 | iddia 432 | 21.703 | 21 | Klimentidis türler arası obezite (C5'in eski adası) |

**En dikkat çekici:** **iddia 2258**, yani **fruktoz–poliyol yolunun insan amniyotik sıvısında doğrudan ölçümü**, yeniden bağlamadan sonra grafin **6. en merkezi köprüsü** oldu. Bu, kullanıcının orijinal odağı (fruktoz + poliyol + hipotalamus/leptin) ile en doğrudan ilişkili iddianın yapısal olarak yükseldiğini gösteriyor.

Eski adalardan gelen iddialar (432, 1399, 961, 1046) da yeni köprüler arasında — yani VA48'in yeniden bağlaması yalnızca bileşen sayısını azaltmadı, **bu iddiaları grafın merkezine taşıdı**.

## 3. Eski köprülerin akıbeti

| Düğüm | VA47 sırası | VA49 sırası | Değişim |
|---|---|---|---|
| `mek:leptin` | 1 | 1 | sabit |
| `mek:hipotalamus` | 4 | 2 | ▲2 |
| `mek:POMC-AgRP` | 3 | 3 | sabit |
| `mek:fruktoz` | 2 | 4 | ▼2 |
| `mek:inflamasyon` | 5 | 5 | sabit |
| `iddia:929` (eski gizli köprü) | 6 | 7 | ▼1 |
| `iddia:1943` (eski gizli köprü) | 9 | 14 | ▼5 |
| `mek:ER-stres` | 8 | 16 | ▼8 |

Mekanizma omurgası (leptin, hipotalamus, POMC-AgRP, fruktoz, inflamasyon) **ilk 5'te kaldı** — yeniden bağlama temel yapıyı bozmadı. VA47'nin "dereceye gizli köprüleri" (929, 1943) hâlâ yüksek ama yeni köprülerin gerisine düştüler.

## 4. Topluluk değişimi

Topluluk sayısı 60 olarak kaldı; en büyük topluluk 1.071 → **1.048**, ikinci 209 → **204**. Yalıtık adaların eklenmesi büyük toplulukları **birleştirmedi** (sayı artmadı) ama küçük bir yeniden dağılım yarattı — yeni varlık düğümleri (flegal, pfas, mcas, upf, memeli…) kendi çevrelerinde küçük kümeler oluşturdu. Detay `VA49-topluluklar.csv`'de.

## 5. Yöntem ve kısıtlar

- Brandes betweenness, deterministik sıralı komşu gezintisi + 3 ondalık yuvarlama ile hesaplandı (VA47 ile aynı yöntem → karşılaştırılabilir).
- Topluluk: deterministik etiket-yayılımı.
- Betweenness **yapısal** önemdir, mekanizma kanıtı değildir (K12g).
- §A.4: ilaç/aday adları kaynak künyesidir, öneri değildir.

## 6. VA44 → VA49 zinciri

| | katkı |
|---|---|
| VA44 | 5 iplik + 18 ortak PMID |
| VA45 | 3.482 kenarlık ağ |
| VA46 | 3.638 kenarlık tek graf |
| VA47 | yapısal analiz (ESKI graf) |
| VA48 | 10 ada bağlandı, 11→1 bileşen |
| **VA49** | **metrikler güncellendi: 26 yeni köprü, 6. sıradaki iddia 2258 = insan fruktoz/poliyol ölçümü** |

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va49_yapisal_karsilastirma.py
```

Ledger'a yazmaz; VA46 + VA48 CSV'lerinden 3 çıktıyı deterministik olarak yeniden üretir.
