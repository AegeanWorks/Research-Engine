# VA184 — CB1 düğümü kaynakça çeşitlendi; matris v120

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; obezite olması, yeme davranışı bozukluğu demek değil.

## 1. Hedef

Denetim yeniden çalıştırıldı; `mek:CB1` hâlâ 7 kaynaklıydı. Dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42662580** | **İnsan, n=41** | [¹⁸F]FMPEP-d2 PET ile CB1 reseptör kullanılabilirliği; yüksek CB1 → güçlü **food-cue ödül yanıtı** ve zayıf **inhibitif kontrol** |
| **42196303** | Zebra balığı | MC4R obezite modelinde biaslı CB1 sinyali, kilo kaybı ve ödül davranışı azalması |
| **41957643** | Fare | CB1 reseptörleri **OPC farklılaşmasını** sürüyor — CB1 ile NG2-glia düğümleri arasında köprü |
| **42004545** | Fare p62 KO | **Geç başlamalı obezite ama hiperfaji yok**, beyin CB1 proteini değişmemiş; hipotalamik ERK1/2 hafif zayıflamış |

Sonuç: farklı kaynak sayısı **7 → 11**; 6 kenar eklendi.

## 2. Hiperfajisiz obezite

42004545 bu serinin en ilginç **kısmi sonuçlarından** biri: p62 KO fareler obez oluyor ama **daha fazla yemiyorlar** ve CB1 proteini değişmiyor. Yani "CB1 → iştah → obezite" zinciri bu modelde geçerli değil; obezite düşük aktivite ve başka mekanizmalarla gelişiyor. `PARTIAL_MEASUREMENT` olarak kaydedildi — pozitif obezite fenotipini abartmadan, CB1–yeme bağlantısının sınırını da tutuyor.

Buna karşıt olarak 42662580 insanlarda CB1'in ödül ve inhibitif kontrolle ilişkisini doğrudan gösteriyor. İki kaynak birlikte okunduğunda: CB1 iştahı **her zaman** değil, **ödül/kontrol bağlamında** etkiliyor.

## 3. Graf ve matris v120

| Ölçü | VA183 | VA184 |
|---|---|---|
| Kenar | 1019 | **1025** (+6) |
| Düğüm | 527 | **531** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 67210.8 > iştah 30764.3 > hipotalamus 24489.5 > leptin 20845.4 > POMC-AgRP 15035.9 > inflamasyon 11833.9.

## 4. Dürüst kısıt

- 42196303 hayvan modeli ve ilaç benzeri bileşik — §A.4 uyarınca **tedavi önerisi değil**, mekanizma kanıtı.
- 41957643 miyelin onarımı bağlamında; fruktoz/metabolik sendrom değil.
- 42662580 sağlıklı erkekler; obezite hastası değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, VA183'teki "azalan getiri" uyarısını kısmen yalanladı: CB1 düğümü hem **insan birincil** veri (PET+fMRI) hem de merkezî iddiaya doğrudan dokunan bir **karşı kanıt** (hiperfajisiz obezite) kazandı. Yani düşük kaynaklı bir düğüm hâlâ yüksek değerli kanıt üretebilir. Azalan getiri bir eğilimdir, kural değil; her tur yeniden denetlenmelidir.

## 6. VA44 → VA184 zinciri

VA44–VA183 → **VA184: CB1 7→11 kaynağa çıkarıldı (insan PET+fMRI, hiperfajisiz obezite sınırı, NG2 köprüsü); 1025 kenar/531 düğüm; matris v120**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va184_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
