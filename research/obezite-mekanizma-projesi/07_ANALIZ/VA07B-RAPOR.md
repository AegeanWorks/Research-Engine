> ## ⚠ YORUM VE YENİDEN ÜRETİM ŞERHİ (2026-11-30)
> Bu raporun sunduğu eGFR ayarlı p=0,134 sonucu, ilişkinin sıfır olduğunu veya H33'ün çürütüldüğünü göstermez. Tek bir kesitsel serum α-klotho ölçümü hipotalamik alıcı işlevini doğrudan ölçmez. BMI gruplarının raporlanan medyanları betimseldir; bunlardan tek başına böbrek hiperfiltrasyonunun neden olduğu bir U-eğrisi çıkarılamaz. VA07 betiğinde modellerin eksik veri filtreleri farklıdır; ortak örneklemde karşılaştırma gerekir.
>
> Bu çalışma alanında raporlanan analizin birleştirilmiş girdisi, `nhanes_klotho.parquet` ve eşleşen VA07 CSV sonucu bulunamadı; rakamlar burada yeniden doğrulanamadı. [CDC'nin 2015–2016 laboratuvar dokümantasyonu](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/SSKL_I.htm) ölçüm ve kalite kontrol sürecini açıklar; tek başına tüm dönemlerdeki eğilimin nedenini belirlemez.

# VA-07b: α-Klotho ve Obezite (H33 Gravitostat Alıcı Katmanı) Testi

**Durum:** Tarihsel analiz raporu; ~~H33 hipotezi çürütüldü~~ hükmü geri çekildi.
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES 2007-2016 (40-79 Yaş Özel Örneklem, n=13,587)

## 1. Analizin Amacı
Modelimizin [Tur 16](../01_SORULAR/tur-16-gravitostat-hipotalamus-fgf.md) incelemelerinde, kemikten salgılanan FGF23 hormonuna beyinde aracılık eden "α-Klotho" proteininin, Gravitostat (Kilo Sensörü) mekanizmasının eksik "alıcı katmanı" (H33) olabileceği düşünülmüştü.
Eğer bu doğruysa, Klotho ile obezite arasında pürüzsüz bir doz-yanıt olmalı ve bu ilişki sadece böbrek fonksiyonlarından ibaret olmamalıydı (Çünkü Klotho esas olarak böbreklerden salgılanır).

## 2. İstatistiksel Bulgular

### Soru 2: Doz-Yanıt İlişkisi Var Mı? (Z4 Kapısı)
Kilo arttıkça Klotho'nun düzenli olarak düşmesi bekleniyordu. Ancak NHANES verisinde sonuç **U-şeklinde (Paradoksal)** çıktı:
*   BMI < 25 (Zayıf): Medyan Klotho = 819.6 pg/mL
*   BMI 30-35 (Obez): Medyan Klotho = 786.0 pg/mL *(Düştü)*
*   BMI ≥ 40 (Morbid Obez): Medyan Klotho = **808.3 pg/mL** *(Tekrar Yükseldi!)*
Doğrusal bir doz-yanıt ilişkisi yoktur. Z4 kapısı kapanmıştır.

### Soru 1: İlişki Sadece Böbrek Fonksiyonu (eGFR) ile mi İlgili?
Model: `ln(klotho) ~ BMI + yaş + cinsiyet + etnik_köken + eGFR`
*   eGFR (Böbrek süzme hızı) modele eklenmeden önce BMI ile Klotho arasında zayıf bir negatif ilişki vardı (p=0.016).
*   **eGFR (Böbrek) Modele Girdiği Anda:** ~~BMI'ın etkisi tamamen yok oldu~~; raporlanan tahminin p değeri 0,134 oldu (sıfır etki kanıtı değildir).
*   Buna karşılık, ~~eGFR Klotho ile mükemmel bir korelasyon gösterdi~~; küçük bir p değeri ilişkinin mükemmelliğini göstermez.

### Soru 3: Seküler (Zamansal) Trend Var Mı?
Aynı BMI değerinde, 2007'den 2016'ya kadar Klotho'da 10 yılda -%3.96'lık zayıf bir düşüş trendi görüldü, ancak bu da sınırda kaldı (p=0.054).

## 3. Karar ve Yorum
~~**H33 (Klotho'nun Gravitostat'ın doğrudan alıcısı olduğu hipotezi) ELENMİŞTİR.**~~ Bu analiz kesin eleme sağlamaz.
~~Klotho'nun obezlerde düşük görünmesinin tek nedeni, obezitenin ilk aşamalarında böbrek fonksiyonlarının (eGFR) zarar görmesidir. Morbid obezlerde ise böbreklerin "hiper-filtrasyon (aşırı süzme)" evresine geçmesi nedeniyle Klotho tekrar yükselmektedir (U-eğrisi).~~ Bu nedensel açıklama ölçülmemiştir.
~~Klotho bir obezite sensörü veya nedeni değil; basitçe **böbrek fonksiyonunun bir vekili (marker'ı)** olarak hareket etmektedir.~~ Bu analiz bu iddiayı belirleyemez.
~~Bu çürütme, bizi gereksiz bir moleküler çıkmaz sokaktan (Klotho) kurtarmış ve modelin temel direklerine (Vazopressin, FGF23 ve Redüktif Stres) odaklanmamızı sağlamıştır.~~ Adayların derecesi ayrı kanıtla değerlendirilmelidir.
