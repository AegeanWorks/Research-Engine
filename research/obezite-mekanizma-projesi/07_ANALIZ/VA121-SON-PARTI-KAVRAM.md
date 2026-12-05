# VA121 — Atıf katmanı sona erdi; ChREBP/FGF21/ürik asit düğümleri; matris v57

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; eşleşmeyen doğrulamaya zorla kenar eklenmez.

## 1. Son atıf partisi

VA111'de okunan 133 atıf eserinden PMID'li ve doğrulanmamış **7** tanesi kalmıştı. Tamamı EPMC core abstract ile doğrulandı:

- **4'ü bağlandı:** 31126118 (ketojenik diyet → tokluk/ghrelin), 30576726 (sebze resimli hafıza oyunu → çocuk yem alımı), 29056518 (çizgi filmde ürün yerleştirme → atıştırmalık seçimi), 40478896 (yemek görseliyle fNIRS kortikal aktivite → yeni `mek:fNIRS`).
- **3'ü bağlanmadı:** 42221942 (eklenmiş şeker — fruktoz'a özgü değil), 38904956 (vitamin A5/X), 28698018 (semiopoiesis). Doğrulandılar ama haritada karşılıkları yok; `connected=0` olarak kaydedildi.

**54 atıf eserinin PMID'si yok** — bunlar EPMC ile doğrulanamaz. Dolayısıyla atıf katmanı bu noktada **kapsam sınırına** ulaştı: 133'ün 65'i PMID'li, 58'i doğrulandı, geri kalanı erişilemez. Bu bir yokluk kanıtı değil.

## 2. Kavram envanteri: adlandırılmamış çekirdekler

478 kenarlık grafiğin düğüm listesi tarandı. Fruktoz mekanizmasının merkezî aktörleri **düğüm değildi**:

| Kavram | Durum | Dayanak |
|---|---|---|
| **ChREBP** | ✅ eklendi | VA120 tam metinleri 28123933, 33812993, 36413406 |
| **FGF21** | ✅ eklendi | 28123933: ChREBP-aracılı FGF21 salgısı |
| **ürik asit** | ✅ eklendi | 25496265, 34619074 doğrulanmış özetler |
| **fNIRS** | ✅ eklendi | 40478896 |
| **KHK / poliyol** | ❌ hâlâ yok | Doğrudan tam metin alıntısı bulunamadı |
| SREBP / ACC / DNL / G6PC | ❌ hâlâ yok | VA120 özetlerinde geçiyor, ayrı düğüm yok |

Bu, VA114'teki "poliyol düğümü yok" bulgusunun devamı: proje adındaki **poliyol** kavramı hâlâ haritada temsil edilmiyor. `mek:endojen_fruktoz_yolu` var ama KHK (ketoheksokinaz) düğümü yok — doğrudan kanıt bulunmadan eklenmedi.

## 3. Graf ve matris v57

| Ölçü | VA120 | VA121 |
|---|---|---|
| Kenar | 478 | **493** (+15) |
| Düğüm | 276 | **284** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 20402.3 > leptin 8570.3 > hipotalamus 8496.8 > POMC-AgRP 7257.1 > **iştah 5096.1** > iddia2263 5064.6. İştah düğümü ilk kez iddia2263'ü geçti — son atıf partisindeki üç davranış çalışması ve yeni kavram köprüleriyle.

## 4. Dürüst kısıt

- 54 PMID'siz eser doğrulanamadı; bu bir kapsam sınırı, yokluk değil.
- 3 doğrulanmış eser eşleşmeyen konu nedeniyle bağlanmadı.
- KHK/poliyol boşluğu bilinçli olarak korundu; uydurma düğüm yok.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA121 zinciri

VA44–VA120 → **VA121: atıf katmanı kapsam sınırına ulaştı; 4 yeni davranış/fNIRS bağlantısı; ChREBP, FGF21, ürik asit düğümleri eklendi; KHK/poliyol boşluğu açıkça korundu; 493 kenar/284 düğüm; matris v57**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va121_son_parti_ve_kavram.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
