# T758 — H1 final batch: comprehension siteleri (19→5); va75 geri alındı

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2981 (D9) | Hygiene/guidelines H1 envanteri | 14 site **dönüştürüldü+doğrulandı**; va75 geri alındı | 1 geri-alma (dürüst kayıt) |

## Yapılanlar
- va45: bu turda eşleşme bulunamadı — T757'de zaten dönüştürüldüğü için beklenen durum (çift dönüşüm yok).
- Comprehension siteleri (va52/53/55 REG.open tek-satır + va54 _csv loop'ları): with-dönüşümü + koş+hash doğrulama OK (9 betik, 14 site).
- va75_alias_cozum: nested set-comprehension sitesinde dönüşüm çıktı farkı üretti (VA75-elle-hakem/uyusmazlik/yapi) → geri alındı, eski halinde bırakıldı. Nested bağlam dönüşümü semantik olarak nötr değil; ayrı inceleme ister.
- Hygiene: 19 → **5** (kümülatif 875→5, 865 site doğrulandı).

## Kalan H1 borcu
| H1a | va75 nested-comprehension kök-nedeni | 2981 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2981 |
| H1c | Son kalıp-dışı siteler (5 bulgunun kalanı) | 2981 |

## Kendi hatalarım
va75'te nested comprehension'ı tek-satır assignment sayıp dönüştürdüm; hash farkı yakaladı ve dosya geri alındı. Kalan 5 bulgu için bireysel bağlam incelemesi gerekir.
