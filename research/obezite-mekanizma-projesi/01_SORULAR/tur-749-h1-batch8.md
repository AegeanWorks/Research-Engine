# T749 — H1 batch-8: va326–va365 doğrulandı (423→345)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2972 (D9) | Hygiene/guidelines H1 envanteri | 78 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- va326–va365 (39 betik × 2 site = 78 site): aynı tek-satır DictReader kalıbı with-bloğuna çevrildi. HAM-referanslı/kalıp-dışı 7 aday atlandı.
- Doğrulama: hash anlık görüntüsü → transform → py_compile → koş → hash karşılaştırma. Sonuç: **39/39 OK, output-diff boş, geri alma gerekmedi.**
- Hygiene: 423 → **345** (tam −78; kümülatif 875→345, 530 site doğrulandı).

## Kalan H1 borcu
| H1a | va366+ yerel-koşulabilir betikler: aynı süreçle parti parti | 2972 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2972 |
| H1c | Kalıp-dışı open() siteleri + builtin open() (34) | 2972 |

## Kendi hatalarım
Yok — önceki partilerin protokolü aynen uygulandı; uyumsuzluk çıkmadı.
