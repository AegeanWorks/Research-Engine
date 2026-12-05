# VA145 — CBF çelişkisi çözüldü: kayıt yokluğu dergi yayımlıdır; matris v81

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; kayıt yokluğu ≠ sonuç yokluğu.

## 1. Çelişki

`mek:CBF`, VA144'ün çelişki denetiminde 2 pozitif + 1 absans tipi taşıyordu:

- **NCT01808846 → CBF** `REGISTERED_NO_RESULTS` (VA115): kayıtta birincil sonuç "glukoz yüklemesine serebral kan akımı yanıtı" olarak yazılmış, sonuç post edilmemiş.
- **PMID 27207544 → CBF** `FULLTEXT_VERIFIED` (VA119): aynı protokolden türetilen yayında hipotalamik CBF ölçülmüş.

Çözüm: sonuçlar **registry'ye değil dergiye** konmuş. Yani VA115'in `REGISTERED_NO_RESULTS` kenarı yanlış değil, ama **kapsamı yanıltıcı** — "sonuç yok" gibi okunabiliyor. `VA145-cozum.csv` içinde iki iddia ve çözüm yan yana yazıldı; eski kenar silinmedi.

## 2. Yeni insan CBF protokolleri

| PMID | Tür | Bulgular |
|---|---|---|
| **35491674** | **İNSAN, n=68** | 75 g sükroz; plazma FGF21 0/15/30/120 dk; **ASL-MRI ile CBF**; yüksek FGF21 → striatumda düşük kan akımı (β=-7.63, p=0.03) |
| **42323164** | **İNSAN, n=30** | Randomize crossover: sükroz vs sukraloz/stevia/alluloz/monk fruit; **ASL CBF** öncesi/sonrası |
| 37202148 | Derleme | Çocuk/ergen obezite ve MetS'te beyin yapısı, reward ve bilişsel kontrol |

`mek:CBF → mek:FGF21` köprüsü 35491674'ten kuruldu. Bu, CBF düğümünü yalnızca glukoz/sükroz yanıtına değil, **hormonal sinyale** de bağlıyor.

⚠ 35491674 ve 42323164'te ölçülen şeker **sükroz** (glukoz+fruktoz); saf fruktoz kolu yok. 42017287 (insan OGTT+fMRI glukagon) doğrulandı ama karşılık düğüm olmadığı için bağlanmadı.

## 3. Graf ve matris v81

| Ölçü | VA144 | VA145 |
|---|---|---|
| Kenar | 764 | **773** (+9) |
| Düğüm | 390 | **392** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 36433.9 > leptin 14944.7 > hipotalamus 14484.4 > iştah 12787.1 > POMC-AgRP 10596.1 > iddia2263 6687.5.

## 4. AIKit iç-işleyiş bulgusu

VA115'te `REGISTERED_NO_RESULTS` kenarını "sonuç post edilmemiş" diye doğru kaydetmiştik; VA145 bunun **yayın yeri artefaktı** olduğunu gösterdi. İki doğru kayıt çelişiyor görünebilir; hatayı kenarda değil **yorumda** aramak gerekiyor. Çelişki kuralı ikinci kez çalıştı ve bir absans kenarının anlamını daralttı.

## 5. VA44 → VA145 zinciri

VA44–VA144 → **VA145: CBF çelişkisi çözüldü, iki insan ASL-CBF protokolü eklendi; 773 kenar/392 düğüm; matris v81**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va145_cbf_celiski.py
```

Ledger'a yazmaz; 6 çıktıyı deterministik olarak yeniden üretir.
