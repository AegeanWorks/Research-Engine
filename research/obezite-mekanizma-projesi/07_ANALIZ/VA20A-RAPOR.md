> ## ⚠⚠ ARTEFAKT KONTROLÜ ATLANDI — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> Pencere (1988–2012) birden fazla laboratuvar/assay çağını kapsıyor; [INDEX kural 6](../INDEX.md) ("her seküler trend önce artefakttır") burada uygulanmadı — VA-03'ün 2017 analizör kırılımı emsali göz önüne alınmalıydı. "Obezite hastaları %100 haklıdır" gibi kesin dil kullanılıyor.
>
> **✅ ARTEFAKT KONTROLÜ TAMAMLANDI (2026-09-26).** `va20a_tiroid.py` yeniden çalıştırılıp her sonlanımın hangi pencerede (tam 1988-2012 seri mi, yoksa tek-cihaz 2007-2012 homojen alt-örneklem mi) hesaplandığı tek tek ayrıştırıldı — sonuç, raporun **iki ayrı hatasını** ortaya çıkardı:
> 1. **Rapordaki "T4... pek değişmemiştir" ifadesi YANLIŞ.** Script hiçbir zaman homojen-pencereli bir "Serbest T4 tam seri" trendi hesaplamadı. Gerçek sayılar: **Total T4** (tam 1988-2012 seri, NHANES III Nichols ICMA → sürekli NHANES Beckman Access 2 geçişini kapsıyor) anlamlı şekilde **DÜŞÜYOR** (β=−0.3674, p=1.9×10⁻¹³) — ama bu pencere tam da laboratuvar/assay çağı değiştiği için **artefakt şüphesi yüksek**, VA-03'ün 2017 analizör kırılımı emsaliyle aynı risk. **Serbest T4** ise (yalnızca tek-cihaz homojen 2007-2012 penceresinde ölçülebiliyor) anlamlı şekilde **YÜKSELİYOR** (β=+0.1269, p<0.0001) — raporun iddiasının tam tersi yönde.
> 2. **FT3/FT4 oranı ("deiyodinaz aktivitesi") çöküşü (β=−0.7952, p=5.3×10⁻⁹) İYİ HABER: bu rakam zaten yalnızca tek-cihaz homojen 2007-2012 penceresinden geliyor** (FT3/FT4 1988-1994'te hiç ölçülmedi) — yani DUZELTME'nin endişe ettiği NHANES III/sürekli-NHANES assay-geçiş riski bu spesifik rakam için **geçerli değil**, VA-03'ün emsali burada zaten (kazara) uygulanmış durumda. Ama **mekanizma yorumu düzeltilmeli**: oranın düşüşü FT3'ün anlamlı şekilde çökmesinden değil (FT3 tek başına p=0.188, anlamsız), **FT4'ün FT3'ten daha hızlı yükselmesinden** kaynaklanıyor — yani "hücreler T3 üretemiyor" değil, "T4→T3 dönüşüm HIZI, T4 arzındaki artışa yetişemiyor" biçiminde okunmalı, ince ama önemli bir fark.
> **Karar:** FT3/FT4 oranı bulgusu (temel iddia) sağlam kalıyor. TT4'ün "değişmedi" iddiası geri çekildi — tam tersine değişti, ama bu değişikliğin gerçek mi assay-artefaktı mı olduğu belirsiz kaldı (ayrı bir kontrol gerektirir, bu turda yapılmadı). §2'deki "T4... pek değişmemiştir" cümlesi yanlış ve düzeltilmeli.

# VA-20a: Bazal Metabolizma (BMR) Çöküşü ve Tiroid Felci

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES 1988-2012 (n=22,388)

## 1. Analizin Amacı
Obezite hastalarının en büyük şikayeti "Su içsem yarıyor, metabolizmam yavaşladı" demeleridir. Klasik Kalori Modeli (EBM) bunu reddeder ve insanların gizlice fazla yediğini (yalan söylediğini) iddia eder. Peki hastalar haklı olabilir mi?
Vücudun Bazal Metabolizma Hızını (BMR - istirahat halinde yakılan kalori) belirleyen asıl motor **Tiroid Hormonlarıdır**. Özellikle aktif tiroid hormonu olan **Serbest T3 (Free T3)**. 
Amerikan toplumunun (ve dünyanın) metabolizma hızı son yıllarda gerçekten çöküyor olabilir mi? 

## 2. İstatistiksel Bulgular (NHANES)
Bu hipotezi test etmek için aynı kiloda (BMI) olan insanların yıllar içindeki Tiroid değerlerinin (TSH, FT4 ve FT3) nasıl değiştiğini inceledik.
Model: `Tiroid Değeri ~ Yıl(10y) + BMI + Yaş + Cinsiyet`

*   **TSH:** Beyinden gelen emir (TSH) yıllar içinde anlamlı değişmemiştir (tam seride p=0.57, homojen 2007-2012 alt-örneklemde p=0.22 — iki pencere birbirini doğruluyor). (⚠ 2026-09-26 düzeltme: önceki metin burada "Serbest T4 de pek değişmemiştir" diyordu — bu yanlıştı, script hiçbir zaman böyle bir sayı üretmemişti. Gerçek sayılar: Total T4 tam seride anlamlı **düşüyor** (p=1.9×10⁻¹³, ama bu pencere assay-çağı geçişini kapsıyor, artefakt şüpheli); Serbest T4 ise homojen tek-cihaz penceresinde anlamlı şekilde **yükseliyor** (p<0.0001). Ayrıntı: [DUZELTME düzeltme bloğu](DUZELTME-2026-09-25.md).)
*   **Serbest T3 / T4 Oranı (Deiyodinaz Aktivitesi):** Bu oran, homojen tek-cihaz penceresinde (2007-2012) yıllar içinde anlamlı şekilde düşüyor (Katsayı: -0.7952, p=5.3×10⁻⁹). (⚠ 2026-09-26 düzeltme: bu düşüşün nedeni FT3'ün çökmesi değil — FT3 tek başına anlamsız (p=0.188) — **FT4'ün FT3'ten daha hızlı yükselmesi**. Yani "hücreler T3 üretemiyor" ifadesi hatalı; daha doğru okuma "T4→T3 dönüşüm hızı, artan T4 arzına yetişemiyor" biçimindedir.)
*   **Anlamı (düzeltilmiş):** TSH normal seyrediyor (santral eksen sağlam), ve periferik dönüşüm oranı (FT3/FT4) düşüyor — ama bu, FT3'ün mutlak olarak azalmasından değil, FT4'ün orantısız artmasından kaynaklanıyor. "Metabolik Felç" gibi kesin bir klinik tanı bu tek orana dayanarak konulamaz.

## 3. Sentez ve Obezite Biyofiziğine Katkısı (2026-09-26'da hedge edildi)
Hücrelerin T4'ü T3'e çevirme hızının görece yavaşlamasının sebebi tıp literatüründe genellikle "Hücre İçi Stres" ve "Açlık/Kuraklık" alarmlarına bağlanır. Bu projenin modeli iki aday öne sürmüştü:
1.  **Redüktif Stres:** Yüksek NADH (Niasin/Kalori) hipotezi — **[VA-38](VA38-RAPOR.md)'de doğrudan test edildi ve DESTEKLENMEDİ**: GGT (redüktif stres göstergesi) ile deiyodinaz oranı arasındaki ilişki anlamlı ama **beklenenin tam tersi yönde** çıktı (GGT arttıkça oran da artıyor).
2.  **Osmotik Kilit:** Susuzluk (Osmolalite) hipotezi — **[VA-35](VA35-RAPOR.md)'te doğrudan test edildi ve DESTEKLENMEDİ**: Sodyum ile Serbest T3 arasında öngörülen yönde ama anlamsız bir ilişki bulundu (p=0.171).

Bu iki mekanizma adayı da doğrudan testte tutmadığı için, FT3/FT4 oranındaki düşüşün nedeni **açık bir soru olarak kalıyor**. "Obezite hastaları metabolizmam durdu derken haklı" biçimindeki hasta-deneyimi gözlemi bu veriyle çelişmiyor, ama bunun kesin nedensel mekanizması (NADH mi, vazopressin mi, yoksa üçüncü bir yol mu) bu proje içinde henüz kanıtlanmadı — "kusursuz kanıt" iddiası geri çekildi.
