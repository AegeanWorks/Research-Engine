# T821 - Ç-63b bileşen A koşumu: protein %E-enerji eğimi kaldıraç yönünde ama mekanik bileşen ayrışamaz

#protein #PLH #NHANES #DXA #C63b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3044 (D9) | Ç-63b bileşen A (T806, iddia 3029) | Bileşen A in-silico koşuldu (recall eşdeğeri) | 0 |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES DR1TOT I/J (1. gün, DR1DRSTZ=1) + DXX + DEMO + BMX; WTDRD1 havuzda /2; n=6905.
- Birincil mekanizma: enerji alımı (DR1TKCAL) ~ protein%E (medyan %14,5) + yaş/cinsiyet/ırk/PIR/döngü (M1), +BMXWT (M2). Duyarlılık: mutlak protein (g/gün). İkincil: DXA yağ % ~ prot%E + kovaryatlar + enerji.
- Sonuçlar: enerji M1 -25,94 kcal/%E (SE 3,12; p~0), M2 -26,70 (SE 3,11); mutlak protein +15,65 kcal/g (SE 0,85; p~0); DXA -0,035 puan/%E (SE 0,021; p=0,086).

## Yorum (sınırlama öncelikli)
%E'nin paydası enerjinin kendisidir: aynı gram protein daha az toplam enerjide daha yüksek %E verir - eğimin negatif bileşeninin bir kısmı aritmetik kurgudur. Mutlak-proteinin pozitif eğimi (+15,6 kcal/g; daha çok yiyen herkes daha çok protein de yer) bu kurguyu görünür kılar: iki eğim birlikte, kaldıraç mekanizmasının recall verisinde aritmetikten ayrışamadığını gösterir. DXA'daki sınırda ters ilişki (p=0,086) zayıf ve kesitseldir; diyet-yapma davranışı ters nedensellik üretebilir. Bu koşum kaldıracı DOĞRULAMAZ da ÇÜRÜTMEZ de; biyobelirteçli (idrar-azotu) tasarımın neden gerekli olduğunu nicelleştirir.

## Tasarıma karşı sapmalar (açık kayıt)
1. Recall proteini != idrar-azotu biyobelirteci (T806 tasarımı); tek 24-saat recall sönümleme + gün-içi varyans taşır.
2. %E payda kurgusu (yukarıda) - betik başlığında önceden kayıtlıydı, duyarlılık analiziyle birlikte raporlandı.
3. UPF-düzeltmeli oran serisi yok (DR1IFF erişilemedi, T815 sürer).
4. İzokalorik protein-seyreltme RCT'si koşulmadı; Ç-63b'nin biyobelirteç/RCT/seri bileşenleri AÇIK kalır.
5. SE: HC1.

## Doğrulama
- Önce başarısız test: tests/test_c63b_protein.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA63B-protein.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok (sonuca ilişkin) - %E-payda uyarısı betik başlığında koşudan önce yazılmıştı; mutlak-protein duyarlılığı da plandaydı.
