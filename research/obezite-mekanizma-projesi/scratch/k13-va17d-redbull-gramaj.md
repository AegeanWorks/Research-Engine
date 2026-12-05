# K13 ön kayıt: Red Bull kodlu kayıtlarda gramaj ve niasin

Veri yeniden okunmadan önce: DR1IFF_D `92650000`, DR1IFF_J `95310600`, güvenilir ilk gün kayıtlarında `DR1IGRMS` gram ve `DR1INIAC` niasin değerlerini incele. Yalnız niasini sonlu ve negatif olmayan, gramı sonlu ve pozitif satırlar kullan; kodu bildiren kişilerin eksik/geçersiz satırları varsa tamamı eşleştirilmiş gramaj analizinden dışlanır. Kişi başına bildirilen toplam gram ve mg ortalamaları ile toplam niasin/toplam gram ×100 oranını ver. Oran, ortalama kişisel oran değildir. Diğer kodlar ve günler kapsam dışıdır; anket ağırlıkları kullanılmaz.

Ö1: Her dönemde en az bir tam gramajlı kişi vardır (yüksek güven). Ö2: 2017'de ortalama toplam gram 2005'ten fazladır (düşük güven). Ö3: İki dönemin toplam niasin/toplam gram oranı aynı değildir (düşük güven). En çok Ö2'nin yanlış çıkmasını bekliyorum; tüketim miktarı ve örneklem farkı önceden bilinmemektedir. Hesaplama formülasyon, nedensellik, yaygınlık veya örnekleme belirsizliğini belirlemez.

## Sonuç — 2026-12-01

Üç öngörü de seçili kayıtlarda gözlendi. Eksik/geçersiz gram veya niasin nedeniyle dışlanan kişi yoktu; tam kayıtlı 2005 grubunda 33, 2017 grubunda 18 kişi vardı.

| Dönem ve kod | Kişi başına ortalama gram | Kişi başına ortalama niasin, mg | Toplam mg / toplam gram ×100 |
|---|---:|---:|---:|
| 2005–06, 92650000 | 274,12 | 23,30 | 8,50 mg/100 g |
| 2017–18, 95310600 | 450,58 | 44,28 | 9,83 mg/100 g |

Bildirilen gramaj ve toplam gram başına niasin oranı birlikte farklıdır; bu gözlem değişimin nedenini veya ürün formülü değişimini belirlemez. Her iki grup ağırlıksız, seyrek, tek günlüktür; belirli kodlar dışında ürün varyantlarını kapsamaz. Oran, toplamların oranıdır; ölçülen insan kan düzeyi veya nüfus tahmini değildir.

Tekrar üretim: [VA17D kod denetimi](../07_ANALIZ/betik/va17d_kod_audit.py) iki CDC DR1IFF dosyasıyla `red_bull_grams` alanını üretir. Dosya SHA-256 değerleri [önceki kayıtla](k13-va17d-redbull.md) eşleşti; ham dosya tutulmadı.
