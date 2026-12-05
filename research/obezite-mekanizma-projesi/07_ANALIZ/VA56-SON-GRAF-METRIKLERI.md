# VA56 — Nihai (VA55-temizli) grafin yapısal metrikleri yeniden hesaplandı

**Tarih:** 2026-11-22
**Soru:** VA49'unki de dahil olmak üzere önceki betweenness/topluluk sıraları, VA51/VA53/VA54/VA55'te kaldırılan yüzlerce kenardan **önceye** aitti. Nihai 1.808 düğümlük graf için yeniden hesap gerekliydi.
**Kural:** Ledger'a yazmaz; tüm temizlik CSV'lerini tek bir kanonik graf kurucusunda birleştirir.

**Çıktılar:** `VA56-son-kopruler.csv`, `VA56-son-topluluklar.csv`, `VA56-karsilastirma.csv`; jenerator `betik/va56_son_graf_metrikleri.py` (3 çıktı bit-for-bit deterministik).

## 1. Nihai graf

| Ölçü | VA49 (eski) | VA56 (nihai) |
|---|---|---|
| Düğüm | 1.813 | **1.815** |
| Kenar | 4.068 | **3.615** (−453 birikmiş artefakt) |
| Bileşen | 1 | **8** (1.808 + 7 boşluk düğümü) |
| Topluluk | 60 | **90** |
| En büyük topluluk | 1.048 | **878** |

**Yorum:** artefakt temizliği grafi **belirgin biçimde parçaladı** — topluluk sayısı %50 arttı, en büyük topluluk %16 küçüldü. Yani önceki "tek bileşen / dev topluluk" görüntüsünün önemli bir kısmı sahte kelime kenarlarından kaynaklıymış.

## 2. Yeniden hesaplanan betweenness (ilk 10)

| Sıra | Düğüm | Betweenness | Derece | VA49 | VA51 | VA53 |
|---|---|---|---|---|---|---|
| 1 | mek:leptin | 752.672 | 676 | 1 | 1 | 1 |
| 2 | mek:fruktoz | 553.554 | 579 | 4 | 2 | 2 |
| 3 | mek:POMC-AgRP | 517.757 | 391 | 3 | 4 | 3 |
| 4 | mek:hipotalamus | 359.956 | 383 | 2 | 3 | 4 |
| 5 | mek:inflamasyon | 67.061 | 101 | 5 | 5 | 5 |
| 6 | **iddia:2258** | 37.666 | 4 | 6 | 6 | 6 |
| 7 | iddia:929 | 36.829 | 3 | 7 | 7 | 7 |
| 8 | iddia:1046 | 34.882 | 6 | 8 | 8 | 8 |
| **9** | **katman:ACOT** | **34.240** | **7** | — | — | — |
| 10 | iddia:2718 | 32.204 | 4 | 9 | 9 | 9 |

### Yeni köprü: `katman:ACOT` (9. sıra)

Önceki hiçbir sıralamada yoktu. Komşuları: `iddia:2717–2721` (ACOT katmanının 5 iddiası) + `PMID:41303478` (ghrelin derlemesi) + `PMID:41977424` (D/sirkadiyen derlemesi). Yani ACOT iddialarının ana grafa **tek kalıcı çıkışı bu katman düğümü** — temizlik sırasında doğrudan mekanizma kenarları kaldırılınca katman düğümü yapısal köprüye dönüştü. Bu, "katman" düğümlerinin de (iddia/PMID/mekanizma kadar) köprü olabileceğini gösteren ilk örnek.

**Dayanıklı köprüler:** ilk 8 sıra temizlik boyunca sabit kaldı. **iddia 2258 (insan amniyotik fruktoz/sorbitol ölçümü) 6. sırada** — beş temizlik turuna rağmen yerini korudu. İnsan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık**; temizlik sahte bağlantıları yok etti, gerçek boşluğu değiştirmedi.

## 3. Dürüst kısıtlar

- 1.815 düğümün 1.808'i ana bileşende; 7 boşluk düğümü karakterize edilmiş ama bilinçli olarak bağlanmamış.
- 90 topluluğun yalnızca ilk 40'ı CSV'de; etiket-yayılımı deterministik ama tek yöntem.
- Betweenness yapısal önemdir, mekanizma kanıtı değildir (K12g). §A.4 korundu.

## 4. VA44 → VA56 zinciri

VA44 iplikler → VA45 ağ → VA46 birleşik graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51–VA55 beş aşamalı artefakt temizliği → **VA56 nihai grafın metrikleri: 3.615 kenar, 8 bileşen, 90 topluluk, yeni köprü katman:ACOT, dayanıklı köprü iddia 2258**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va56_son_graf_metrikleri.py
```

Ledger'a yazmaz; tüm temizlik CSV'lerinden 3 çıktıyı deterministik olarak yeniden üretir.
