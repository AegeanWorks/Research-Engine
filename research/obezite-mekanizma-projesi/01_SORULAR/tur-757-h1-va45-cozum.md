# T757 — H1 va45 kök-nedeni çözüldü; comprehension siteleri (24→19)

#hijyen #codemod #VA45

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2980 (D9) | va45 geri-alması + comprehension siteleri | va45 **çözüldü+doğrulandı**; 4 comprehension **doğrulandı** | 0 |

## va45 teşhisi
- Varsayılan ortamda ardışık iki koşum ham+sorted hash'te farklı → içerik set-iterasyonuna duyarlı.
- PYTHONHASHSEED=0 altında iki koşum **birebir aynı** (ham+sorted) → nondeterminizm hash-seed kaynaklı, dönüşüm kaynaklı değil.
- Dönüşüm (1 site) seed-sabit koşuyla doğrulandı: pre/post hash eşit. Betik artık with-bloklu; çıktı üretimi seed'e duyarlı olmaya devam eder (bu, betiğin kendi özelliği; dönüşüm bunu değiştirmez).

## Yapılanlar
- va45_tam_ag.py: 1 site with-dönüşümü, seed-sabit doğrulama OK.
- va52/va53/va54/va55 comprehension siteleri (REG.open): with-dönüşümü, her betik koş+hash karşılaştırma OK (4 site).
- Hygiene: 24 → **19** (kümülatif 875→19, 851 site doğrulandı).

## Kalan H1 borcu
| H1a | va54 _csv loop siteleri + kalan loop/comprehension artıkları | 2980 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2980 |
| H1c | Kalıp-dışı son siteler (19 bulgunun kalanı) | 2980 |

## Kendi hatalarım
T756'da va45'i "sorted bile eşleşmedi" diye açık bırakmıştım; kök neden seed duyarlılığıymış — teşhis koşusunu eksik yapmışım. Bu turda seed-sabit koşuyla doğruladım.
