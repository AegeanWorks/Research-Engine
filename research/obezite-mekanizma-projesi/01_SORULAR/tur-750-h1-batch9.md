# T750 — H1 batch-9: va366–va405 doğrulandı (345→265)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2973 (D9) | Hygiene/guidelines H1 envanteri | 80 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- va366–va405 (40 betik × 2 site = 80 site): aynı tek-satır DictReader kalıbı with-bloğuna çevrildi. HAM-referanslı/kalıp-dışı 4 aday atlandı.
- Doğrulama: hash anlık görüntüsü → transform → py_compile → koş → hash karşılaştırma. Sonuç: **40/40 OK, output-diff boş, geri alma gerekmedi.**
- Hygiene: 345 → **265** (tam −80; kümülatif 875→265, 610 site doğrulandı).

## Kalan H1 borcu
| H1a | va406+ yerel-koşulabilir betikler: aynı süreçle parti parti | 2973 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2973 |
| H1c | Kalıp-dışı open() siteleri + builtin open() (34) | 2973 |

## Kendi hatalarım
Yok — önceki partilerin protokolü aynen uygulandı; uyumsuzluk çıkmadı.
