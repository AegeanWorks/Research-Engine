# VA228 — Beyin MRS/fruktoz düğümü kaynakça çeşitlendi; matris v164

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ölçüm yönteminin kendisi de bağlam taşıyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:MRS_BRAIN_FRUCTOZ` en düşük dereceli (19) düğümlerden biriydi. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **30670942** | Fare, 6 ay | %10/45/60 yağ diyeti; hipokampus, korteks ve hipotalamus **¹H-MRS**; obezite, leptin, glukoz, insulin |
| **42216701** | İnsan n=30 | 3T **deuterium metabolic imaging** normatif beyin glukoz atlası; **yaş ve cinsiyete** göre değişim |
| **33445747** | In vivo ¹³C-MRS | Hipotalamus ile hipokampus arasında **bölgesel** glukoz metabolizması farkı, GABAerjik/astrocytic bağımlılık |

Sonuç: farklı kaynak sayısı **17 → 20**; 5 kenar eklendi.

## 2. Ölçümün bağlamı

Bu tur, "beyinde fruktoz ölçüldü mü?" sorusunun ötesine geçti:

- 30670942, MRS ölçümünün **6 aylık doz serisi** (10/45/60% yağ) boyunca nasıl değiştiğini gösteriyor → `TEMPORAL_CONTEXT`.
- 42216701, normatif atlasın **yaş ve cinsiyete** göre değiştiğini gösteriyor → `PARTIAL_MEASUREMENT`; yani "normal" tek bir taban çizgisi değil.
- 33445747, hipotalamusun hipokampustan **farklı** enerji metabolizması olduğunu gösteriyor → beyin bölgesi boyutu.

Düğüm artık sadece "bir ölçüm var" demiyor; ölçümün **kimin, hangi bölgede, hangi zamanda** yapıldığını taşıyor.

## 3. Dürüst kısıt

- Üçü de **glukoz veya genel MRS metabolitleri** ölçüyor; fruktoz doğrudan ölçülmedi. Kapsam notu kaydedildi — bu düğümün adı "MRS_BRAIN_FRUCTOZ" olsa da kanıtlar dolaylı.
- 30670942 fare; 42216701 insan; 33445747 in vivo insan.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v164

| Ölçü | VA227 | VA228 |
|---|---|---|
| Kenar | 1202 | **1207** (+5) |
| Düğüm | 663 | **666** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 103172.1 > iştah 46247.9 > hipotalamus 38316.6 > leptin 28208.3 > POMC-AgRP 18969.4 > inflamasyon 16924.7.

## 5. AIKit iç-işleyiş bulgusu

62 uygulamanın ardından rule 7, **ölçüm yönteminin kendisini** bir belirsizlik kaynağı olarak kaydediyor. MRS düğümü, aynı faktörün farklı yöntemlerle (¹H-MRS, DMI, ¹³C-MRS) farklı şeyler ölçtüğünü gösteriyor. Graf, "ölçüldü" ile "ne ölçüldü, nasıl, kimin hangi bölgede" arasındaki farkı tip etiketleriyle saklıyor.

## 6. VA44 → VA228 zinciri

VA44–VA227 → **VA228: MRS/fruktoz düğümü 17→20 kaynağa çıkarıldı (6 aylık HFD doz MRS, yaş/cinsiyet DMI atlası, bölgesel ¹³C-MRS); 1207 kenar/666 düğüm; matris v164**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va228_mrs_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
