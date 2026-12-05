# K13 ön kayıt: VA17D ilk 10 kodunun dönemler arası varlığı

Dosyalar okunmadan önce: [VA17D ilk 10](k13-va17d-ilk10.md) kodunu CDC DRXFCD_D (2005–06) ve DRXFCD_J (2017–18) XPT kod tablolarında karşılaştır; her kodun iki tablodaki varlığını ve uzun açıklamasını kaydet. Dosya özetlerini hesapla. Bir kodun tabloda yokluğu aynı ürünün başka kodla bulunmadığını göstermez; eşit kod da içeriğin veya bileşimin her dönemde değişmediğini kanıtlamaz.

Ö1: On kodun en az biri 2005 kod tablosunda yoktur (orta güven). Ö2: On kodun tümü 2017 tablosunda vardır (yüksek güven; aynı dönem kayıtlarında gözlendi). Ö3: 2005 tablosunda da bulunan en az bir kod vardır (düşük güven). En çok Ö3'ün yanlış çıkmasını bekliyorum: önceki denetimde ilk on kodun tümü 2005 besin satırlarında yoktu; ancak tabloda bulunmak kullanım kanıtı değildir.

## Sonuç — 2026-12-01

Ö1 ve Ö2 gözlendi; Ö3 yanlış çıktı. On kodun **tamamı J destek dosyasında**, **hiçbiri D destek dosyasında** bulunmadı. Bu dosyalar dönemlik besin kodu açıklama destek dosyalarıdır; D'de bir kodun yokluğu o ürünün başka kodla bildirilmediği veya daha geniş bir besin veritabanında bulunmadığı anlamına gelmez. Eşleşen ürün aileleri için ayrıca dönemler arası kod eşleştirmesi gerekir.

| Kod | 2017–18 CDC uzun açıklaması | 2005–06 destek dosyasında |
|---|---|---|
| 95312400 | Energy drink, low calorie (Monster) | Yok |
| 95312700 | Energy drink, sugar free (Rockstar) | Yok |
| 95310400 | Energy drink (Monster) | Yok |
| 95311000 | Energy Drink | Yok |
| 26153131 | Tuna, fresh, coated, baked or broiled, no added fat | Yok |
| 95312410 | Energy drink, sugar free (Monster) | Yok |
| 95312600 | Energy drink, sugar-free (Red Bull) | Yok |
| 95342000 | Fruit juice, acai blend | Yok |
| 95310600 | Energy drink (Red Bull) | Yok |
| 95310700 | Energy drink (Rockstar) | Yok |

Kaynaklar: [DRXFCD_D](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DRXFCD_D.XPT), [D belgesi](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DRXFCD_D.htm), [DRXFCD_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.XPT), [J belgesi](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.htm). D SHA-256 `2a540b6508cb68cb5c46943038f2e414b685863669c6f6e6f4e144cf855f04bb`; J SHA-256 `583e6e2153af1f200388371317b3866f02ca6ab66a16c2aba7c0614bad1f9a03`. `pyreadstat.read_xport` ile `DRXFDCD` ve `DRXFCLD` okunup yukarıdaki on kod eşleştirildi; ham dosyalar tutulmadı.
