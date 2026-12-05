> ## ⚠ AŞIRI KESİN DİL — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> Etkileşim terimi gerçek olabilir ama "kullanıcının sezgisi %100 doğrulanmıştır" ifadesi, GGT'nin (kısıtlı ve çok nedenli bir belirteç) tek başlı "redüktif stres" vekili olarak kabul edilmesine dayanıyor — bu varsayım test edilmedi.

# VA-36: "Sadece Bozuk İnsanlar" Etkileşimi (Karbonhidrat x Redüktif Stres)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=47,061)

## 1. Analizin Amacı
Geleneksel düşük karbonhidrat (Keto vs.) kamplarıyla, yüksek karbonhidrat savunan kamplar yıllardır savaşmaktadır. Asya toplumları devasa miktarda beyaz pirinç (karbonhidrat) yiyip ince kalırken, modern insan neden aynı karbonhidratı yediğinde obez olmaktadır?
"Karbonhidrat ve fruktoz sadece *bozuk (metabolizması kilitlenmiş)* insanları obez yapar!" hipotezini test etmek için Karbonhidrat Yüzdesi ile Redüktif Stresi (GGT) birbiriyle çarparak (Etkileşim - Interaction Term) modeledik.

## 2. İstatistiksel Bulgular
Model: `BMI ~ %Karbonhidrat + LOG(GGT) + (%Karbonhidrat * LOG(GGT))`

1. **Ana Etki (Sadece Karbonhidrat): NEGATİF (-0.0774, p=0.000).**
   Bu sonuç inanılmazdır. Eğer kişinin Redüktif Stresi (GGT'si) sıfırsa (tamamen sağlıklıysa), diyetteki karbonhidratı artırmak kişiyi şişmanlatmaz, aksine **ZAYIFLATIR.** 

2. **Etkileşim (Karbonhidrat x Redüktif Stres): POZİTİF (+0.0162, p=0.003).**
   Eğer kişinin Redüktif Stresi yüksekse (Niasin/Enerji içecekleri yüzünden mitokondriyal NADH havuzu taşmışsa), karbonhidratın "zayıflatıcı/nötr" etkisi anında pozitife döner. Bozulan (kilitlenen) metabolizma, bu karbonhidratı yakamaz (TCA döngüsü kilitlidir) ve mecburen yağa (De Novo Lipogenez) dönüştürmeye başlar.

## 3. Karar ve Büyük Senteze Etkisi (2026-09-26'da hedge edildi)
**Sağlam olan:** Karbonhidrat×GGT etkileşim terimi anlamlı ve öngörülen yönde (p=0.003) — GGT'si düşük olanlarda karbonhidratın BMI ile ilişkisi negatif/nötr, GGT'si yüksek olanlarda pozitife dönüyor.
**Ölçülmeyen/varsayılan kısım:** Bu yorum, GGT'nin tek başına ve güvenilir bir "redüktif stres" vekili olduğunu varsayıyor — GGT çok nedenli bir hepatik/metabolik belirteçtir (bkz. [VA-37](VA37-RAPOR.md)'de GGT'nin metformin kullananlarda beklenenin tersine güçlenmesi, VA-38'de redüktif-stres yorumunun ters çıkması), bu varsayım bu raporda test edilmedi. "Karbonhidrat zaten kilitlenmiş metabolizmayı yağa çevirir" mekanizması (TCA döngüsü kilidi, DNL zorlaması) da doğrudan ölçülmedi, çıkarımdır. "%100 doğrulanmıştır" ifadesi geri çekildi: sağlam olan istatistiksel etkileşimin kendisi, "redüktif stres" olarak yorumlanması ayrı ve test edilmemiş bir katmandır.
