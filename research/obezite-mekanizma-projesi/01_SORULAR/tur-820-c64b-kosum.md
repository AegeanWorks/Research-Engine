# T820 - Ç-64b bileşen A koşumu: ferritin-yağ ilişkisi kadınlarda CRP ile açıklanıyor, erkeklerde kalıyor

#ferritin #CRP #demir #NHANES #DXA #C64b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3043 (D9) | Ç-64b bileşen A (T807, iddia 3030) | Bileşen A in-silico koşuldu (CRP-düzeltmeli eşdeğer) | 1 (dropna parantezi yazım hatası koşu öncesi yakalandı) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES FERTIN/HSCRP I/J + DXX + DEMO + BMX; yaş 20-59; MEC ağırlıkları havuzda /2 (ferritin dosyası ağırlıksız; alt-örneklem tanımı sınırlı).
- Maruziyet: log-ferritin (LBXFER, ng/mL - etiket doğrulandı). Birincil modeller cinsiyet-ayrı; M1 logCRP (LBXHSCRP) düzeltmeli, M0 CRP'siz duyarlılık.
- Sonuçlar (DXA yağ %, log-ferritin başına): kadın M0 +0,709 (p=5e-4) → M1 +0,158 (SE 0,192; p=0,410; n=1944). Erkek M0 +0,918 (p=0,007) → M1 +0,689 (SE 0,325; p=0,034; n=900). BMI: kadın M1 +0,052 (n.s.); erkek M1 +0,892 (p=0,006).

## Yorum
Kadınlarda ferritin-yağ ilişkisi CRP düzeltmesiyle siliniyor: akut-faz/inflamasyon taşıması baskın açıklama. Erkeklerde kalıntı ilişki demir depoları ya da ölçülmemiş inflamasyon bileşeni olabilir - kesitsel veri ayırt edemez. CRP düzeltmesi aynı zamanda aracıyı kesebilir (adipozite→CRP→ferritin), bu yüzden M1 'etkisizlik' kanıtı değildir; M0-M1 farkı karıştırıcı/aracı belirsizliğini gösterir.

## Tasarıma karşı sapmalar (açık kayıt)
1. Tek ferritin ölçümü: T807 tasarımı tekrarlı ferritin + hepsidin ister; hepsidin NHANES halka dosyalarında yoktur. Tek ölçüm regresyon sönümlemesi yaratır.
2. CRP tek-ölçüm kovaryatı: kronik düşük-düzey inflamasyonun kalıntı karıştırıcılığı + aşırı-düzeltme riski (yukarıda).
3. Kesitsel: ferritin akut-faz reaktanıdır; yön ayrışmaz.
4. Demir-azaltma RCT'si ve fortifikasyon-ayrıştırması koşulmadı; Ç-64b'nin bu bileşenleri AÇIK kalır.
5. SE: HC1.

## Doğrulama
- Önce başarısız test: tests/test_c64b_ferritin.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA64B-ferritin.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
dropna çağrısında kapanış parantezi eksik yazıldı (sözdizimi, ilk koşuyu düşürdü); koşu öncesi düzeltildi, kayıt temiz koşudandır.
