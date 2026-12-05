# T751 — H1 batch-10: va406–va445 doğrulandı (265→185)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2974 (D9) | Hygiene/guidelines H1 envanteri | 80 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- va406–va445 (40 betik × 2 site = 80 site): aynı tek-satır DictReader kalıbı with-bloğuna çevrildi. HAM-referanslı/kalıp-dışı 5 aday atlandı.
- Doğrulama: hash anlık görüntüsü → transform → py_compile → koş → hash karşılaştırma. Sonuç: **40/40 OK, output-diff boş, geri alma gerekmedi.**
- Hygiene: 265 → **185** (tam −80; kümülatif 875→185, 690 site doğrulandı).

## Kalan H1 borcu
| H1a | va446+ yerel-koşulabilir betikler: aynı süreçle parti parti | 2974 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2974 |
| H1c | Kalıp-dışı open() siteleri + builtin open() (34) | 2974 |

## Kendi hatalarım
Yok — önceki partilerin protokolü aynen uygulandı; uyumsuzluk çıkmadı.
