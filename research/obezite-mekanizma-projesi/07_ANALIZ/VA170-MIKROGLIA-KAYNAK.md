# VA170 — Mikroglia düğümü kaynakça çeşitlendi; matris v106

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; bir düğüme ait olmayan kaynak, bayrağı temizlemez.

## 1. Hedef

Yedinci kural üçüncü kez uygulandı: `mek:mikroglia` (12 kenar, **6 farklı kaynak** — kalan son 6-kaynaklı düğüm). Dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **43024513** | Sıçan | Aralıklı lezzetli gida; **obez olmayan** dişilerde bing-benzeri yeme + **hipotalamik mikroglial reaktivite** ve değişmiş **leptin sinyal yolu** |
| **42440439** | Fare | Anne HFD → erkek yavruda hipotalamik mikroglial gelişim bozulması, TGFβ1/SMAD3, **zaman çözünürlüklü** immunohistokimya |
| **35474339** | Derleme (2022) | Mediobazal hipotalamus mikroglia'sı HFD'yi algılar; besin/hormonal/immün sinyaller |
| **34720877** | Derleme (2021) | Mikroglia sinaptik budama; hipotalamus enerji dengesi bağlantısı |

Sonuç: farklı kaynak sayısı **6 → 10**; 6 kenar eklendi. Yedinci kuralın üç hedefi de (hipokampus, hipotalamik gliosis, mikroglia) temizlendi.

## 2. İki ret daha

**42782771** (T2D hipotalamusu snRNA-seq) ve **42380768** (celastrol DIO fareleri) core abstract ile doğrulandı — ancak ikisinin de özetinde "mikroglia" geçmiyor. Glia/beyin iltihabıyla ilgili olsalar da, mikroglia düğümüne bağlanmaları **doğrudan değil**; bu nedenle eklenmediler ve `VA170-yapi.csv` içinde `not_attached` olarak kaydedildiler. Kuralın bayrağını, düğüme gerçekten ait olmayan kaynaklarla doldurmak VA166 ve VA169'taki aynı disiplini ihlal ederdi.

## 3. Graf ve matris v106

| Ölçü | VA169 | VA170 |
|---|---|---|
| Kenar | 932 | **938** (+6) |
| Düğüm | 464 | **468** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 50488.9 > iştah 25375.2 > hipotalamus 19476.8 > leptin 18163.3 > POMC-AgRP 13220.2 > inflamasyon 10693.0 (zirve).

## 4. Dürüst kısıt

- 43024513 ve 42440439 hayvan; insan birincil mikroglia verisi bu turda eklenmedi.
- 43024513 obez olmayan hayvanlarda — "obeziteye bağlı" değil, "maruziyete bağlı" reaktivite.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Yedinci kural üç uygulamada da çalıştı; her seferinde kaynak sayısını artırdı. Ama asıl tekrar eden davranış **ret kararları**: SORDINO (VA166), okunmamış tam metin (VA167), abartılmamış kısmi sonuç (VA168), sınırlandırılmış insan kaydı (VA169), ve şimdi iki ilgisiz-özetli kaynak (VA170). Kuralı temizleme baskısı arttıkça, "eklememek" kararını vermek zorlaşıyor — tam da bu yüzden her ret kayda değer. Bir keşif kuralı, ekledikleri kadar eklemedikleriyle de tanımlanır.

## 6. VA44 → VA170 zinciri

VA44–VA169 → **VA170: mikroglia 6→10 bağımsız kaynağa çıkarıldı, iki ilgisiz kaynak bilerek reddedildi; 938 kenar/468 düğüm; matris v106**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va170_mikroglia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
