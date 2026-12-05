> ## ⚠ ÖLÇÜM VE BELİRSİZLİK ŞERHİ (2026-11-30)
> [CDC WHQ225 tanımı](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/WHQ_J.htm), kilo verme girişimi sırasında en az 10 lb kaybetme olaylarının **öz-bildirim sayısını** sorar. Bu ölçüm, her olayın ardından geri alımı veya tamamlanmış kilo döngülerini doğrudan kaydetmez. Raporun aşağıdaki “döngü sayısı” dili bu sınıra tabidir.
>
> Raporda verilen sıralı tahminin %95 güven aralığı −0,22 ile +0,10 yağ yüzdesi puanı/kategori arasındadır; anlamlı pozitif eğilim gösterilmemesi eşdeğerlik, etki yokluğu veya mekanizmanın çürütülmesi değildir. 11+ ile hiç karşılaştırmasının aralığı da −1,71 ile +0,03 puandır. Bu kesitsel karşılaştırma yönü veya nedenselliği belirlemez. İlgili yerel birleştirilmiş veri ve VA06 CSV sonuç dosyası bulunmadığından rakamlar bu çalışma alanında yeniden doğrulanamadı; bu durum analizin geçmişte çalıştırılmadığını göstermez.

# VA-06 · KİLO DÖNGÜSÜ VE VÜCUT KOMPOZİSYONU — ANALİZ RAPORU

**Tarih:** 2026-09-22 · **Kanıt kodu:** D3/E1 (kesitsel, ulusal temsili, ölçümlü DXA, öz-bildirim döngü sayısı)
**Veri:** NHANES 2015–16 + 2017–18 · WHQ (kilo geçmişi) + DXA + BMX + biyobelirteçler · n=9 143 (20–74), DXA alt kümesi n=4 478 (20–59)
**Betik:** [va06_kilo_dongusu.py](betik/va06_kilo_dongusu.py)
**Test ettiği:** [G11](../04_GOZLEMLER/G11-agirlik-kronolojisi.md) R3 ("döngü seviyeyi yükseltir") · [Tur 09](../01_SORULAR/tur-09-gozlem-guduml-literatur.md) Hall × Dulloo sentezi · Dulloo 1997 "collateral fattening"

---

## 1. SORU

Dulloo (1997, Minnesota yeniden analizi): kilo kaybında FFM kaybı → hiperfaji, FFM geri gelene kadar sürer → yağ daha hızlı geri geldiği için **aşım**. Öngörü: kilo döngüsü geçirmiş kişi, **aynı BMI'de daha fazla yağ** taşır.

NHANES **WHQ225** — *"Kilo vermek için 10 lb (4.5 kg) ve üzerini kaç kez verdiniz?"* — ~~doğrudan döngü sayısı~~; kilo verme olayı sayısıdır (yukarıdaki şerh). Öznenin "7'den fazla döngü"sü **6–10 / 11+** kategorilerine düşüyor.

**Birincil sonlanım (veri görülmeden):** DXA toplam yağ % ~ döngü sayısı (sıralı 0–4) + BMI + yaş + cinsiyet + etnik + yoksulluk. Öngörü: katsayı > 0.

## 2. SONUÇ — Dulloo imzası popülasyonda YOK

| Döngü sayısı | n | ağ. % | BMI | kadın | yaş | **DXA yağ % farkı (ref: hiç), sabit BMI** |
|---|---|---|---|---|---|---|
| hiç | 4 262 | 39.7 | 26.3 | %42 | 44 | — |
| 1–2 | 2 644 | 29.7 | 30.3 | %55 | 45 | +0.63 [+0.23, +1.02] p=0.002 |
| 3–5 | 1 409 | 18.4 | 32.3 | %56 | 47 | +0.32 [−0.15, +0.79] p=0.18 |
| 6–10 | 445 | 6.3 | 34.4 | %62 | 50 | +0.28 [−0.52, +1.08] p=0.49 |
| **11+** | 383 | 5.9 | 34.4 | %50 | 51 | **−0.84** [−1.71, +0.03] p=0.058 |

**Sıralı katsayı: −0.058 yağ-% puanı/kategori, %95 GA [−0.22, +0.10], p=0.48.** Erkek −0.03 (p=0.81), kadın −0.15 (p=0.30).

> **Önceden yazılan yorum kuralı:** ≈0 → *"döngü sayısı kompozisyonu işaretlemiyor."* ~~**Kural karşılandı.**~~ Bu kural eşdeğerlik testi içermiyor; bkz. üstteki şerh.
> Aynı BMI'de, 11+ kez kilo vermiş kişi ile hiç vermemiş kişinin yağ yüzdesi ~~**farksız**~~; karşılaştırmada anlamlı fark gösterilmedi — nokta tahmininde en çok döngü yapanlar **hafifçe daha yalın**. Dulloo'nun "collateral fattening" imzası, ulusal temsili DXA verisinde **görünmüyor**.

Desen tekdüze değil: 1–2 döngü +0.63 (anlamlı), sonra düşüyor, 11+ negatif. ~~"Daha çok döngü → daha çok yağ" doz-yanıtı yok.~~ Bu veri ve sıralı model anlamlı bir pozitif eğilim göstermedi; yokluğunu kanıtlamadı.

## 3. İKİNCİL — hepsi aynı yönde: döngü yapanlar aynı BMI'de metabolik olarak **kötü değil**

| Sonlanım | Döngü/kategori | p | Not |
|---|---|---|---|
| DXA gövde yağ % | +0.01 | 0.89 | null |
| DXA yağsız kütle (g) | +395 g | 0.0001 | **boy kontrol edilmedi** — sabit BMI'de uzun boylu daha çok yağsız kütle taşır; yorumlanamaz |
| HbA1c | −0.006 | 0.67 | null |
| **HOMA-IR** | **−3.0 %** | 0.083 | sınırda, **düşük** |
| **İnsülin** | **−3.3 %** | **0.041** | döngü yapanlar aynı BMI'de daha **düşük** insülin |
| TG (açlık) | −0.1 % | 0.92 | null |
| CRP | −1.3 % | 0.44 | null |
| GGT | +0.2 % | 0.84 | null |

## 4. ZİRVEYE MESAFE VE YETİŞKİN KAZANCI — G11 ile çarpıcı paralel

| Döngü | (en yüksek kilo − mevcut) | zirvenin ≤2.5 kg içinde | **(mevcut − 25 yaş kilosu)** |
|---|---|---|---|
| hiç | 5.0 kg | %43 | **+9.1 kg** |
| 1–2 | 7.1 | %32 | +14.5 |
| 3–5 | 7.8 | %30 | +16.6 |
| 6–10 | 8.4 | %31 | **+21.8** |
| 11+ | 11.5 | %23 | **+19.8** |

> **İki bulgu, iki yönde:**
> **(a)** Çok döngü yapanlar zirvelerine **daha uzak** (11.5 kg altında, %23'ü zirvede) — Dulloo'nun "aşım → yeni zirve" öngörüsünün tersi. *Ama* kesitsel: kişi döngüsünün rastgele bir noktasında yakalanıyor; çok döngü yapan, zamanının daha büyük kısmını "vermiş" durumda geçirir.
> **(b)** Çok döngü yapanlar 25 yaşından bu yana **2 kat fazla** kilo almış (+20 vs +9 kg). **Bu, [G11](../04_GOZLEMLER/G11-agirlik-kronolojisi.md)'in dip-yükselme deseninin popülasyon karşılığı.** Ama yön belirsiz: kilo alma eğilimi diyet denemesini üretir (**ters nedensellik**, K7). Bu veriyle ayrılamaz.

## 5. PROJEYE NE SÖYLÜYOR

**1. [Tur 09](../01_SORULAR/tur-09-gozlem-guduml-literatur.md) Hall × Dulloo sentezi AŞAĞI ÇEKİLDİ.**
Sentez: "ketojenik döngüler FFM kaybı yoluyla aşımı büyütür → öznenin dip noktaları bu yüzden yükseliyor olabilir." Bu, Dulloo'nun mekanizmasının sıradan kilo döngülerinde çalıştığını varsayıyordu. Popülasyon verisi: ~~**sıradan döngüler (≥4.5 kg, tekrarlı) sabit BMI'de yağ fazlası bırakmıyor.**~~ Bu veriyle eşdeğerlik ve nedensel etki yokluğu gösterilmemiştir. Minnesota deneyi 24 haftalık yarı-açlık, %25 kütle kaybıydı — aşırı koşul. NHANES döngüleri ılımlı. **Mekanizma aşırı açlıkta gerçek olabilir; sıradan diyetlere genellenmesi bu veriyle desteklenmiyor.**

**2. [G11 R3](../04_GOZLEMLER/G11-agirlik-kronolojisi.md) ("döngünün kendisi seviyeyi yükseltir"):** ~~mekanistik dayanağını kaybetti~~; bu kesitsel analiz mekanizmayı doğrudan sınamaz.
~~Kompozisyon yolu (Dulloo) popülasyonda yok.~~ Kesitsel ölçüm bu mekanizmanın varlığını veya yokluğunu doğrudan sınamaz. R3 hâlâ mümkün ama artık **başka bir mekanizma** gerektiriyor. **R2 (müdahale şiddeti azaldı) öne çıkıyor.**

**3. Ama G11'in gözlemsel deseni popülasyonda var:** çok döngü yapanlar yetişkin hayatlarında 2 kat fazla kilo alıyor. Bu doğru — ~~sadece mekanizması Dulloo değil~~; mekanizma ve yön belirsiz.

**4. [H31](../03_HIPOTEZLER/kartlar/H31-iki-eksen.md)'in "iştah kapatıldığında bile seviyeyi değiştiren ne?" sorusuna Dulloo'nun verdiği aday (FFM → hiperfaji) zayıfladı.** Soru açık kaldı.

**5. Beklenmedik:** Döngü yapanlar aynı BMI'de **daha düşük insülin** (−3.3 %/kategori, p=0.04). Kesitsel; "yakın zamanda vermiş olma" durumu veya diyet davranışıyla ilişkili başka sağlık davranışları açıklayabilir. Keşif düzeyi.

## 6. SINIRLAMALAR

1. **Kesitsel.** Döngü → kompozisyon mu, kolay-yağlanan fenotip → daha çok diyet mi — ayrılamaz. Ama sabit BMI'de ~~kompozisyon farkının olmaması~~; tahmini farkın belirsizliği, her iki yönde de bilgilendirici: eğer fenotip yağlanmaya yatkınsa bile, bu aynı BMI'de daha fazla yağ olarak görünmüyor.
2. WHQ225 öz-bildirim, geriye dönük; "10 lb" eşiği düşük — Minnesota'nın yanında ılımlı.
3. DXA 20–59 yaş.
4. Yağsız kütle sonucu boy kontrolsüz → yorumlanmadı.
5. Düşük-KH × kilo verme olayı etkileşimi (§d): **sonuç yok**. `va06_kilo_dongusu.py` WHD080O ve WHD080D alanlarını `== 1` ile kodluyor; [2015–2016](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/WHQ_I.htm) ve [2017–2018](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/WHQ_J.htm) CDC kod kitaplarında ilgili seçimler sırasıyla **41** ve **13**. Eksik çoklu-yanıt kodları ve WHQ070 soru atlaması ayrı ele alınmadan bu alanlar geçerli ikili değişken sayılmaz. ~~→ VA-06b~~ Mevcut [VA-06b](VA06B-RAPOR.md) bu etkileşim değil, zirve–mevcut ağırlık farkı ile CRP analizidir; bu açık işin kimliği henüz ayrılmadı.
6. İki döngü (2015–18); 2017–Mar2020'de WHQ225 var ama DXA yok.

## 7. AÇIK

| ID | İş |
|---|---|
| ~~VA-06b~~ (kimlik ayrılmalı) | Düşük-KH yöntemi × kilo verme olayı — kodlama ve uygun alt örneklem yeniden tasarlanmalı; mevcut VA-06b ayrı CRP raporudur |
| VA-06c | Yağsız kütle modeline **boy** eklenerek tekrar |
| VA-06d | Longitudinal doğrulama gerekir — NHANES yapamaz; NHANES Epidemiologic Follow-up (NHEFS, 1971→1992) açık mı? |
