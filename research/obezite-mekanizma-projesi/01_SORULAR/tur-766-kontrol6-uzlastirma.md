# T766 — Kontrol §6 uzlaştırması: va06/va07 tracked CSV çıktısı

#kontrol #VA06 #VA07

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2989 (D9) | Kontrol §6 VA06/VA07 çıktı bulguları | 2 bulgu **kapandı** (betik çıktısı eklendi) | 0 |

## Yapılanlar
- Teşhis: va06/va07 parquet'i veri/birlesik/ altına yazıyor; kontrol §6 yalnızca cikti/VA*.csv kabul ediyor. Checker'ı gevşetmek yerine betiklere aynı dataframe'in tracked CSV kopyasını ekledim (VA06-whq.csv 3,7 MB; VA07-klotho.csv 4,7 MB).
- Yeniden koşum: parquet hash'leri öncesiyle birebir (110ced1a…, e53b1a1f…) — semantik değişmedi, yalnızca ek çıktı.

## Kalan kontrol borcu (23'ten düşecekler sonrası)
| K2 | VA30-33 betiksiz raporlar (iz-kaydı şerhi bu turda uygulanmadı) | 2989 |
| K3 | 6 preregistrasyon işareti — geriye dönük yazılamaz, kalıcı kayıt | 2989 |

## Kendi hatalarım
Yok — checker'ı gevşetmek yerine betik çıktısını checker'ın kanıt standardına (tracked cikti CSV) yükselttim.
