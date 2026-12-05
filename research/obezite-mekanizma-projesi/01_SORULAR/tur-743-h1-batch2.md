# T743 — H1 batch-2: va106–va125 doğrulandı (863→823)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2966 (D9) | Hygiene/guidelines H1 envanteri | 40 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- va106–va125 (20 betik × 2 site = 40 site): T742'deki aynı tek-satır DictReader kalıbı with-bloğuna çevrildi.
- Doğrulama protokolü: cikti CSV hash anlık görüntüsü → transform → py_compile → betik koşumu → hash karşılaştırma. Sonuç: **20/20 OK, output-diff boş, geri alma gerekmedi.**
- Hygiene bulgusu: 863 → **823** (tam −40).

## Kalan H1 borcu
| H1a | va126+ yerel-koşulabilir betikler: aynı süreçle parti parti (aday ~389 dosya) | 2966 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2966 |
| H1c | Kalıp-dışı open() siteleri (~68) + builtin open() (34) | 2966 |

## Kendi hatalarım
Yok — batch-1 protokolü aynen uygulandı; uyumsuzluk çıkmadı.
