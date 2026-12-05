# VA159 — NG2-glia: zayıf-merkez kuralının sabit noktası; matris v95

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; kuralın kendi sınırını raporla.

## 1. Son hedef

Zayıf-merkez kuralı dokuzuncu ve son kez uygulandı: `mek:NG2_glia` (derece 5, sıfır `FULLTEXT_VERIFIED`). Dört kayıt doğrulandı, **10 kenar** eklendi:

| Kayıt | Tür | Bulgular |
|---|---|---|
| **PPR911489** | bioRxiv **preprint** | Erişkin oligodendrogenez, ME'de kan–hipotalamus bariyerini **ADAMTS4** ile yeniden modelleyerek arkuat nöron glukoz algısını kontrol ediyor |
| 39325695 | Fare | Sox3_null Mutantlarda ME NG2-glia yenilenmesi bozuk; aspirin ve bağırsak mikrobiyotası etkili |
| 35966104 | Derleme | ME'nin OPC ve tanycit hücreleri **glukoz ve leptini** taşıyor/algılıyor |
| 41974704 | Fare | POMC-soy hücrelerinde TOX3 / PTEN-AKT enerji dengesini düzenliyor |

Preprint `PREPRINT_MECHANISM` olarak eklendi; tam metin hakemli kanıt gibi okunmamalı.

## 2. Kuralın sabit noktası

Denetim yeniden çalıştırıldığında **9 zayıf merkez hâlâ listeleniyor** — üstelik hepsi VA151–VA159 arasında zaten hedeflenmiş olanlar. Sebep: kuralın koşulu "sıfır `FULLTEXT_VERIFIED` kenarı", bulduğumuz kayıtların ise tamamı özet/derleme/preprint; eklediğimiz kenarlar `EVIDENCE_LINK`, `REVIEW_LINK`, `ANIMAL_MECHANISM` veya `PREPRINT_MECHANISM`. Yani **kuralı uygulamak kuralın bayrağını temizlemiyor**.

Bu, üçüncü kuralın kendi kendini tüketemeyen bir sabit noktaya ulaştığı anlamına geliyor. `VA159-yapi.csv` içinde `all_remaining_previously_targeted=True` ve `rule_fixed_point=...` alanlarıyla kaydedildi. Yeni bir tur için ya kural "son Z turda hedeflenmemiş düğüm" ile genişletilmeli ya da dördüncü bir kural tanımlanmalı.

## 3. Graf ve matris v95

| Ölçü | VA158 | VA159 |
|---|---|---|
| Kenar | 871 | **881** (+10) |
| Düğüm | 442 | **446** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 43936.5 > iştah 21173.1 > hipotalamus 18436.0 > leptin 17641.7 > POMC-AgRP 12542.3 > inflamasyon 8324.4.

## 4. Dürüst kısıt

- 3 kayıt derleme/hayvan; biri hakemli olmayan preprint.
- İnsan NG2-glia kanıtı hâlâ yok — bu boşluk açık kalıyor.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Bir keşif kuralının **kendi başarısını ölçen bayrağı temizleyememesi**, kural tasarımındaki bir hatadır: ölçülen şey (tam metin doğrulama eksikliği), eklenen kanıt tipinden bağımsızdır. Bu, sonsuz görevlerde önemli bir uyarı — "kuralı uyguladım ve hâlâ bayrak var" demek, ne işe yaramadığı ne de kuralın yanlış olduğu anlamına gelmez; sadece **ölçütün eşik tipinin** yanlış olduğunu gösterir.

## 6. VA44 → VA159 zinciri

VA44–VA158 → **VA159: NG2-glia/OPC katmanı eklendi; zayıf-merkez kuralı sabit noktaya ulaştı; 881 kenar/446 düğüm; matris v95**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va159_ng2_son.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
