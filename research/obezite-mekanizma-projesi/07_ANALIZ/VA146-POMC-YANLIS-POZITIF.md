# VA146 — Üçüncü çelişki denetimi: yanlış pozitif; POMC ağı genişledi; matris v82

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; doğru bir absans kenarı "çelişki" sanılabilir.

## 1. Bayrağın kaynağı

`mek:POMC-AgRP`, 4 pozitif + 1 absans kenar tipi taşıyordu. Absans kenarı **iddia:2250**'den geliyor. Ledger kaydını okuyunca:

> "`**Pankreas β-hücre**, hipotalamus değil; aldolaz B fruktoz F1P yoluyla dolaylı bağ, fruktoz uygulaması yok → **aktarım yok (K12e)**`"

Yani `MEASUREMENT_ABSENT` kenarı **doğru**: bu kayıt hipotalamik POMC-AgRP ölçmüyor ve zaten aktarım yasak. Çelişki bayrağı **yanlış pozitif** idi. EPMC'de `aldolase G3BP1 POMC AgRP hypothalamus` araması da **0 sonuç** verdi — destekleyici bir transfer kanıtı yok.

Bu, kuralın bir sınırı: bir düğüme bağlı absans kenarı, "o düğüm genel olarak ölçülmedi" değil, "**o kayıt** ölçmedi" anlamına gelir. Kenarın `source`'u (iddia:2250) olmadan yorumu yanlış çıkıyor.

## 2. Yeni POMC-AgRP bağlantıları

Dört yeni kayıt doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42942979** | Derleme | Disbiyoz → mikroglia/astrosit aktivasyonu, bozulmuş leptin/insulin sinyali, **POMC ve AgRP/NPY ağlarının bozulması**, BBB bütünlüğü |
| **42941247** | Sıçan | HFD + quercetin; hipotalamik m6A/leptin-insulin/melanokortin transkripsiyon paneli |
| 41978183 | Derleme | SCN ışık- ve besin-zamanlayıcılı saatler |
| 41897931 | Derleme | SCFA'lar hipotalamik besleme merkezlerini reseptör/epigenetik/nöroimmün yollarla düzenliyor |

`mek:POMC-AgRP` artık bağırsak–beyin, BBB, mikroglia ve leptin ile aynı devrede.

## 3. Graf ve matris v82

| Ölçü | VA145 | VA146 |
|---|---|---|
| Kenar | 773 | **785** (+12) |
| Düğüm | 392 | **396** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 36340.1 > leptin 15431.0 > hipotalamus 15072.7 > iştah 12970.3 > POMC-AgRP 10828.0 > iddia2263 6737.9.

## 4. Dürüst kısıt

- 3/4 kayıt derleme; biri sıçan. İnsan birincil POMC-AgRP ölçümü bu turda yok.
- Absans kenarı **silinmedi**; yalnızca yorumu düzeltildi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

İki turdur çelişki kuralı farklı şeyler öğretti: VA145'te gerçek bir yorum hatası (kayıt yokluğu ≠ sonuç yokluğu), VA146'da ise kuralın kendi yanlış pozitifi. Yani absans tipi kenarlar iki anlam taşıyor: **kaynağa özgü yokluk** ve **düğüme genel yokluk**. Bunlar aynı kenar tipiyle kodlandığı için ayrım yalnızca `source` alanında saklı — tıpkı VA135'teki "kanıt gücü `origin`'de" bulgusu gibi.

## 6. VA44 → VA146 zinciri

VA44–VA145 → **VA146: POMC-AgRP çelişkisi yanlış pozitif olarak doğrulandı; bağırsak–BBB–mikroglia–leptin ağı POMC'ye bağlandı; 785 kenar/396 düğüm; matris v82**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va146_pomc_celiski.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
