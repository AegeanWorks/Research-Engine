# T815 - Ç-36b bileşen A koşumu: antibiyotik-endikasyonlu ilaç kullanımı DXA yağ % ile ilişkisiz (sıfır); Ç-46b yolu erişilemedi olarak kayda geçti

#antibiyotik #enfeksiyon #NHANES #DXA #C36b #C46b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3038 (D9) | Ç-36b bileşen A (T779, iddia 3002); Ç-46b denemesi (T789, 3012) | Bileşen A in-silico koşuldu (sıfır sonuç); Ç-46b yolu erişilemedi belgelenerek kapatılmadı AÇIK bırakıldı | 1 (metin birleştirme parantezi sözdizimi hatası, koşu öncesi düzeltildi) |

## Önce: Ç-46b NNS yolu neden koşulmadı (erişilemedi kaydı)
- Yerel 07_ANALIZ/veri/ham/DR1IFF_*.xpt dosyalarının tamamı 20.905 baytlık CDC 'Page Not Found' HTML sayfalarıdır (T765 toplu indirmesinde hata sayfaları .xpt olarak kaydedilmiş); XPT olarak okunamazlar.
- CDC doğrudan dosya desenleri denendi: Public/2017/DataFiles (HTTP 404), nchs/nhanes/2017-2018 (HTTP 200 ama aynı soft-404 HTML), küçük-harf desen (404). ALQ_I da aynı şekilde erişilemediydi (T814).
- DR1TOT (I/J) etiket taramasında tatlandırıcı/NNS değişkeni yok.
- Sonuç: NNS gıda-kodu tanımı yerel+doğrulanabilir veriyle kurulamaz; uydurma kod listesi kullanılmadı (protokol). Ç-46b in-silico bileşeni AÇIK kalır; gerçek DR1IFF + FNDDS sözlüğü edinildiğinde yeniden açılabilir.

## Ç-36b yöntemi (ön-planlı betik başlığında)
- Veri: NHANES 2017-18 (I) + 2021-23 (J); RXQ_RX + DXX + BMX + DEMO; MEC ağırlıkları havuzda /2.
- Maruziyet (vekil): geçen ay ilacı (RXDUSE=1) nedeni (RXDRSD1-3) enfeksiyon anahtarı içeren kişi (pneumonia/urinary tract/sinusitis/bronchitis/cellulitis/streptococcal/pharyngitis/otitis/abscess/infection). RXDDRGID opak olduğundan ilaç sınıfı doğrulanamaz (T813 ile aynı kural).
- Sonuçlar: DXA yağ % -0,156 (SE 0,610; p=0,798; n=7459; maruz 208). BMI -0,187 (SE 0,704; p=0,791).

## Tasarıma karşı sapmalar (açık kayıt)
1. Endikasyon vekili: bu nedenlerdeki her ilaç antibiyotik değildir (örn. viral bronşit); sınıf/pencere ayrımı yok.
2. Geçen-ay prevalent penceresi: ölçüm akut hastalık döneminde olabilir (iştah/sıvı etkileri).
3. T779 tasarımı sınıf/pencere yeni-kullanıcı kohortu + mikrobiyom aracılığı ister; ikisi de koşulmadı.
4. Aralık geniş (±1,2 puan): 'etki yok' kanıtı değil; orta etkiler dışlanamaz.
5. SE: HC1. Ç-36b kohort/mikrobiyom + Ç-46b bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c36b_antibiyotik.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA36B-antibiyotik.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
1. Metin birleştirmede açılış parantezi eksik yazıldı (SyntaxError ilk koşuyu düşürdü); koşu öncesi düzeltildi. DR1IFF yer-tutucu dosyaları ilk bakışta geçerli sanılacaktı - boyut + içerik denetimiyle yakalandı, bozuk dosyalar üzerine analiz kurulmadı.
