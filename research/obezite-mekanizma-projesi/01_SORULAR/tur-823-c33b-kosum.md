# T823 - Ç-33b bileşen A koşumu (vekil): alerji-endikasyonlu ilaç kullanımı DXA yağ % ile pozitif; farmakoloji okuması yasak

#antihistaminik #alerji #H1 #H3 #NHANES #DXA #C33b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3046 (D9) | Ç-33b bileşen A (T776, iddia 2999) | Bileşen A in-silico koşuldu (alerji vekili; H3/H1 değil) | 0 |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES RXQ_RX I/J + DXX + BMX + DEMO; MEC ağırlıkları havuzda /2; n=7459 (maruz 214).
- Maruziyet (vekil): geçen ay ilacı (RXDUSE=1) nedeni 'allergic rhinitis' / 'allergy' / 'hay fever' / 'urticaria' ifadesi içeren kişi. Dermatit/döküntü ifadeleri topikal sulandırmayı önlemek için dışarıda bırakıldı (testte doğrulandı).
- Sonuçlar: DXA yağ % +1,994 (SE 0,525; p=1,5e-4). BMI +0,721 (SE 0,632; p=0,254).

## Yorum (sınırlama öncelikli)
Pozitif DXA farkı farmakolojik (H1 sedasyonu/iştah) okumasına AÇIK DEĞİLDİR: (1) vekil H1/H3 sınıfını, sedatif kuşağı ve dozu ayıramaz; (2) reçetesiz antihistaminikler RXQ'da eksik yakalanır - 'maruz değil' grubu gerçek kullanıcı sızdırır; (3) atopi/alerjik hastalık adipoziteyle ilişkili olabilir (endikasyon karıştırıcılığı). BMI'deki uyumsuzluk (null) DXA bulgusunun kırılganlığını da gösterir. Bu koşum yalnızca alerji-ilacı-kullanan kesitsel farkını belgeler; T776'nın H3 çıkarımı + üç-ligand doz-yanıtı AÇIK kalır.

## Tasarıma karşı sapmalar (açık kayıt)
1. Sınıf ayrımı yok (yukarıda) - tasarım çekirdeği koşulmadı.
2. OTC eksik yakalama: maruziyet yanlış-sınıflandırması büyük; yönü belirsiz (çoğunlukla referans kirlenmesi -> sönümleme beklenir, ama endikasyon karıştırıcılığıyla bileşik etki belirsiz).
3. Kesitsel: atopi-astım komorbiditesi ve ters nedensellik ayrışmaz.
4. SE: HC1. Ç-33b H3/doz-yanıt bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: tests/test_c33b_antihistaminik.py (script+CSV yokken FAIL) - koşum sonrası 2/2 OK.
- Betik rc=0; çıktı 07_ANALIZ/cikti/VA33B-antihistaminik.csv.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok (sonuca ilişkin) - Ç-38b önce tarandı (RHQ'da yalnız 'simdi emziriyor mu' var, süre geçmişi yok) ve alerji vekili seçildi.
