# T817 - Ç-34b bileşen A koşumu: asit-baskılayıcı endikasyonlu ilaç kullanımı DXA yağ % ile güçlü pozitif (ters nedensellik birincil okuma)

#asit #GERD #PPI #NHANES #DXA #C34b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3040 (D9) | Ç-34b bileşen A (T777, iddia 3000) | Bileşen A in-silico koşuldu (prevalent endikasyon eşdeğeri) | 0 (betik yazımında iki sözdizimi hatası koşu öncesi yakalandı) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES 2017-18 (I) + 2021-23 (J); RXQ_RX + DXX + BMX + DEMO; MEC ağırlıkları havuzda /2.
- Maruziyet (vekil): geçen ay ilacı (RXDUSE=1) nedeni (RXDRSD1-3) gastro-esophageal/gastroesophageal reflux, dyspepsia, heartburn, gastric/duodenal/peptic ulcer veya gastritis ifadesi içeren kişi. Bare 'ulcer' kullanılmadı; 'ulcerative colitis' (asit endikasyonu değil) ifade özgüllüğüyle dışarıda. RXDDRGID opak olduğundan H2RA/PPI ayrımı yapılamaz.
- Sonuçlar: DXA yağ % +2,490 (SE 0,436; p=1,1e-8; n=7459; maruz 256). BMI +2,432 (SE 0,586; p=3,3e-5).

## Yorum (öncelik sırasıyla)
1. Ters nedensellik (baskın): adiposite GERD/dispepsi olasılığını artırır; ilaç kullanımı 'hastalığın işareti'dir. Pozitif fark ilaç etkisi olarak okunamaz.
2. Endikasyon karıştırıcılığı düzeltmesi yetersiz: yaş/cinsiyet/ırk/PIR/döngü dışında GERD şiddeti/süresi ölçülmez.
3. Bu koşum, T777 hedef-denemesinin kaldırması gereken karıştırıcılığın büyüklüğünü belgeliyor (+2,5 puan); H2RA-vs-PPI karşılaştırması AÇIK kalır.

## Tasarıma karşı sapmalar (açık kayıt)
1. Prevalent endikasyon vekili: T777 endikasyon-eşleşmiş yeni-kullanıcı hedef-denemesi (H2RA vs PPI, washout) ister; sınıf ayrımı ve yıkama burada yok.
2. Her ilaç asit-baskılayıcı değildir (prokinetik/sukralfat); bazı PP'lerde endikasyon boş olabilir (yanlış-sınıflandırma, yönü belirsiz).
3. Kesitsel: yön ayrışmaz.
4. SE: HC1. Ç-34b hedef-deneme bileşeni AÇIK kalır.
5. Yan etki: VA34B-asit.csv, kontrol §6 VA34 çıktı beklentisini de karşılar (bkz. commit gövdesi).

## Doğrulama
- Önce başarısız test: tests/test_c34b_asit.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA34B-asit.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok (sonuca ilişkin) - üretim betiğinde iki yazım hatası (kapanışsız satır, artık çağrı) betik çalıştırılmadan önce düzeltildi; sonuçlar ilk temiz koşudan.
