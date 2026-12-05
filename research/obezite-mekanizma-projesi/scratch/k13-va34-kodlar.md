# K13 ön kayıt — VA34 924 gıda kodları (arama öncesi)

## Ö1
2017–2018 dışındaki en az bir dönemde de `924` aralığında şekersiz karbonatlı su bulunacak. Güven: orta. Ölçüt: döneme ait CDC besin kodu dosyasında kod ve açıklama.

## Ö2
`924` aralığı en az bir dönemde hem diyet hem şekerli içecek tanımı içerecek. Güven: yüksek. Ölçüt: aynı dosyada iki farklı ürün açıklaması.

## Ö3
Yedi dönemin tamamı aynı uç noktada erişilebilir olmayabilir. Güven: orta. Ölçüt: dosyanın açılması ve XPT olarak okunabilmesi; erişim hatası yokluk kanıtı değildir.

En çok yanlış çıkmasını beklediğim: Ö3. Taban-oran: eski dosyaların en az birinde erişim veya şema farkı olabilir.

## Sonuç — 2026-11-30

- Ö1 tuttu: D–J dosyalarının yedisinde `92410210` şekersiz karbonatlı su olarak tanımlı.
- Ö2 tuttu: D–J dosyalarının yedisinde `92410310` kola, `92410320` şekersiz/diyet kola olarak tanımlı. Bu, tek başına şeker eşiğine hangi tüketim satırlarının girdiğini göstermez.
- Ö3 tutmadı: Yedi XPT dosyası okundu. H için ilk UTF-8 okuması hata verdi; `latin1` ile okuma başarılı oldu. İlk hata dosyanın yokluğu değildi.
- Kaynaklar: [D](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DRXFCD_D.XPT), [E](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/DRXFCD_E.XPT), [F](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/DRXFCD_F.XPT), [G](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/DRXFCD_G.XPT), [H](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DRXFCD_H.XPT), [I](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/DRXFCD_I.XPT), [J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.XPT).
- Sınır: Bunlar ürün kodu açıklamalarıdır; VA34 örnekleminde kaç kişinin hangi satırla eşleştiği veya şeker eşiğini sağladığı ölçülmedi.
