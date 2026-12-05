# T812 — Ç-56b bileşen A koşumu: üriner ftalat metabolitleri DXA yağ % ile pozitif (joint ψ=+0,41)

#ftalat #DEHP #DINCH #NHANES #DXA #C56b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3035 (D9) | Ç-56b bileşen A (T799, iddia 3022) | Bileşen A **in-silico koşuldu** (kesitsel eşdeğer) | 0 |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES 2017-18 (I) + 2021-23 (J); PHTHTE spot idrar + DXX + DEMO; alt-örneklem ağırlıkları havuzda /2; n=2458 (DXA kesişimi).
- Maruziyet: log µg/L; DEHP molar toplamı (MEHP+MEHHP+MEOHP+MECPP µmol/L) + MEP/MBP/MiBP/MCOH(DINCH)/MCOP.
- Sonuç: joint ψ=+0,406 (SE 0,094; p=1,4e-5). Tek-bileşiklerin altısı da pozitif (DEHPmolar +0,889; MBP +0,804); ortak modelde MBP taşıyıcı, MiBP anlamsız negatif ağırlık. DINCH metaboliti MCOH tek-bileşikte +0,500 (p=0,019) — yedek malzeme de pozitif yönde (kesitsel; nedensel okunmaz).

## Tasarıma karşı sapmalar (açık kayıt)
1. Kesitsel + tek spot idrar: T799 tasarımı tekrarlı metabolit ölçümü + ICC düzeltmesi ister; metabolit yarı-ömürleri kısa → sönümleme beklenir.
2. Kreatinin düzeltmesi yok: *LC değişkenleri Ç-57b'de (T811) tanılandığı gibi kullanılamaz (medyan 0/maks 1); I/J üriner kreatinini yerel veride yok.
3. SE: HC1 (T810/T811 ile tutarlı).
4. Ç-56b'nin tekrarlı-ölçüm/ICC düzeltmeli bileşeni AÇIK kalır.

## Doğrulama
- Önce başarısız test: `tests/test_c56b_ftalat.py` (script+CSV yokken FAIL) → koşum sonrası OK.
- Betik rc=0; çıktı `07_ANALIZ/cikti/VA56B-ftalat-karisim.csv`.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok — ilk koşu temizdi; kreatinin/LC vakası T811'de tanılanmış olduğundan bu turda varyant denemeden düzeltmesiz form + açık sapmayla koşuldu.
