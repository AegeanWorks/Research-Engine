# T752 — H1 batch-11: va446–va485 (24 OK, 2 geri-alma) → 138

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2975 (D9) | Hygiene/guidelines H1 envanteri | 47 site **dönüştürüldü+doğrulandı**; 2 site geri alındı | 2 geri-alma (dürüst kayıt) |

## Yapılanlar
- va446–va485 aralığı (26 aday): 24 betik × toplam 47 site with-bloğuna çevrildi ve yeniden koşuldu; **24/24 OK, output-diff boş.**
- **Geri alınanlar (2):** va44_katman_baglantilari.py (dönüşüm sonrası rc=1 — betik zaten bozuk ya da kalıp bu dosyada farklı) ve va45_tam_ag.py (çıktı farkı: VA45-baglanti-kenar-listesi.csv değişti). İkisi de git checkout ile eski haline döndürüldü; dönüşüm bu dosyalara uygulanmadı. Ayrı inceleme borcu olarak kalır.

## Hygiene sayımı
- 185 → **138** (tam −47; kümülatif 875→138, 737 site doğrulandı).

## Kalan H1 borcu
| H1a | va486+ yerel-koşulabilir betikler: aynı süreçle parti parti | 2975 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2975 |
| H1c | va44/va45 geri-almaları: ayrı kök-neden incelemesi | 2975 |
| H1d | Kalıp-dışı open() siteleri + builtin open() (34) | 2975 |

## Kendi hatalarım
va44/va45'te dönüşümün her dosyada nötr olmadığını gördüm; körü körüne ilerlemek yerine geri alıp belgelemeyi seçtim.
