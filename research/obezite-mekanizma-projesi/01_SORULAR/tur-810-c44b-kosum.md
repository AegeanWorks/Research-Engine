# T810 — Ç-44b bileşen A koşumu: NHANES PFAS karışımı DXA yağ % ile ters ilişkili (joint ψ=−0,65)

#PFAS #NHANES #DXA #qgcomp #C44b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3033 (D9) | Ç-44b bileşen A (T787, iddia 3010) | Bileşen A **in-silico koşuldu** (kesitsel eşdeğer) | 1 (cluster-SE anomalisi yakalandı, HC1'e geçildi) |

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES 2017-18 (I) + 2021-23 (J); PFAS alt-örneklem ağırlıkları havuzda /2; DXA toplam yağ % = DXDTOFAT/DXDTOTOT×100; yaş 8-59 (DXA aralığı + PFAS alt-örneklemi kesişimi), n=1930.
- Maruziyet: 6 analit log ng/mL; PFOA=n-PFOA+b-PFOA, PFOS=n-PFOS+Sm-PFOS; ondalık skorlarıyla qgcomp-benzeri ortak etki (ψ = katsayı toplamı) + yaş/cinsiyet/ırk/PIR/döngü.
- Birincil sonuç: **joint ψ = −0,652 (HC1 SE 0,097; p≈1,8×10⁻¹¹)**. Ortak modelde PFNA +0,566 ile tek pozitif; tek-bileşik modellerin altısı da negatif.

## Tasarıma karşı sapmalar (açık kayıt)
1. Kesitsel: T787 tasarımı prospektif kohort + yağ biyopsisi ister; bu koşum serum-tek-ölçüm kesitsel eşdeğerdir (PFAS yarı-ömrü uzun ama tasarım sapmasıdır).
2. SE yöntemi değişti: WLS + PSU-cluster bu veride inanılmaz küçük SE üretti (örn. tekil PFDA t≈−40; naive WLS SE 0,22'ye karşı cluster 0,03) → **HC1 robust SE** kullanıldı. Tam tasarım-tabanlı (strata+PSU+weight) Taylor SE statsmodels sarmalıyla yok; bu bir sınırlamadır.
3. Yeni döngülerde cinsiyet değişkeni RIDSEX→RIAGENDR; betikte eşlendi.

## Yorum
Ters yön, Ç-44b'nin "obezogen → pozitif" beklentisinin tersi. Olası açıklamalar: (i) seyreltme/geri-nedensellik — serum konsantrasyonu yağ kütlesine göre seyrelir; (ii) yaş-birikimi: PFAS yaşla birikir, yağ % yaşla doğrusal olmayan ilişki kurar (doğrusal yaş yetersiz olabilir); (iii) kesitsel ters nedensellik. **Ç-44b'nin prospektif seri ölçüm + biyopsi bileşenleri açık kalır; bu koşum onları kapatmaz.**

## Doğrulama
- Önce başarısız test: `tests/test_c44b_pfas.py` (script+CSV yokken FAIL) → koşum sonrası 2/2 OK.
- Betik rc=0; çıktı `07_ANALIZ/cikti/VA44B-pfas-karisim.csv` (joint_psi satırı + 6 bileşik + 6 tekil).
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
1. İlk koşuda WLS+PSU-cluster SE'lerine güvenmedim, tanıladım (naive/cluster karşılaştırması) ve HC1'e geçtim — yanlış SE ile kayıt açılmadı. RIDSEX/RIAGENDR yeniden-adlandırma KeyError'ı ilk koşuda yakalandı.
