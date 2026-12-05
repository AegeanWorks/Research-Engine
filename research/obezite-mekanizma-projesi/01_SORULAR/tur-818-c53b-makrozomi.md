# T818 - Ç-53b makrozomi serisi koşumu (+1,9 puan, anlamlı değil) + VA30-33 hükmü (uydurma betik yok)

#makrozomi #NHANES #RHQ #C53b #VA30 #kontrol

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3041 (D9) | Ç-53b sergi bileşeni (T796, iddia 3019); kontrol VA30-33 kalemleri | Sergi bileşeni koşuldu; VA30-33 için dürüst hüküm: açık bırakma | 0 (betik başlığındaki taslak kalıntısı koşu sonrası temizlendi; sayı değişmedi) |

## VA30-33 hükmü (bu turda değerlendirildi, betik YAZILMADI)
VA30/31/32/33 raporlarının dördü de projenin kendi düzeltme bayraklarını taşır: 'VERİSİZ SPEKÜLASYON - hiç NHANES verisi kullanmıyor' (VA30-32) ve doğrulanamaz kaynak iddiası (VA33, kısmen 2026-09-26'da kaynaklandı). Bunlar analiz çıktısı değil teori notlarıdır; 'yeniden-yapım betiği' yazmak hiç yapılmamış analizleri varmış gibi göstermek olurdu (T739/T767'deki reddin aynısı). Kontrolün bu 4 bulgusu (betik-yok) dürüstçe AÇIK kalır; ileride bu hipotezler gerçek veriyle sınanırsa betikler o zaman, yeni VA numaralarıyla yazılır.

## Ç-53b sergi yöntemi (ön-planlı betik başlığında)
- Veri: NHANES RHQ H/I/J + DEMO; 20+ kadınlar, RHQ131=1 (kodlama RHQ160>0 ile iç-doğrulandı: RHQ131=1'de %100, =2'de %0).
- Sonlanım: RHD173 geçerli yaş (10-60) varlığı = hiç 9 lb+ doğum (999 reddi hariç). Döngü-içi MEC ağırlıkları; doğrudan yaş-standartlaştırma (10'ar yıllık bantlar, havuz dağılımı standart); SE etkin-n tabanlı.
- Sonuçlar: ham %15,14 / %16,29 / %17,26 (H/I/J); standartlaştırılmış %15,28 / %16,19 / %17,21; trend (J-H) +1,934 puan (SE 1,124; z=1,72 - %5 düzeyinde anlamlı değil).

## Tasarıma karşı sapmalar (açık kayıt)
1. Öz-bildirim: 9 lb eşiği geri-çağrım/ufak yuvarlamaya duyarlı; prevalans düzeyi yanlı olabilir, döngüler arası karşılaştırılabilirlik öz-bildirim biçimi sabitken görece güvenilir.
2. Yalnız hiç/herhangi bilgisi var (sayı yok); RHD173 yalnız ilk makrozomik doğum yaşını taşır.
3. T796'nın fetal/maternal ayrışık MR + gebelik-aralığı (IPI) bileşenleri koşulmadı (genetik/gebelik-tarihi verisi bu dosyalarda yok).
4. SE'ler tasarım-tabanlı değildir (etkin-n yaklaşık); trend z'si bu yaklaşıklıkla raporlandı.
5. Ç-53b MR/IPI bileşenleri AÇIK kalır; kontrol bu turda 10'da kalır (beklenen).

## Doğrulama
- Önce başarısız test: tests/test_c53b_makrozomi.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA53B-makrozomi.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Betik başlığına yazım sırasında yarım kalmış bir taslak satırı sızdı; koşu sonrası fark edilip temizlendi, sayılar değişmedi (yeniden koşumla doğrulandı).
