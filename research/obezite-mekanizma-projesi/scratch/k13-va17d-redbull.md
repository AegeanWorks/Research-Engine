# K13 ön kayıt: iki dönemde Red Bull açıklamalı kod kayıtları

Veri okunmadan önce: CDC DR1IFF_D'de `92650000`, DR1IFF_J'de `95310600` kodlu, `DR1DRSTZ=1` kayıtları incele. İki dönemde güvenilir ilk gün besin satırı olan kişi sayısı, belirtilen kodu bildiren tekil kişi sayısı, kodun niasini bilinen kişilerde kişi başına ortalaması ve eksik niasinli kod bildirimi sayısı hesaplanacak. Kişilerin aynı kodlu birden çok satırı toplanacak. Diğer kodlar, şekersiz varyantlar, farklı açıklamalar ve güvenilir kaydı olmayanlar kapsam dışıdır. Ağırlıksız sayılar ve koşullu ortalamalar prevalans veya nüfus katkısı olarak yorumlanmayacak; ürün adları aynı olsa bile dönemler arası bileşim eşitliği varsayılmayacak.

Ö1: 2005–06'da eski kodu bildiren en az bir kişi vardır (orta güven). Ö2: 2017–18'de yeni kodu bildiren kişi sayısı 18'dir (yüksek güven; önceki ilk 10 denetiminde biliniyor ve bağımsız öngörü değil). Ö3: İki dönemdeki tüketici-koşullu ortalamalar eşit değildir (düşük güven; porsiyon farkı da sonucu değiştirebilir). En olası hata Ö3'tür: aynı ürün adı ve küçük örneklem nedeniyle fark önceden kestirilemez. Dosya özetleri önceki kayıtlarla karşılaştırılacak; ham veri tutulmayacak.

## Sonuç — 2026-12-01

Ö1 ve Ö3 gözlendi; önceden bilinen Ö2 tekrarlandı. Güvenilir ilk gün besin satırları bulunan kişiler arasında 2005–06'da **9.169** kişiden **33**'ü eski `92650000` kodunu, 2017–18'de **7.483** kişiden **18**'i yeni `95310600` kodunu bildirdi. Her iki kodda niasin değeri eksik bildiren kişi yoktu. Kod başına niasin ortalaması bildiren kişiler arasında sırasıyla **23,30 mg** ve **44,28 mg** idi.

Bunlar küçük, ağırlıksız, tek günlük ve kodla sınırlı tüketici-koşullu sayılardır; nüfus prevalansı veya kişi başı toplam niasin katkısı değildir. Fark porsiyon, bildirilen miktar, ürün bileşimi, ölçüm ve örneklem değişimi dahil çeşitli nedenlerle oluşabilir; bunların payları burada ayrıştırılmadı. Şekersiz veya başka kodlu ürünler dahil değildir. Bu sonuç, 2005'te enerji içeceği kaydı olmadığını iddia eden bir yorumu desteklemez.

Yeniden üretim: [VA17D kod denetimi](../07_ANALIZ/betik/va17d_kod_audit.py) iki DR1IFF dosyasıyla çalıştırılır; `red_bull_codes` alanında sayılar ve ortalamalar, `input_sha256` alanında dosya özetleri bulunur. 2005 ve 2017 SHA-256 sırasıyla `4bd05ebd1f1692645a2b73b96d30e94d0c2dc65e0c2c28100650d657d81eae5c`, `dc0d7a563f393bd368e23b524fbfd6f98a960f3932bfa8931ca35e6dbb0b6d4f`; önceki denetimle eşleşti. Ham dosyalar tutulmadı.
