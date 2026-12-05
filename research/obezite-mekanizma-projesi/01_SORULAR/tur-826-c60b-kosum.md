# T826 - Ç-60b bileşen A koşumu (alım vekili): 18:2 alımı DXA yağ % ile ilişkisiz + INDEX sıkıştırması

#linoleat #omega6 #NHANES #DXA #C60b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3049 (D9) | Ç-60b bileşen A (T803, iddia 3026) | Bileşen A in-silico koşuldu (alım eşdeğeri; serum akışı değil) | 0 |

## Önce: INDEX DURUM sıkıştırması
T808-T824 tekil satırları iki aralığa birleştirildi (T808-T817: 3031-3040; T818-T824: 3041-3047); T825 tekil bırakıldı. 36.074→35.120 bayt (pay 790→1744). §6 hata günlüklerine dokunulmadı.

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES DR1TOT I/J (1. gün güvenilir recall) + DXX + DEMO + BMX; WTDRD1 havuzda /2; n=6914.
- Maruziyet: DR1TP182/10 (10 g/gün; medyan 15,0 g). Model: DXA yağ % ~ linoleat10 + yaş/cinsiyet/ırk/PIR/döngü + enerji; ikincil BMI.
- Sonuçlar: DXA -0,012 (SE 0,142; p=0,934). BMI -0,110 (SE 0,140; p=0,433). İkisi de sıfır; aralıklar orta etkileri dışlamıyor.

## Tasarıma karşı sapmalar (açık kayıt)
1. Alım != serum akışı: T803 tasarımı tekrarlı serum LA/oksilipin akımı + FADS tabakalaması ister; diyet alımı adipoz dönüşümü/uzama-doymama/oksidasyonu yansıtmaz.
2. Tek 24-saat recall: ölçüm hatası (sönümleme); DR1TP182 izomerleri birleştirir (LA + diğer 18:2).
3. AA/DGLA ayrımı ve eşleşmiş adipoz-serum serisi koşulmadı; Ç-60b'nin bu bileşenleri AÇIK kalır.
4. Kesitsel ters nedensellik. SE: HC1.

## Doğrulama
- Önce başarısız test: tests/test_c60b_linoleat.py (CSV yokken FAIL) - koşum sonrası 1/1 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA60B-linoleat.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok (sonuca ilişkin) - betik ilk temiz koşuda çalıştı; INDEX sıkıştırması koşumdan önce, ayrı adım olarak yapıldı.
