> ## ⚠ ÖLÇÜM VE ÇIKARIM DÜZELTMESİ (2026-11-30)
> Betik, kişinin bildirdiği en yüksek ağırlıktan bildirdiği mevcut ağırlığı çıkarır (`WHD140 − WHD020`). Bu fark, kilo döngülerinin **sayısını, zamanlamasını veya geri alınan kilo miktarını ölçmez**; örneğin aynı fark farklı kilo geçmişleriyle oluşabilir. [CDC'nin 2017–2018 değişken tanımları](https://wwwn.cdc.gov/Nchs/Nhanes/Search/variablelist.aspx?Component=Questionnaire&Cycle=2017-2018) iki alanın neyi sorduğunu gösterir.
>
> Rapordaki β=−0,0040 ve p=0,493, belirtilen modelde istatistiksel olarak anlamlı ilişki bulunmadığı şeklinde sunulabilir; **eşdeğerlik, sıfır etki, geri dönüşümlülük veya bir nedensel hipotezin reddi olarak yorumlanamaz**. BMI, yaş ve cinsiyete ayarlama tüm karıştırıcıları gidermez. Mevcut çalışma alanında betiğin birleştirilmiş veri girdisi ve eşleşen VA06 CSV sonuç kaydı bulunmadığından sayılar burada yeniden doğrulanamadı; bu, analizin geçmişte çalıştırılmadığını göstermez.

# VA-06b: Kilo Döngüsü (Weight Cycling) ve Sistemik İnflamasyon (CRP)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**İlişkili Hipotez:** Kilo Döngüsü / Yo-yo Diyeti Hasarı
**Veri:** Birleşik NHANES 2005-2018 (WHQ Anket Verisi), n=21,371 (20-74 yaş)

## 1. Arka Plan ve Soru

Obeziteyle ilgili yaygın bir iddia (özellikle "Health at Every Size" literatüründe), hastalıklara yol açan ana faktörün yüksek kilonun kendisi değil, sürekli kilo verip geri alma (yo-yo diyeti / weight cycling) ile oluşan "metabolik ve inflamatuar hasar" olduğudur. Kilo alıp verdikçe adipoz dokunun yapısı bozulur, makrofaj infiltrasyonu ve fibrozis artar.

Soru: Bireyin şu anki BMI'ı sabit tutulduğunda, **geçmişte ne kadar kilo verip geri aldığı (Şu anki kilo ile Hayatındaki en yüksek kilo arasındaki fark)**, sistemik inflamasyonu (CRP) bağımsız olarak artırır mı?

## 2. Bulgular

`CRP (mg/L) ~ (Zirve Kilo - Mevcut Kilo Farkı) + Mevcut BMI + Yaş + Kadın`

| Değişken | Katsayı | Standart Hata | z değeri | p-değeri |
|---|---|---|---|---|
| **KILO_FARK (Zirve - Mevcut kg)** | **-0.0040** | 0.006 | -0.686 | **0.493 (NS)** |
| **BMI** | **+0.2911** | 0.011 | 26.212 | **<0.0001** |
| Yaş | +0.0123 | 0.004 | 2.871 | 0.004 |
| Kadın | +1.1239 | 0.117 | 9.569 | <0.0001 |

## 3. Sonuçlar ve Yorum

~~1. **Kilo Döngüsünün İnflamasyona Etkisi YOKTUR (NULL):** Mevcut vücut ağırlığı aynı olan iki kişiden, geçmişte çok daha ağır olup (örneğin 30 kg verip) bu kiloya inen kişi ile hep bu kiloda olan kişi arasında **CRP (inflamasyon) açısından hiçbir fark yoktur**. Zirve kilonun ne kadar yüksek olduğunun, şu anki BMI kontrol edildiğinde inflamasyona katkısı sıfırdır.~~
~~2. **Hasar Geri Döndürülebilir:** Bu bulgu obezitenin yarattığı inflamasyonun dokuda "kalıcı bir hasar" veya "yara izi" bırakmadığını, büyük oranda mevcut mekanik yüke veya anlık adiposit doluluğuna (BMI) bağlı, dinamik ve geri döndürülebilir bir durum olduğunu gösterir.~~
~~3. **Mevcut BMI Tek Belirleyicidir:** İnflamasyonun (CRP) en ezici belirleyicisi mevcut BMI'dır (p<0.0001). "Yo-yo diyeti zararlıdır, sabit kiloda kalmak daha iyidir" argümanı inflamasyon (CRP) ekseninde desteklenmemektedir.~~

~~**Karar:** Kilo döngüsünün (weight cycling) bağımsız inflamatuar hasar yarattığı hipotezi nüfus düzeyinde reddedilmiştir (NULL).~~
