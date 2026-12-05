> ## ⚠ AŞIRI KESİN DİL — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> Etkileşim terimi gerçek istatistik olabilir ama kesitsel BMI ile böyle bir yorumu ilaç kullanımı/hastalık süresi gibi karıştırıcılar kontrol edilmeden "epidemiyolojik olarak doğrulanmıştır" diye sunmak fazla kesin.

# VA-03d: Glukoz-İnsülin Çapraz Geçişi (Interaction) ve Obezogenik Zayıflama

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**İlişkili Hipotez:** İnsülin / Doku Direnci Çapraz Geçişi
**Veri:** Birleşik NHANES 2005-2018, n=26,057 (20-74 yaş)

## 1. Arka Plan ve Soru

Obezitede "Karb-İnsülin Modeli" insülini yağ depolayan ana hormon olarak görür. Gerçekten de hiperinsülinemi döneminde adipozite zirve yapar. Ancak diyabetin ilerleyen safhalarında (hiperglisemi ve beta hücresi yorgunluğu başladığında) dokular şekeri alamaz ("starvation in the midst of plenty") ve hasta zayıflamaya başlar. 

Soru: Glukoz seviyesi yükseldikçe, insülinin adipoziteyi (BMI) artırıcı etkisi matematiksel olarak zayıflıyor mu? Bu "çapraz geçişi" (crossover) popülasyon verisinde, bir Etkileşim Terimi (Interaction Term: Glukoz × İnsülin) ile görebilir miyiz?

## 2. Bulgular

`BMI ~ Glukoz_Açlık + İnsülin + (Glukoz_Açlık × İnsülin) + Yaş + Kadın`

| Değişken | Katsayı | Standart Hata | z değeri | p-değeri |
|---|---|---|---|---|
| Glukoz_Açlık | +0.0557 | 0.004 | 14.076 | <0.0001 |
| İnsülin | +0.3663 | 0.034 | 10.692 | <0.0001 |
| **Glukoz_Açlık × İnsülin** | **-0.0015** | 0.000 | -8.766 | **<0.0001** |

## 3. Sonuçlar ve Yorum

1. **İnsülinin Bağımsız Etkisi:** Normoglisemik (normal glukozlu) bir insanda insülin çok güçlü bir obezojenik yordayıcıdır. (Katsayı +0.36).
2. **Negatif Etkileşim (Çapraz Geçiş):** İnsülin ve glukozun çarpımı (interaction) **çok anlamlı ve negatif** bir katsayı vermiştir. Bu şu anlama gelir: Kan şekeri yükseldikçe (diyabetik eşiğe yaklaşıldıkça), insülinin BMI'ı artırma yeteneği zayıflar. 
3. **Mekanik Doğrulama:** Bu tam olarak ileri insülin direncinin matematiksel formudur. İnsülin direnci o kadar şiddetlenir ki (veya doku o kadar reddeder ki), hiperinsülinemi artık yakıtı hücreye itemez ve glukoz kanda birikmeye başlar. Bu noktadan sonra ekstra insülinin "yağlandırma" kapasitesi düşer.

**Karar (2026-09-26'da hedge edildi):** Glukoz×İnsülin etkileşim terimi bu kesitsel modelde anlamlı ve negatif — bu, "insülinin BMI-artırıcı etkisi glukoz yükseldikçe zayıflar" örüntüsüyle tutarlıdır. Ancak bu kesitsel BMI ilişkisi ilaç kullanımı (insülin/metformin tedavisi) ve diyabet süresi gibi karıştırıcılardan arındırılmadı — bunlar hem glukoz/insülin düzeylerini hem BMI'ı etkileyebilir. "Epidemiyolojik olarak doğrulanmıştır" ifadesi bu kontrolsüz haliyle fazla kesindir, geri çekildi: bulgu gerçek ama ilaç/hastalık-süresi kontrolü yapılmadan nedensel bir "mekanik doğrulama" olarak okunmamalıdır.
