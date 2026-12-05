# T753 — H1 batch-12: va486+ aralığı; DictReader kalıbı tükendi (138→137)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2976 (D9) | Hygiene/guidelines H1 envanteri | 1 site **dönüştürüldü+doğrulandı**; va48 geri alındı | 1 geri-alma (dürüst kayıt) |

## Yapılanlar
- va486–va525 aralığı tarandı: yalnızca 4 aday (va48/va49 eski-dönem betikleri + HAM-referanslılar). va49 (1 site) çevrildi ve hash-doğrulandı (OK).
- va48_yeniden_baglama.py: dönüşüm sonrası çıktı farkı (VA48-komponent-ozet.csv, VA48-yeniden-baglama.csv) → **geri alındı**, dosya eski halinde bırakıldı. Eski-dönem betiklerinde dönüşüm semantik olarak her zaman nötr değil (va45'te de görüldü).
- Repo-geneli tarama: DictReader tek-satır kalıbı **0 site / 0 dosya** kaldı — kalıp tükendi.

## Hygiene sayımı
- 138 → **137** (tam −1; kümülatif 875→137, 738 site doğrulandı).

## Kalan H1 borcu
| H1a | Kalıp-dışı open() siteleri (~137 bulgunun tamamı): bağlam-bağlam inceleme + tekil dönüşüm | 2976 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2976 |
| H1c | va44/va45/va48 geri-almaları: kök-neden incelemesi | 2976 |

## Kendi hatalarım
va48'de dönüşümün nötr olmadığını hash farkı yakaladı; dosyayı eski haline döndürdüm ve kalıbın tükendiğini taramayla doğruladım.
