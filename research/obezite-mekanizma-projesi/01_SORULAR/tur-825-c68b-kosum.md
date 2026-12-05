# T825 - Ç-68b bileşen A koşumu (retrospektif vekil): 1-yıl kilo değişimi DXA yağ % ile güçlü pozitif

#plato #diyet #WHQ #NHANES #DXA #C68b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3048 (D9) | Ç-68b bileşen A (T762, iddia 2985) | Bileşen A in-silico koşuldu (retrospektif vekil; plato ölçümü değil) | 0 |

## Bu turda taranıp reddedilenler (açık kayıt)
- Ç-37b sezaryen serisi: RHQ169 yaklaşık %45 kayıp; atlama paydası dosyadan doğrulanamıyor - seri koşulmadı.
- Ç-66b emzirme serisi: RHQ200 yalnız küçük bir alt-kümede dolu (atlama örüntüsü), payda tanımsız - seri koşulmadı.
- Ç-47b POP serum-adipoz: PCBPOL_I I havuzlanmış (pooled) örneklemdir, SEQN yok - bireysel DXA bağlantısı imkansız.
- Ç-43b vardiya: OCQ670 kod anlamları dosya etiketsiz + CDC belgeleri erişilemedi - koşulmadı.
Bunların dördü de 'kod tahmini' gerektiren yollar olduğundan uydurma yapılmadı; erişilemedi/ret kayıtları bu turda belgelenmiştir.

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES WHQ I/J + DEMO + DXX + BMX; yaş 20-59; MEC /2.
- Maruziyet: delta5 = (WHD020-WHD050) lb x 0,4536 / 5 (5 kg birimi); |delta|>60 kg dışlandı (önceden kayıtlı). WHQ070 kodlaması WHD080A atlama iç-doğrulamasıyla (diyetçide %57-60 dolu, diyetçi olmayanda %0).
- Sonuçlar: diyetçilerde (n=1665) DXA +1,021 puan/5kg (SE 0,134; p=2e-14); tüm yetişkinlerde (n=3862) +0,991 (SE 0,114); diyetçi BMI +1,187 (SE 0,183; p=1e-10).

## Yorum (sınırlama öncelikli)
İlişki büyük ölçüde kilo-bileşim kuplajıdır (kilo alan yağ da alır) ve plato mekanizması hakkında bilgi taşımaz: T762'nin haftalık VAS/SQ/EI/bireysel-k ölçüm seti NHANES'te yoktur. Öz-bildirim ağırlıkları (1-yıl geriye çağrı) değişimi sistematik küçültür; diyetçiler arasında medyan değişim +0,9 kg'dır (delta5 medyan 0,18). Bu koşum yalnızca retrospektif değişim-bileşim ilişkisini belgeler; plato-penceresi bileşeni AÇIK kalır. VA-06 (döngü sayısı) ile komşuluk kayda geçti; estimand farklıdır (son-1-yıl değişim x diyetçi durumu).

## Tasarıma karşı sapmalar (açık kayıt)
1. Tasarım çekirdeği yok (yukarıda): VAS/SQ/EI/k ölçülmedi; 'plato' bu koşumda sınanmaz.
2. Öz-bildirim hatası: WHD020/050 her ikisi de öz-bildirim; ölçülmüş güncel kiloyla tutarlılık bu koşumda kullanılmadı (delta iç tutarlılığı için).
3. Kesitsel: yön ayrışmaz. SE: HC1.
4. Ç-68b plato-ölçüm bileşeni AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c68b_plato.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA68B-plato.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok (sonuca ilişkin) - dört aday yol kod/payda doğrulanamadığı için reddedildi ve turda belgelendi; tahminle koşum yapılmadı.
