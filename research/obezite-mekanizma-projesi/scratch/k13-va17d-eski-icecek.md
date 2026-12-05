# K13 ön kayıt: eski dönem enerji içeceği kod açıklamaları

Dosyalar okunmadan önce: CDC 2005–06 DRXFCD_D ve 2017–18 DRXFCD_J destek dosyalarının `DRXFCLD` uzun açıklamalarında büyük/küçük harfe duyarsız tam `energy drink` ifadesini ara; eşleşen kod ve açıklamaları ayrı listele. Aynı kodun iki listede bulunup bulunmadığını say. İfadenin geçmediği enerji içecekleri yöntem dışında kalabilir; metin eşleşmesi ürün kimliği, tüketim sıklığı veya kodlar arası kesin eşdeğerlik değildir.

Ö1: 2005–06 dosyasında en az bir enerji içeceği açıklaması vardır (orta güven). Ö2: 2017–18 dosyasında en az bir enerji içeceği açıklaması vardır (yüksek güven; daha önce ilk 10'da gözlendi). Ö3: İki dosyada ortak en az bir eşleşen kod vardır (düşük güven). En çok Ö3'ün yanlış çıkmasını bekliyorum: ilk 10 kodun tamamı eski destek dosyasında yoktu, fakat bu diğer kodlar için kanıt değildir.

## Sonuç — 2026-12-01

Ö1 ve Ö2 gözlendi; Ö3 yanlış çıktı. Tam `energy drink` metni D destek dosyasında **2**, J destek dosyasında **24** açıklamada bulundu; iki sonuç kümesinde ortak kod yoktu. J'deki 24 açıklamadan biri enerji içeceğiyle karıştırılmış votkadır; sayı saf enerji içeceği sayısı değildir ve dönemler arası prevalans karşılaştırması yapılamaz.

| Dönem | Kod | CDC uzun açıklaması |
|---|---|---|
| 2005–06 | 92650000 | Red Bull Energy Drink |
| 2005–06 | 92651000 | Energy drink |
| 2017–18 | 95310600 | Energy drink (Red Bull) |
| 2017–18 | 95311000 | Energy Drink |

Bu örnekler, benzer açıklamaların farklı dönemlerde farklı kodlarla bulunabildiğini gösterir; ürünlerin formüllerinin veya niasin miktarlarının eşitliği gösterilmedi. 2017 kodunun 2005'te görünmemesi eski dönemde ilgili içecek ailesi olmadığını göstermez. Arama yalnız tam İngilizce `energy drink` dizgesini içerir; farklı sözcüklerle kodlanan ürünler kapsam dışıdır.

[CDC D](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DRXFCD_D.XPT) SHA-256 `2a540b6508cb68cb5c46943038f2e414b685863669c6f6e6f4e144cf855f04bb`; [CDC J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.XPT) SHA-256 `583e6e2153af1f200388371317b3866f02ca6ab66a16c2aba7c0614bad1f9a03`. Özetler [önceki kod denetimiyle](k13-va17d-kod-kitaplari.md) eşleşti; ham dosyalar tutulmadı.
