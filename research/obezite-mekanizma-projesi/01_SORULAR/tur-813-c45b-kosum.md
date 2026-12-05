# T813 - Ç-45b bileşen A koşumu: psikotropik-endikasyonlu ilaç kullanımı DXA yağ % ile pozitif; PHQ-9 düzeltmesi farkı yarıya indirir

#psikotropik #antidepresan #NHANES #DXA #C45b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3036 (D9) | Ç-45b bileşen A (T788, iddia 3011) | Bileşen A in-silico koşuldu (prevalent-kullanım eşdeğeri) | 1 (DPQ sütun-ad aralığı hatası yakalandı-düzeltildi; sonuç değişmedi) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES 2017-18 (I) + 2021-23 (J); RXQ_RX + DXX + BMX + DPQ + DEMO; MEC ağırlıkları havuzda /2.
- Maruziyet (vekil): geçen ay ilacı (RXDUSE=1) bildirilen nedeni (RXDRSD1-3) depresyon/anksiyete/bipolar/şizofreni/panik/obsesif anahtarlarından birini içeren kişi. RXDDRGID opak Multum kimlikleridir ('d03827' vb., dosyada etiket yok) - ilaç sınıfı yerel veriyle doğrulanamaz; tanım bu yüzden endikasyon vekilidir ve betik başlığında açıkça etiketlidir.
- Sonuçlar (DXA yağ %): Model 1 +1,571 (SE 0,411; p=1,3e-4; n=7459; maruz 505); Model 2 (+PHQ-9) +0,828 (SE 0,467; p=0,076; n=4642; maruz 436). BMI: M1 +1,599 (p=8,9e-4), M2 +0,982 (p=0,072). PHQ-9 düzeltmesi farkı yaklaşık yarıya indirir - endikasyon karıştırıcılığı ana tehdit, kalıntı fark sınırında.

## Tasarıma karşı sapmalar (açık kayıt)
1. Prevalent-kullanım: T788 tasarımı yeni-kullanıcı kohortu + nüfus-atfedilebilir kesir (PAF) sınırı ister; bu koşumdan PAF ÇIKMAZ. Dayanıklılık sapması (eriyen-hassaslar) olası.
2. Endikasyon vekili: trisiklik ağrı için, bupropion sigara-bırakma için vb. postalar ayrışmaz; maruziyet yanlış-sınıflandırması var, yönü belirsiz.
3. Kesitsel çift-yönlülük: depresyon-adiposite ayrışmaz.
4. PHQ-9 (DPQ) yalnız 12+ yaşta; Model 2 alt-örneklemi küçülür (n 7459-4642).
5. SE: HC1 (T810 sonrası tutarlı seçim).
6. Ç-45b'nin yeni-kullanıcı kohortu + PAF bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c45b_psikotropik.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA45B-psikotropik.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
1. PHQ madde sütun adı üretiminde aralık hatası (DPQ0010 vs gerçek DPQ010) ilk koşuyu düşürdü; DataFrame.between'in olmadığı da yakalandı. İkisi de koşu öncesi düzeltildi, tahminler düzeltme öncesi/sonrası aynı (1,571/0,828). Yanlış ara çıktı üzerine kayıt açılmadı.
