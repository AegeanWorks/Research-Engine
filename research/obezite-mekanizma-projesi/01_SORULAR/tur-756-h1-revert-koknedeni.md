# T756 — H1 geri-almaları kök-nedeni: va44/va97 kodlama, va48 sıralama, va45 açık

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2979 (D9) | va44/va45/va48/va97 geri-almaları | 3 dosya **dönüştürüldü+doğrulandı**; va45 açık | 0 |

## Teşhis sonuçları
- va44_katman_baglantilari / va97_malonyl_kavsagi: dönüşüm öncesi de rc=1 — neden: Windows charmap konsola →/↓ yazamıyor (UnicodeEncodeError). PYTHONIOENCODING=utf-8 ile rc=0. Dönüşüm bu ortamla doğrulandı: va44 1 site, va97 2 site, hash birebir.
- va48_yeniden_baglama: iki ardışık koşum deterministik; dönüşüm sonrası çıktı taze-koşum anlık görüntüsüyle sıralı-içerik eşitliğiyle doğrulandı (2 site). Eski revert farkı, commit'li çıktının eski bir koşuma ait olmasındandı (bayat çıktı), dönüşümden değil.
- va45_tam_ag: ardışık koşumlar arasında bile hash değişiyor (nondeterministik) ve dönüşüm sonrası sıralı içerik de eşleşmedi → geri alındı, eski halinde bırakıldı. Kök neden (muhtemelen set-iterasyonuna bağlı içerik seçimi) ayrı inceleme ister.

## Hygiene sayımı
- 29 → **24** (tam −5; kümülatif 875→24, 851 site doğrulandı).

## Kalan H1 borcu
| H1a | va45 kök-nedeni (nondeterministik içerik seçimi) | 2979 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2979 |
| H1c | Kalan kalıp-dışı/builtin siteler (24 bulgunun geri kalanı) | 2979 |

## Kendi hatalarım
Batch-11/13'teki va44 rc=1'i dönüşüme bağlamıştım; kök neden ortam kodlaması çıktı. Teşhis koşuları (utf8) olmadan dönüşüm doğrulanamazdı.
