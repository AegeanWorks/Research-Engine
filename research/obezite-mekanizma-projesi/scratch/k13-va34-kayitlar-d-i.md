# K13 ön kayıt — VA34 2005–2016 ilk gün besin kayıtları (veri indirilmeden önce)

## Ö1
Altı dönemin her birinde, `92410210` şekersiz karbonatlı su koduyla şeker <1 g ölçütüne giren en az bir kişi bulunacak. Güven: orta. Ölçüt: güvenilir ilk gün kaydında tekil kişi sayısı >0.

## Ö2
Altı dönemin en az birinde `92410310` normal kola kodlu bir kayıt aynı eşiğe girecek. Güven: orta. Ölçüt: güvenilir kayıt ve satır şekeri ≥0, <1 g; bu kayıt diyet ürün anlamına gelmez.

## Ö3
Altı CDC XPT dosyası mevcut dört gerekli sütunla okunabilecek. Güven: orta. Ölçüt: dosyayı indirip XPT olarak okumak; erişim veya kodlama hatası yokluk kanıtı değildir.

En çok yanlış çıkmasını beklediğim: Ö1. Taban oran: önceki dönemde seltzer tüketimi daha seyrek olabilir; sayısal tahmin yapılmadı.

Kapsam: dönem başına ağırlıksız, tüm yaşlarda güvenilir tek günlük besin kayıtları. Ürün grupları örtüşebilir; bunlar prevalans, olağan tüketim veya VA34 biyokimya alt örneklemi değildir.

## Sonuç — 2026-12-01

- Ö1 tuttu: Altı dönemin her birinde su kodu ≥1 kişide eşiği geçti (58, 52, 87, 80, 100, 87).
- Ö2 tuttu: Normal kola kodu eşiği her dönemde geçti (sırasıyla 11, 4, 3, 3, 3, 4 kişi); bu, ürünün diyet olduğunu göstermez.
- Ö3 tuttu: Altı XPT dosyasının her birinde gereken dört sütun okundu. 2005–06 ve 2015–16 sayımları bağımsız ikinci yöntemle doğrulandı; diğer dört dönemde yalnız ana betik kullanıldı.

| Dönem | Kaynak XPT | SHA-256 |
|---|---|---|
| 2005–06 | [D](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DR1IFF_D.XPT) | `4bd05ebd1f1692645a2b73b96d30e94d0c2dc65e0c2c28100650d657d81eae5c` |
| 2007–08 | [E](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/DR1IFF_E.XPT) | `aedfffe65f5a845d69099ad170474bfe022e15eb3baa708e741682bf7fa60550` |
| 2009–10 | [F](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/DR1IFF_F.XPT) | `d2e2cf8195695f8c8a3890b62231fa71b344824fd531a86a483da8e1ccd30034` |
| 2011–12 | [G](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/DR1IFF_G.XPT) | `bf40537bd378f95377b7c274198ac0e7b3a1fbf70b2ad9d995ccc72943b2c061` |
| 2013–14 | [H](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DR1IFF_H.XPT) | `2af08841d72b4b4f03fdeddb3e666e1fee2b86d7b0d99d74b3b6f7125b560af7` |
| 2015–16 | [I](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/DR1IFF_I.XPT) | `36b516fa303611f075e80ce1c44360a8c964261adcc67b7aa3f2df8b937532f5` |

Yöntem: `python 07_ANALIZ/betik/va34_924j_audit.py <dosya.xpt>`; ham sayılar, yaş veya biyokimya filtresi yok. Ürün grupları örtüşebilir, alt grupların toplamı proxy sayısına eşit olmak zorunda değildir.
