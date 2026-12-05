# VA232 — Ürik asit kaynakça çeşitlendi (3. tur); matris v168

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; fruktoz→ürik asit zinciri üç yeni katman kazandı.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:ürik_asit` 17 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42243132** | Fare, FMT | Fruktoz kaynaklı hiperurisemi, **bağırsak mikrobiyotası** N-Asetil-L-lösin / P300-UR yoluyla aktarılıyor |
| **42983278** | Sıçan, 3 ay | %10 fruktoz, **ATP–pirofosfat** dengesizliği, vasküler kalsifikasyon |
| **42995395** | İnsan n=10.217 | Serum ürik asit ve **SUA/Kreatinin oranı** MetS göstergesi olarak karşılaştırıldı |

Sonuç: farklı kaynak sayısı **17 → 20**; 5 kenar eklendi.

## 2. Üç katman

- **Bağırsak:** 42243132, hiperuriseminin dışkı mikrobiyotası transferiyle aktarılabildiğini gösteriyor — yani fruktozun ürik asit etkisi kısmen mikrobiyota aracılı.
- **Damar:** 42983278, **3 aylık** fruktozun ATP–pirofosfat dengesini bozup damar kalsifikasyonunu artırdığını gösteriyor → `TEMPORAL_CONTEXT`.
- **Ölçüm:** 42995395, SUA'nın tek başına mı yoksa kreatinine oranla mı ölçüldüğünün sonucu etkilediğini gösteriyor → `PARTIAL_MEASUREMENT`. Yani "ürik asit yüksek" cümlesi, hangi ölçümle söylendiğine bağlı.

## 3. Dürüst kısıt

- Graf'ta **mikrobiyota düğümü yok**; 42243132 yalnızca ürik asit düğümüne yazıldı, bağırsak mekanizması metadata notu olarak saklandı. Uydurma düğüm oluşturulmadı.
- 42983278 sıçan/damar; merkezi iddiaya dolaylı, kapsam notu.
- 42995395 kesitsel kohort; nedensellik sınırı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v168

| Ölçü | VA231 | VA232 |
|---|---|---|
| Kenar | 1225 | **1230** (+5) |
| Düğüm | 675 | **678** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 105915.5 > iştah 47743.5 > hipotalamus 39838.0 > leptin 29452.8 > POMC-AgRP 19306.4 > inflamasyon 17217.1.

## 5. AIKit iç-işleyiş bulgusu

66 uygulamanın ardından, bir kayıt kaynak sayısını artırsa da **yeni düğüm yaratılmıyor**: 42243132'nin mikrobiyota mekanizması, grafın kapsamı dışında bir düğüme yazılmak yerine metadata olarak duruyor. Bu, rule 7'nin sınır disiplini: kanıt var ama düğüm yoksa düğüm uydurulmaz. Grafın büyümesi, ancak kanıtın haritalanabildiği yerlerde oluyor.

## 6. VA44 → VA232 zinciri

VA44–VA231 → **VA232: ürik asit 17→20 kaynağa çıkarıldı (mikrobiyota aracılı hiperurisemi, 3 aylık ATP/pirofosfat damar etkisi, insan SUA/SUACr ölçüm karşılaştırması); 1230 kenar/678 düğüm; matris v168**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va232_urik_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
