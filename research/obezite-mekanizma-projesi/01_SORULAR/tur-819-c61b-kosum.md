# T819 - Ç-61b bileşen A koşumu (miktar vekili): karbonhidrat %E DXA yağ % ile ilişkisiz; BMI'de küçük ters

#karbonhidrat #GI #NHANES #DXA #C61b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3042 (D9) | Ç-61b bileşen A (T804, iddia 3027) | Bileşen A in-silico koşuldu (miktar eşdeğeri; GI değil) | 1 (BMI modelinde eksik-değer düşürme unutulmuş, NaN katsayı yakalandı-düzeltildi) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES DR1TOT I/J (1. gün, DR1DRSTZ=1) + DXX + DEMO + BMX; WTDRD1 havuzda /2; n=6914.
- Maruziyet: karb%E = 4*DR1TCARB/DR1TKCAL*100 (medyan %49,1); ikincil seker%E (medyan %20,1). Nutrientler dosya etiketlerinden doğrulandı.
- Sonuçlar: DXA yağ % - karb M1 +%0,001 (p=0,948), M2 +%0,012 (p=0,275); seker M2 -%0,001 (p=0,898) - birincil sıfır. BMI M2 -%0,026 (p=0,032) küçük ters.

## Tasarıma karşı sapmalar (açık kayıt)
1. MİKTAR ≠ GI: T804 düşük-GI RCT ister; DR1TOT'ta GI değişkeni yoktur. Bu koşumdan hiçbir GI sonucu ÇIKARILAMAZ; lif düzeltmesi (M2) kalitenin kısmi vekilidir, GI değildir.
2. UPF düzeltmesi yok (DR1IFF erişilemedi, T815 kaydı sürer); işlenmiş-gıda karıştırıcılığı açık.
3. Tek 24-saat recall: gün-içi varyans geniş, sönümleme beklenir; diyet-yapma davranışı ters nedensellik yaratabilir (BMI'deki küçük ters bu örüntüyle uyumlu).
4. İnsülin-kelepçe alt-çalışması, düşük-GI RCT'si ve net-GL ülke serisi (VA-187) koşulmadı.
5. SE: HC1. Ç-61b GI/kelepçe/RCT/seri bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c61b_karbonhidrat.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA61B-karbonhidrat.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
1. İlk sürüm dropna parantezini kapatmamış (sözdizimi) ve BMX birleştirmesini unutmuştu; BMI modelinde eksik BMXBMI satırları NaN katsayı verdi - hepsi koşu öncesi yakalandı. Kayda geçen sayılar düzeltme sonrası temiz koşudandır.
