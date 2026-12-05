# VA223 — Poliyol yolu kaynakça çeşitlendi (4. tur); matris v159

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı yolun yönü sonucu belirliyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:poliyol_yolu` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **39938083** | **İnsan, n=144** | CMT-SORD; SORD biallelik **fonksiyon kaybı**, genotip–fenotip spektrumu, AR inhibitörü denemesi |
| **37014713** | Drosophila | SORD eksikliğinde **sorbitol birikimi**, sinaptik dejenerasyon, ROS; AR inhibitörü govorestat |
| **39567724** | NSCLC hücre | Poliyol yolu **fruktoz üretimi**, tümör büyüme/sağkalımı için zorunlu |

Sonuç: farklı kaynak sayısı **16 → 19**; 4 kenar eklendi.

## 2. Yön meselesi

Bu tur, aynı yolun iki zıt sonucunu gösterdi:

- **Kanserde** poliyol yolu **fruktoz üretiyor** ve hücrenin hayatta kalması için gerekli (39567724).
- **SORD eksikliğinde** sorbitol fruktoza **çevrilemiyor**, birikiyor ve nörodejenerasyon yapıyor (37014713, 39938083).

Yani "poliyol yolu iyi/kötü" diye bir cümle yok: **yolun akış yönü ve dozu** sonucu belirliyor. 37014713 `PARTIAL_MEASUREMENT` olarak kaydedildi.

Bu, serinin "aynı faktör farklı bağlamda farklı" temasının (AMPK akut/kronik, CBF rezilyans/disfonksiyon, ChREBP stres/gebelik) bir başka örneği.

## 3. Dürüst kısıt

- 39938083 insan nöropati kohortu; 37014713 model organizma; 39567724 hücre.
- AR inhibitörleri mekanizma kanıtı; §A.4 tedavi önerisi değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v159

| Ölçü | VA222 | VA223 |
|---|---|---|
| Kenar | 1180 | **1184** (+4) |
| Düğüm | 648 | **651** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 99503.7 > iştah 43702.6 > hipotalamus 37391.3 > leptin 27107.5 > POMC-AgRP 18554.8 > inflamasyon 16206.3.

## 5. AIKit iç-işleyiş bulgusu

56 uygulamanın ardından rule 7, belirsizlik tiplerine **yön belirsizliğini** de ekledi (daha önce CBF'de görmüştük). Poliyol düğümü artık fruktoz üretimini, sorbitol birikimini, enzim eksikliğini ve kanser metabolizmasını aynı çatı altında taşıyor. Graf bunları ayrı kenar tipleriyle tutuyor; tek bir "poliyol yolu X yapar" cümlesi mümkün değil.

## 6. VA44 → VA223 zinciri

VA44–VA222 → **VA223: poliyol yolu 16→19 kaynağa çıkarıldı (insan SORD genetiği, sorbitol nörotoksisitesi, kanser fruktoz bağımlılığı; yön meselesi PARTIAL); 1184 kenar/651 düğüm; matris v159**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va223_poliyol_kaynak4.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
