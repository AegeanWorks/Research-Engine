# T748 — H1 batch-7: va286–va325 doğrulandı (503→423)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2971 (D9) | Hygiene/guidelines H1 envanteri | 80 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- va286–va325 (40 betik × 2 site = 80 site): aynı tek-satır DictReader kalıbı with-bloğuna çevrildi. HAM-referanslı adaylar atlandı.
- Doğrulama: hash anlık görüntüsü → transform → py_compile → koş → hash karşılaştırma. Sonuç: **40/40 OK, output-diff boş, geri alma gerekmedi.**
- Hygiene: 503 → **423** (tam −80; kümülatif 875→423, 452 site doğrulandı).

## Kalan H1 borcu
| H1a | va326+ yerel-koşulabilir betikler: aynı süreçle parti parti | 2971 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2971 |
| H1c | Kalıp-dışı open() siteleri + builtin open() (34) | 2971 |

## Kendi hatalarım
Yok — önceki partilerin protokolü aynen uygulandı; uyumsuzluk çıkmadı.
