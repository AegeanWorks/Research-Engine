# T742 — H1 batch-1: va100–va105 with-dönüşümü doğrulandı (875→863)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2964, 2965 (D9) | Hygiene/guidelines H1 envanteri | 12 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- Kalıp envanteri: repo genelinde list(csv.DictReader(Path.open())) tek-satır kalıbı 807 site / 410 dosya; builtin open() 34 site.
- Batch-1 (va100–va105, 12 site): her biri with-bloğuna çevrildi; script yeniden koşuldu; cikti CSV hash'leri öncesiyle **birebir aynı** (va100: cfc4ab35/b7b1f705/5ff13514; va101-105 output-diff []).
- Hygiene: 875 → **863** (tam −12). Guidelines Code structure aynı açıyla düşer.

## Neden toplu yapılmadı
- 409 dosya daha aynı kalıpta ama her biri için koş+hash doğrulaması gerekir; HAM-bağımlı betikler (XPT yok) hiç koşulamaz. Kör codemod provenance'ı bozar.
- Süreç: transform → py_compile → koş → hash karşılaştır → uyumsuzlukta git checkout. Bu partide 6/6 OK, geri alma gerekmedi.

## Kalan H1 borcu
| H1a | va106+ yerel-koşulabilir betikler: parti parti aynı süreç (409 dosya adayı) | 2964 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası (kontrol K1 ile bağlantılı) | 2964 |
| H1c | Kalıp-dışı open() siteleri (807 dışı ~68 + builtin 34) | 2965 |

## Kendi hatalarım
Yok — batch-1'de her dosyada hash doğrulaması yaptım; uyumsuzluk çıkmadı.
