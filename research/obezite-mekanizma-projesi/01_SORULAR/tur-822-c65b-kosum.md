# T822 - Ç-65b bileşen A koşumu (alım vekili): niasin DXA yağ % ile ters, BMI ile ilişkisiz

#niasin #NAD #NHANES #DXA #C65b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3045 (D9) | Ç-65b bileşen A (T808, iddia 3031) | Bileşen A in-silico koşuldu (alım eşdeğeri; biyobelirteç değil) | 0 |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES DR1TOT I/J (1. gün güvenilir recall) + DXX + DEMO + BMX; WTDRD1 havuzda /2; n=6914.
- Maruziyet: DR1TNIAC/10 (10 mg birimi; medyan alım 22,5 mg). Model: DXA yağ % ~ niasin10 + yaş/cinsiyet/ırk/PIR/döngü + enerji (DR1TKCAL); ikincil BMI.
- Sonuçlar: DXA -0,308 puan/10mg (SE 0,097; p=0,0016). BMI +0,123 (SE 0,090; p=0,172). İki sonlanım uyumsuz: DXA kompozisyon-özgül ters ilişki, BMI'de yok.

## Yorum (sapma öncelikli)
Alım ile DXA arasındaki ters ilişki, Ç-65b'nin biyobelirteç sorusunu (1-MNA/NAD-metabolomu) SINAMAZ: 1-MNA metillenmiş atım ürünü olup yüksek/fortifiye maruziyeti ve triptofan kaynaklı endojen NAD sentezini de yansıtır. Ters yön, enerji-düzeltmesine rağmen diyet kalitesi/karıştırıcılarla da açıklanabilir; kesitsel ters nedensellik (diyet yapanların seçimleri) dışlanamaz. BMI uyumsuzluğu (null) DXA bulgusunun yorumunu sınırlar.

## Tasarıma karşı sapmalar (açık kayıt)
1. Alım != biyobelirteç (yukarıda) - tasarımın çekirdek ölçümü (tekrarlı idrar 1-MNA serisi) bu koşumda YOKTUR.
2. Tek 24-saat recall: ölçüm hatası/sonümleme; fortifikasyon kaynağı gıda-düzeyi veri olmadan ayrılamaz (DR1IFF erişilemedi, T815).
3. Niasin-azaltma RCT'si (>=12 hf) ve aşama-aşama fortifikasyon ülke karşılaştırması (VA-191) koşulmadı.
4. SE: HC1. Ç-65b biyobelirteç-seri/RCT/fortifikasyon bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c65b_niasin.py (CSV yokken FAIL) - koşum sonrası 1/1 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA65B-niasin.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok (sonuca ilişkin) - Ç-49b önce tarandı (yerel adenovirüs dosyası yok) ve niasin yolu seçildi; ikisi de tur/commit kaydında açık.
