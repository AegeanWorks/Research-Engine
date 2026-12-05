# VA230 — CB1 kaynakça çeşitlendi (3. tur); matris v166

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı CB1 silinmesi chow'da iyi, HFD'de kötü.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CB1` 17 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **36499556** | Sıçan, **dişi** | Tekrarlayan bing-yeme; hipotalamik **CB1 gen ifadesi artmış**, DNA metilasyonu azalmış |
| **25352999** | Fare VMN SF1 | CB1 silinmesi **chow'da adipoziteyi azaltıyor**, **HFD'de leptin direnci** yaratıyor |
| **42414306** | İnsan plak + fare | Endotelyal CB1 damar iltihabını artırıyor; etki **dişilerde daha güçlü** |

Sonuç: farklı kaynak sayısı **17 → 20**; 7 kenar eklendi.

## 2. Diyete bağlı zıt sonuç

25352999 bu serinin en çarpıcı bağlam ayrışmalarından biri: **aynı genetik manipülasyon** (VMN SF1 nöronlarında CB1 silinmesi), normal diyette adipoziteyi azaltıp leptinin etkisini kolaylaştırırken, yüksek yağlı diyette **leptin direnci** yaratıyor. Yani CB1'i "engellemek iyi" ya da "kötü" diye bir cümle yok — **diyet bağlamı** sonucu tersine çeviriyor. `PARTIAL_MEASUREMENT` olarak kaydedildi.

Aynı kayıt, CB1 düğümünden **leptın** düğümüne de köprü yazdı: yerel hedef, küresel etki.

## 3. Cinsiyet ve epigenetik

36499556 (dişi sıçan) ve 42414306 (insan/fare, dişilerde daha güçlü) cinsiyet boyutunu iki kez getiriyor. 36499556 ayrıca **DNA metilasyonu** değişimini gösteriyor — düğüme epigenetik katman ekleniyor.

## 4. Dürüst kısıt

- 36499556 sıçan, 25352999 fare, 42414306 insan plak + fare.
- Antagonist/ilaç mekanizması; §A.4 tedavi önerisi değil.
- 42414306 damar/perifer; merkezi iddiaya dolaylı, kapsam notu.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v166

| Ölçü | VA229 | VA230 |
|---|---|---|
| Kenar | 1213 | **1220** (+7) |
| Düğüm | 669 | **672** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 104440.1 > iştah 46520.1 > hipotalamus 39604.0 > leptin 28853.4 > POMC-AgRP 19146.3 > inflamasyon 17068.5.

## 6. AIKit iç-işleyiş bulgusu

64 uygulamanın ardından, rule 7'nin "aynı faktör farklı bağlam" kataloğu yeni bir üye daha kazandı: **diyete bağlı zıt sonuç** (chow vs HFD). Graf, tek bir "CB1 silinmesi X yapar" cümlesini iki koşullu kenara bölüyor. Leptin köprüsü de gösteriyor ki düğüm sınırları yapay; aynı kanıt birden fazla düğüme yazıldığında grafın merkezi yapısı zenginleşiyor.

## 7. VA44 → VA230 zinciri

VA44–VA229 → **VA230: CB1 17→20 kaynağa çıkarıldı (chow/HFD zıt sonuç + leptin köprüsü, dişi epigenetik regülasyon, insan damar CB1); 1220 kenar/672 düğüm; matris v166**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va230_cb1_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
