# T759 — H1 son siteler: hygiene 5→0 (kümülatif 875→0)

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2982 (D9) | Hygiene/guidelines H1 envanteri | Son 5 bulgu **giderildi** | 0 |

## Yapılanlar
- va352_tanycit_kaynak (2 site): standart with-dönüşümü, hash-doğrulandı.
- va56_son_graf_metrikleri:124 silent-except daraltıldı: except (KeyError, AttributeError) + gerekçe yorumu. Beklenmeyen hatalar artık yutulmaz (davranış: bozuk satır atlama korundu, sessizlik kaldırıldı).
- va75_alias_cozum: kök neden — iç içe set-comprehension tek-satır dönüşümü (batch-13 genel regex'i) cümleyi yanlış yeniden kuruyordu. Düzeltme: with-bloğu + önceden hesaplanmış cmp_edge_set kümesi; cmp_rows aynı semantikle. Doğrulama: compile+koş+hash birebir.
- Hygiene: 5 → **0** ([OK] No hygiene findings). Kümülatif: 875→0, 870 site doğrulandı.

## Kalan H1 borcu
| H1b | HAM-bağımlı betikler: veri edinimi sonrası (bulgu yok; betikler zaten taranabilir durumda değilse bulgu da üretmez) | 2982 |

## Kendi hatalarım
Batch-13'te va75'in nested sitesini genel regex ile dönüştürüp çıktı farkını dönüşüm hatası saymıştım; kök neden regex'in iç-içe parantezi yanlış bölmesiydi. Bu turda siteyi elle, bağlamına bakarak dönüştürdüm.

## Ek: guidelines kapısı engeli (aynı oturumda keşfedildi)
- aikit check: hygiene PASS, secrets PASS, test PASS; guidelines FAIL yalnızca stale codebase_map (Kod yapısı bileşeni temiz: 0 bulgu).
- update-kb, kök knowledge belgeleri eksik olduğu için (kök ağaçta sürmekte olan iş) proje haritasını güncellemeden abort ediyor; proje içinde artık knowledge/ dizini bıraktı (temizlendi). Harita tazeleme, kök KB kapısı düzelene dek araç tarafından engelleniyor — proje tarafından düzeltilemez (kök ağaca dokunulmadı).
- Bu yüzden guidelines kapısı: tek kalan bulgu stale-map; kök KB onarımı sonrası update-kb tek komutla kapatır.
