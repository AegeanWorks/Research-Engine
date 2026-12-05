# T747 — H1 batch-6: va246–va285 doğrulandı (583→503)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2970 (D9) | Hygiene/guidelines H1 envanteri | 80 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- va246–va285 (40 betik × 2 site = 80 site): aynı tek-satır DictReader kalıbı with-bloğuna çevrildi. HAM-referanslı adaylar (va25x/va26b/va27 ailesi) atlandı.
- Doğrulama: hash anlık görüntüsü → transform → py_compile → koş → hash karşılaştırma. Sonuç: **40/40 OK, output-diff boş, geri alma gerekmedi.**
- Hygiene: 583 → **503** (tam −80; kümülatif 875→503, 372 site doğrulandı).

## Kalan H1 borcu
| H1a | va286+ yerel-koşulabilir betikler: aynı süreçle parti parti | 2970 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2970 |
| H1c | Kalıp-dışı open() siteleri + builtin open() (34) | 2970 |

## Kendi hatalarım
Yok — önceki partilerin protokolü aynen uygulandı; uyumsuzluk çıkmadı.
