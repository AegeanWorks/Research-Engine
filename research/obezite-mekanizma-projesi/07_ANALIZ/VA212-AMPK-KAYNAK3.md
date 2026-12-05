# VA212 — AMPK kaynakça çeşitlendi (3. tur); matris v148

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; p-AMPK artışı aktif kompleksi göstermez.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:AMPK` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (503 sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **43060730** | Derleme | **p-AMPK Thr172 ölçümü**, aktif αβγ heterotrimerini, hücresel kaynağı ve lokalizasyonu **gösteremiyor** |
| **42490903** | Derleme | **Gut–AMPK ekseni**; mikrobiyom AMPK-modüle eden metabolitlerin biyoyararlanımını artırıyor |
| **42066046** | Fare | Soğukta AMPK **Feimin**'i fosforlayıp çekirdeğe gönderiyor, PGC1α ile termogenez; obezite bunu zayıflatıyor |

Sonuç: farklı kaynak sayısı **14 → 17**; 4 kenar eklendi.

## 2. Ölçüm sınırı

43060730, serinin yöntemsel temasına dönüyor: "p-AMPK arttı" ifadesi, aktif enzim kompleksinin hangi altbirimden, hangi hücreden ve nerede olduğunu söylemiyor. Yani grafte biriken p-AMPK kayıtları, **ölçümün neyi yakaladığı** konusunda sınırlı. `PARTIAL_MEASUREMENT` olarak kaydedildi.

Bu, VA208'de MRS için, VA192'de fNIRS için sorulan sorunun AMPK versiyonu. Bir düğümün kaynak sayısı arttıkça, o kaynakların **ölçüm güvenilirliğini** de sorgulamak gerekiyor.

42066046 ise AMPK'nın termogenezdeki rolünü gösteriyor ama obezitede bu yolun **zayıfladığını** da ekliyor — "AMPK iyidir" anlatısına bir incelikli karşı kanıt daha.

## 3. Dürüst kısıt

- 43060730 ve 42490903 derleme.
- 42066046 fare; fruktoz değil soğuk/obezite.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v148

| Ölçü | VA211 | VA212 |
|---|---|---|
| Kenar | 1130 | **1134** (+4) |
| Düğüm | 615 | **618** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 88367.3 > iştah 39830.7 > hipotalamus 34817.7 > leptin 25812.0 > POMC-AgRP 17595.2 > inflamasyon 14906.7.

## 5. AIKit iç-işleyiş bulgusu

45 uygulamanın ardından, kaynak yoğunluğu kuralı üçüncü kez bir **ölçüm sınırı** kaydetti (fNIRS, MRS, AMPK). Bu bir örüntü: ne kadar çok kayıt eklenirse, ölçüm yönteminin sınırları da o kadar görünür oluyor. Graf bunları `PARTIAL_MEASUREMENT` ile tutuyor. Yani kural sadece "daha fazla kanıt" üretmiyor, aynı zamanda **kanıtın ne kadar güvenilir olduğunu** da ortaya çıkarıyor — bu ikisi ayrı boyutlar.

## 6. VA44 → VA212 zinciri

VA44–VA211 → **VA212: AMPK 14→17 kaynağa çıkarıldı (p-Thr172 ölçüm sınırı PARTIAL, gut-AMPK ekseni, obezitede zayıflayan termogenez); 1134 kenar/618 düğüm; matris v148**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va212_ampk_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
