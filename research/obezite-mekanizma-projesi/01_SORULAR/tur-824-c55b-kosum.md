# T824 - Ç-55b bileşen A koşumu (anket vekili): GPAQ alanları DXA yağ % ile ters, sedanter pozitif

#aktivite #GPAQ #NEAT #NHANES #DXA #C55b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3047 (D9) | Ç-55b bileşen A (T798, iddia 3021) | Bileşen A in-silico koşuldu (GPAQ alan eşdeğeri) | 1 (skorlama fonksiyonu dizi-girdisine uyarlandı; koşu öncesi yakalandı) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES PAQ I/J (GPAQ) + DXX + DEMO + BMX; MEC ağırlıkları havuzda /2; n=6380 (M1), 5684 (M2 sedanterli).
- Alan skorları (etiket-doğrulanmış değişkenler): iş = PAQ610xPAD615x8 + PAQ625xPAD630x4; ulaşım = PAQ640xPAD645x4; rekreasyon = PAQ655xPAD660x8 + PAQ670xPAD675x4 (MET-dk/hafta, 1000 birimi); sedanter = PAD680 dk/gün (60 birimi).
- Sonuçlar (DXA yağ %): M1 iş -0,017 (p=0,091), ulaşım -0,028 (p=4e-4), rekreasyon -0,025 (p=0,373). M2: iş -0,016 (p=0,044), ulaşım -0,025 (p=0,001), sedanter +0,051/saat-gün (p=6e-5). BMI (M2): yalnız ulaşım anlamlı (-0,027; p=2e-4); rekreasyon sınırda (-0,022; p=0,047).

## Yorum (sınırlama öncelikli)
Alan heterojenliği koşuluyor: ulaşım aktivitesi en tutarlı ters ilişkiyi gösterir; iş (mesleki) DXA ile sınırda ters, rekreasyon DXA ile zayıf. Ancak kesitsel anket verisinde alan farkları meslek/SES yapısı + ters nedensellikle (özellikle rekreasyon: adipozite aktiviteyi azaltır) karışmıştır. Sedanter sürenin DXA ile pozitifliği NEAT-proxy yorumu için zayıf destektir ama BMI'de null'dır. Hiçbiri DLW alan-enerjisi değildir; T798'in DLW-serisi + NEAT ölçümü + BEE mekanizması bileşenleri AÇIK kalır.

## Tasarıma karşı sapmalar (açık kayıt)
1. GPAQ öz-bildirim != DLW alan enerjisi: IAEA DLW veritabanı istek-kapılı (T810 erişilemedi kaydı sürer); anket alanları sürexsiddet çarpımıdır, sosyal-beğenirlik/recall hatası taşır.
2. NEAT ancak kısmen: iş dakikalari + sedanter sure arka-plan kas aktivitesini tam temsil etmez.
3. BEE mekanizması (VA-181) bu koşumda sınanmadı.
4. Kesitsel ters nedensellik (yukarıda). SE: HC1.

## Doğrulama
- Önce başarısız test: tests/test_c55b_alan.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA55B-alan.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
GPAQ skorlama fonksiyonu skaler yazıldı, dizi girdisiyle ilk koşu düştü; numpy-vektörlü hale getirildi (skaler test davranışı korundu).
