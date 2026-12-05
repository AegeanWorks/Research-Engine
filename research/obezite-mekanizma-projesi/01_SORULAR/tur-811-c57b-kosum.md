# T811 — Ç-57b bileşen A koşumu: üriner BPA/BPS/BPF DXA yağ % ile pozitif (kadın ψ=+0,31; erkek ψ=+0,53)

#BPA #BPS #NHANES #DXA #C57b #kosum

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3034 (D9) | Ç-57b bileşen A (T800, iddia 3023) | Bileşen A **in-silico koşuldu** (cinsiyet-ayrı, kesitsel eşdeğer) | 1 (kreatinin vakası: LC değişkenleri kullanılamaz bulundu, düzeltmesiz µg/L + açık sapma kaydı) |

> Önceki adım (aynı tur): INDEX DURUM sıkıştırması — T768-T807 tekil satırları 4 aralığa birleştirildi (36.835→35.051 B; §6 hata günlüklerine dokunulmadı).

## Yöntem (ön-planlı betik başlığında)
- Veri: NHANES 2017-18 (I) + 2021-23 (J); EPHPP spot idrar + DXX + DEMO bileşimi; alt-örneklem ağırlıkları havuzda /2; n=2457 (kadın 1216, erkek 1241; DXA kesişimi).
- Maruziyet: log µg/L BPA/BPS/BPF (URXBPH/URXBPS/URXBPF); ondalık skorlarıyla qgcomp-benzeri ortak etki, cinsiyet-ayrı birincil.
- Sonuç: kadın joint ψ=+0,313 (SE 0,124; p=0,011); erkek ψ=+0,529 (SE 0,132; p=5,8e-5). Tek-bileşiklerin altısı da pozitif; ortak model taşıyıcısı kadında BPS, erkekte BPA.

## Tasarıma karşı sapmalar (açık kayıt)
1. Kesitsel + tek spot idrar: T800 tasarımı tekrarlı ölçüm ister. Bisphenoller kısa yarı-ömürlüdür → tek ölçüm sönümleme yaratır; yönler büyüklüklerden güvenilir.
2. Kreatinin düzeltmesi YAPILAMADI: EPHPP dosyalarındaki *LC değişkenleri tanılama koşusunda kullanılamaz bulundu (medyan 0,0; maks 1,0 — yuvarlanmış/bozuk); I/J üriner kreatinini yerel ham veride yok, CDC doğrudan dosya denemeleri (UCR_I, UCR_J, P_UCR_J) HTTP 404 = erişilemedi. Maruziyet bu yüzden düzeltmesiz µg/L; döngü kuklası laboratuvar/döngü kaymasını kısmen emer ama idrar seyreltmesini gidermez.
3. SE: HC1 (T810'daki cluster anomalisi sonrası tutarlı seçim).
4. Ç-57b'nin tekrarlı-ölçüm kohortu + yıllar-trend bileşenleri AÇIK kalır.

## Doğrulama
- Önce başarısız test: `tests/test_c57b_bpa.py` (script+CSV yokken FAIL) → koşum sonrası OK.
- Betik rc=0; çıktı `07_ANALIZ/cikti/VA57B-bpa-karisim.csv`.
- Tam test takımı + kontrol bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
1. İlk sürüm kreatinin-duzeltmeli LC değişkenlerini körü körüne kullanacaktı; n=66'ya çöküş + singular matris uyarıları tanılamayı tetikledi, LC'lerin bozuk olduğu (medyan 0) kanıtlandı ve analiz düzeltmesiz formda + açık sapmayla yeniden koşuldu. Bozuk ilk çıktı üzerine kayıt açılmadı.
