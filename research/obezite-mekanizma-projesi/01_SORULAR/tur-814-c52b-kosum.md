# T814 - Ç-52b bileşen A koşumu: bırakma-süresi grupları DXA yağ %'de hiç-içmeyenlerin altında; kesitsel gradyan yok

#sigara #birakma #NHANES #DXA #C52b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3037 (D9) | Ç-52b bileşen A (T795, iddia 3018) | Bileşen A in-silico koşuldu (kesitsel bırakma-süresi eşdeğeri) | 1 (ALQ_I yokluğu: döngüler H+J'ye çevrildi; boş grup singularitesi giderildi) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES 2015-16 (H) + 2021-23 (J); DEMO+DXX+SMQ+DR1TOT+ALQ; yaş 20-59; n=4890 (M1), 4610 (M2 enerji-tamamlı).
- Durum: hiç (SMQ020=2), güncel (SMQ040=1/2), eski (SMQ040=3; dosya etiketlerinden doğrulandı). Bırakma süresi SMQ050Q miktar x SMQ050U biriminden (1=gün,2=hafta,3=ay,4=yıl; dağılım sağlaması: gün<=71, hafta<=14, ay<=36, yıl<=49; 66666/99999 geçersiz).
- Sonuçlar (DXA yağ %, referans hiç-içen): M2 güncel -1,912 (p=4,1e-6), <1y -2,704 (p=0,002), 1-4y -0,400 (n.s.), 5-9y -2,244 (p=0,021), >=10y -0,668 (n.s.). M1'de de tamamı negatif. Bırakma-sonrası kazanç gradyanı kesitsel olarak görünmüyor; örüntü monoton değil (5-9y tekrar negatif).

## Tasarıma karşı sapmalar (açık kayıt)
1. Kesitsel: T795 prospektif bırakma-tarihli DXA kohortu ister; bu koşum ölçüm-anı süre gruplamasıdır. Ters nedensellik/seçim (bırakanların farklı SES/sağlık profili) gradyanı bozabilir; sonuç 'bırakmak kilo aldırmaz' kanıtı DEĞİLDİR.
2. CHRNA5-MR koşulmadı: yerel genotip verisi yok. PAF sınırı bu koşumdan çıkmaz.
3. Döngü seçimi: ALQ_I yerel ham veride yok; CDC doğrudan denemesi (ALQ_I.xpt) HTTP 404 = erişilemedi. Alkol içeren döngüler H+J kullanıldı (2015-16 + 2021-23), ağırlıklar /2.
4. Enerji tek 24-saat recall (DR1TKCAL); alkol ALQ130 (içmeyende 0).
5. n<10 gruplar (eski_sureYok n=3, diger n=0) modele alınmadı (singularite); sayımlar tur çıktısında kayıtlı.
6. SE: HC1.
7. Ç-52b'nin kohort/MR/PAF bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c52b_sigara.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA52B-sigara-birakma.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
1. İlk sürüm ALQ_I'ın yerel varlığını varsaydı (yokmuş); CDC 404 ile erişilemedi kayda geçti, döngüler H+J'ye çevrildi. Boş 'diger' grubu singular matris verdi - n<10 eleme ile giderildi. Bozuk ara çıktılar üzerine kayıt açılmadı.
