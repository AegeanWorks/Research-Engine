# VA-03e: HbA1c Seküler Artışının Antidiyabetik İlaç Kontrolü

**Durum:** ✅ Tamamlandı · **Tarih:** 2026-09-25 (düzeltildi)
**Veri:** Birleşik NHANES 2001–2023 (Mart 2020 dahil), n=41 395 (HbA1c)
**Betik:** [va03e_ilac_kontrolu.py](betik/va03e_ilac_kontrolu.py) · **Ham çıktı:** [`cikti/va03e_ilac_kontrolu.csv`](cikti/va03e_ilac_kontrolu.csv)

---

> ## ⚠ DÜZELTME KAYDI (2026-09-25)
> Bu dosyanın önceki sürümü **n=44 822 / +0.0934** (tüm katılımcılar) ve **n=40 282 / +0.0717** (ilaçsız grup) diyordu. Bu sayılar **betiğin ürettiği `va03e_ilac_kontrolu.csv` dosyasıyla uyuşmuyordu** — CSV'nin verdiği doğru sayılar aşağıdadır. En olası açıklama: analiz, `RXQ_RX_L` (2021-2023) döngüsünün **ilaç adı hiç taşımadığı** düzeltmesi olmadan yeniden çalıştırılmış — bu döngüdeki herkes yanlışlıkla "ilaç kullanmıyor" sayılmış, bu da hem toplam n'yi hem de "ilaçsız" grubun ortalama HbA1c eğilimini yukarı çekmiş olabilir (bkz. [INDEX §4.3](../INDEX.md), "`RXQ_RX_L` ilaç adı yayımlamıyor" tuzağı). Aşağıdaki sayılar CSV'den alınmıştır ve doğrudur.

## 1. Arka Plan ve Soru

[VA-05](VA03-RAPOR.md)'te BMI ve yaş sabit tutulduğunda popülasyonun HbA1c'sinin zamanla arttığı bulunmuştu (1988–2016 zinciri, +0.085 puan/10 yıl). Bu bulgunun en bariz rakip açıklaması **kontrol edilmemişti**: son 20 yılda antidiyabetik ilaç kullanımı arttı, ve tedavi HbA1c'yi düşürür.

**Soru:** Antidiyabetik kullanan herkesi analizden çıkarırsak, geriye kalan "tedavisiz" popülasyonda hâlâ zamana bağlı (BMI'dan bağımsız) bir HbA1c artışı görülüyor mu?

**Analiz öncesi yanlılık yönü:** Tedavi HbA1c'yi düşürür; tedavi oranı arttıysa bu, ölçülen eğilimi **aşağı** çekmelidir. Yani ilaç kontrolü sonrası eğilimin **kaybolmaması, hatta büyümesi** beklenirdi — ama ikinci bir mekanizma (tanı genişledikçe "tedavisiz" grubun daha sağlıklıya doğru seçilmesi) ters yönde çalışabilirdi. Bu yüzden test gerekliydi.

## 2. Bulgular (CSV'den doğrulanmış)

`HbA1c ~ YIL10 + BMI + yaş + cinsiyet + etnik`, WLS, MEC ağırlığı, PSU-kümeli robust SE.

| Grup | n | %/10 yıl | %95 GA | p |
|---|---|---|---|---|
| **A · tüm katılımcılar** | 41 395 | **+0.0590** | [+0.0367, +0.0814] | <0.0001 |
| **B · antidiyabetik kullanmayanlar** | 37 100 | **+0.0409** | [+0.0252, +0.0567] | <0.0001 |
| **C · ilaç yok ve tanı yok (en katı)** | 36 217 | **+0.0412** | [+0.0264, +0.0560] | <0.0001 |
| D · yalnızca antidiyabetik kullananlar | 4 295 | −0.0762 | [−0.2147, +0.0623] | 0.28 (ns) |

Aynı dönemde antidiyabetik kullanım prevalansı **%4.8 → %9.7** (ikiye katlandı).

**Açlık glukozu (aynı model, mg/dL/10 yıl):** A = +3.15 (n=18 805, p<0.0001); C = +2.29 (n=16 452, p<0.0001).

## 3. Yorum

**B, A'nın %69'u** (0.0409/0.0590). Ham eğilimin yaklaşık üçte biri tedavi/tanı havuzunun büyümesinden geliyor; **üçte ikisi tedavisiz nüfusta gerçek bir kayma**. B ve C'nin neredeyse aynı çıkması (0.0409 vs 0.0412) iki farklı dışlama tanımının aynı yanıtı vermesi bakımından güven verici.

**Karar:** HbA1c'nin obeziteden bağımsız olarak zamanla yükseldiği bulgusu **ilaç kullanımı artışı argümanına karşı büyük ölçüde ayakta kalmıştır** — ama büyüklüğü ham tahminin (~%59) yaklaşık **üçte ikisi** olarak düzeltilmelidir, "tamamen onaylanmıştır" değil.

> **⚠ Bu bulgu tek başına hangi çevresel/hücresel mekanizmanın sorumlu olduğunu göstermez.** "Toksinler, ultra işlenmiş gıdalar, niasin/fruktoz artışı" gibi adaylar bu analizle **desteklenmez**; bu analiz yalnızca *bir şeyin* BMI'dan bağımsız olarak metabolik sağlığı kötüleştirdiğini gösterir. Hangi aday olduğu ayrı, tek tek test edilmelidir (bkz. [VA-17](VA17-RAPOR.md), [VA-21](VA21-RAPOR.md) — ikisi de kendi alanlarında Z1'de başarısız oldu).

## 4. Sınırlamalar

1. **Pencere 2001–2023**'tür, VA-05'in 1988–2016 zincirinin **ilaç kontrollü tekrarı değildir** — o açık iş hâlâ VA-03f olarak duruyor.
2. İlaç eşleşmesi etken madde adına göre; liste eksikse karıştırıcı eksik temizlenir → test muhafazakâr.
3. Reçete ≠ kullanım (uyum ölçülmüyor). Kesitsel; nedensellik yok.
4. Seçilim tam çözülmedi — tedavisiz grubun bileşimi zamanla değişiyor olabilir; bu analiz o seçilimi sınırlar, çözmez.

## 5. Üretilen

`cikti/va03e_ilac_kontrolu.csv` — 12 model × (tanım, pencere, n, katsayı, GA, p)
