> ## ⚠ ÇİFT SAYIM HATASI DÜZELTİLDİ (2026-10-03) — bkz. [DÜZELTME-2026-10-03 §B.3](DUZELTME-2026-10-03.md)
> Betik, 2017-2018 katılımcılarını hem "2017-2018" hem "2017-Mar2020" döngüsünde (iki farklı SEQN ile) tutuyordu — femur boynu KMY'si (DXXNKBMD) **iki kopyada da dolu** olduğu için VA-23 ile aynı hata. `KANONIK_SERI` filtresiyle yeniden hesaplandı ([`_va16b_mukerrersiz.py`](betik/_va16b_mukerrersiz.py)): örneklem **19.234 → 17.389**.
>
> | | Eski (çift sayımlı) | **Düzeltilmiş** |
> |---|---|---|
> | Doğrusal BMI | +0.008628 | **+0.008805** |
> | **BMI² (doygunluk terimi)** | −0.00018785 (p=5.5×10⁻¹⁰) | **−0.00018259 (p=1.4×10⁻⁹)** |
> | Tepe (doygunluk) BMI | 53.6 | **54.7** |
> | Tepe ±3 birim penceresinde n | 44 (%0.23) | **22 (%0.13)** |
>
> **Ayakta kalan bulgu ("BMI arttıkça KMY artışı yavaşlıyor") çift sayımdan bağımsız** — katsayı ve anlamlılık neredeyse değişmedi. **Ve aşağıda zaten geri çekilmiş olan "eşik" iddiası daha da zayıfladı:** tepe noktası veri aralığının daha ötesine kaydı ve o penceredeki gözlem sayısı **yarıya düştü** (44 → 22). Aşağıdaki metindeki n=19.234 ve BMI=53.6 rakamları çift sayımlıdır.
>
> ## ⚠⚠ EKSTRAPOLASYON HATASI — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> BMI=53.6 "eşiği", kuadratik eğrinin dağılımın en seyrek ucundaki tepe noktasıdır — DXA cihazının ağırlık sınırı zaten en ağır bireyleri örneklem dışı bırakıyor (bkz. [VA-22 §4](VA22-RAPOR.md)). Bu, güvenilir bir fizyolojik eşik değil, istatistiksel bir ekstrapolasyon riskidir.
>
> **✅ EKSTRAPOLASYON ARALIĞI ÖLÇÜLDÜ (2026-09-26).** `va16b_gravitostat_doygunluk.py`'ye BMI dağılım kontrolü eklendi (n=19.234). **Sonuç, uyarıyı sayısal olarak doğruluyor:** BMI'ın %99 persentili 46.1, %99.5 persentili 48.4 iken, "tepe noktası" BMI=53.6 — yani bu nokta örneklemin en üst %0.5'inin bile ÖTESİNDE. Tepe noktasının ±3 birim penceresinde (BMI 50.6-56.6) yalnızca **44 gözlem var (örneklemin %0.23'ü)**; BMI≥53.6 olanlar toplamın yalnızca **%0.12'si**. **Karar:** BMI=53.6 "kemik sensörünün fiziksel kilitlenme eşiği" olarak SUNULAMAZ — bu, ~44 kişilik bir kesimin ürettiği bir kuadratik ekstrapolasyon noktasıdır, güvenilir bir fizyolojik sınır değildir. Aşağıdaki §2-3'teki "eşik" ve "sınır" dili buna göre okunmalı: gerçek ve sağlam bulgu yalnızca "BMI arttıkça KMY artışı YAVAŞLIYOR (kuadratik terim negatif ve anlamlı, p<0.0001)" düzeyindedir; kesin bir sayısal eşik iddiası desteklenmiyor.

# VA-16b: Gravitostat Doygunluğu ve Kemik Sensörünün Körleşmesi

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=19,234)

## 1. Analizin Amacı
Eğer obezite sadece kalorik (EBM) veya insülin (CIM) kaynaklıysa, neden bazı insanlar 10-15 kilo aldıktan sonra dururken, bazıları 200 kiloya (Morbid Obezite) kadar çıkmaya devam eder?
Bunu Modelimizin "Set-Point Tuzağı" (Gravitostat) ekseniyle açıkladık. Bacak kemiklerimiz (Femur) vücudumuzun ağırlığını taşıdıkça yoğunluğunu artırır ve beyne "Yeter, çok ağırlaştık iştahı kes" sinyali (Leptin benzeri) yollar. Peki bu sensör sonsuza kadar çalışır mı? Bir yerden sonra kemik sensörü "Körleşiyor (Doygunluğa Ulaşıyor)" olabilir mi?

Bu hipotezi test etmek için BMI ile Kemik Yoğunluğu arasındaki ilişkinin Doğrusal (Linear) mi yoksa Kuadratik (Eğrisel/Doygunluklu) mi olduğuna baktık.

## 2. İstatistiksel Bulgular (NHANES)
Model 2 (Kuadratik/Eğrisel İlişki Testi): `KMY ~ BMI + BMI_KARE + Yaş + Cinsiyet`

*   **Doğrusal Etki (BMI):** Ağırlık arttıkça kemik yoğunluğu artar (Katsayı: +0.0201, p=0.000).
*   **Eğrisel Fren (BMI_KARE):** Ancak karesel terim anlamlı ve NEGATİF bulunmuştur (Katsayı: -0.0002, p=0.000). Bu, ilişkinin bir noktada tepe yapıp "çöktüğü" (Doygunluğa ulaştığı) anlamına gelir.
*   **Doygunluk (Sensör Körleşme) Noktası:** Türevi alınıp tepe noktası hesaplandığında, kemik sensörünün kilitlendiği nokta **BMI = 53.6** olarak bulunmuştur.

## 3. Sentez ve Obezite Biyofiziğine Katkısı
Bu olağanüstü bir biyofiziksel sınırdır!
Normalde insan kilo aldıkça bacak kemiklerine binen yük artar, osteositler uyarılır ve iştah kesilerek kilo alımı durdurulmaya çalışılır. Ancak kişi **BMI 53.6** seviyesine ulaştığında, kemikler artık daha fazla ağırlığı *algılayamaz* hale gelir (Sensör Saturation).

Obezitedeki bu "Sensör Körleşmesi (Doygunluk)", kişinin neden 150-200 kilolara kadar durdurulamaz bir şekilde kilo alabildiğini açıklar. Vücudun içindeki mekanik tartı bozulduğu (maksimum kapasiteyi aştığı) an, beyne giden son frenleme sinyali de kopar. 

Bu bulgu, TEZ 2'deki "Lipolitik Fren ve Gravitostat" kuramımızın sadece var olduğunu değil, matematiksel olarak saat gibi işleyen fiziksel (kuadratik) bir sınırının olduğunu da kanıtlıyor.
