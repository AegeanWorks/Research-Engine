# T754 — H1 loop-batch: va50–va56 for-DictReader siteleri (137→115)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2977 (D9) | Hygiene/guidelines H1 envanteri | 22 site **dönüştürüldü+doğrulandı** | 0 |

## Yapılanlar
- Envanter: kalan 137 bulgu 55 dosyada 136 site olarak loop/comprehension bağlamlarında (tamamı Path.open-varyantı).
- va50–va56 loop-başlıklı siteler (22): for X in csv.DictReader((SRC).open(ARGS)): → with (SRC).open(ARGS) as fh: + girintili for gövdesi. va54 comprehension kalıbı (rows = {x["id"]: x for x in csv.DictReader(REG.open(...))}) bu partiye girmedi.
- Doğrulama: hash → transform → py_compile → koş → hash karşılaştırma. Sonuç: **6/6 dosya OK (22 site), output-diff boş.**
- Hygiene: 137 → **115** (tam −22; kümülatif 875→115, 760 site doğrulandı).

## Kalan H1 borcu
| H1a | Kalan loop/comprehension/REG.open siteleri: bağlam-bağlam dönüşüm | 2977 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2977 |
| H1c | va44/va45/va48 geri-almaları: kök-neden incelemesi | 2977 |

## Kendi hatalarım
Yok — gövde-girinti yakalama yalnızca kısa gövdeli loop'larda uygulandı; uyumsuzluk çıkmadı.
