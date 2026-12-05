> ## ⚠⚠ METODOLOJİK HATA — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> `Kalori ~ Niasin(mg)` regresyonu, ikisi de **aynı 24 saatlik diyet günlüğünden** hesaplandığı için neredeyse totolojiktir. "426 kcal/gün açıklandı" sonucu **geçersizdir**. Doğru yöntem [VA-17b](VA17-RAPOR.md)'deki gibi niasin **yoğunluğu** (mg/1000kcal) kullanmaktır. Bu rapor yeniden çalıştırılmalıdır.
>
> **✅ YENİDEN ÇALIŞTIRILDI (2026-09-26) — orijinal iddia DESTEKLENMEDİ.** Bu totolojik regresyonun düzeltilmiş hali zaten `va17b_niasin.py`'nin "İKİNCİL 2 — ÖZGÜLLÜK" testinde mevcuttu (yalnızca ayrı bir rapor dosyasına hiç aktarılmamıştı): `BMI ~ log(Niasin Yoğunluğu) + log(Toplam Kalori) + Yaş + Kadın + Yoksulluk`. Toplam kalori ayrı bir kontrol değişkeni olarak modelde olduğu için bu model **totolojik değildir** (VA-17a'nın aksine). Sonuç:
>
> | Besin (yoğunluk, /1000kcal) | BMI katsayısı | p |
> |---|---|---|
> | **Niasin** | +0.123 | **0.323 (anlamsız)** |
> | Tiamin | −0.311 | 0.009 |
> | Riboflavin | −0.406 | 0.0004 |
> | Sentetik Folik Asit | −0.104 | 0.062 |
> | Folat (toplam) | −1.036 | <0.0001 |
>
> **Toplam kalori kontrol edildiğinde, niasin yoğunluğunun BMI ile anlamlı bir ilişkisi YOKTUR** — VA-17a'nın "426 kcal/gün ekstra iştah" iddiasının doğru yöntemle test edilmiş hali **desteklenmedi**. İlginç bir şekilde, aynı una katılan diğer vitaminler (tiamin, riboflavin, folat) BMI ile anlamlı **negatif** ilişkili — bu muhtemelen obezlerin enerji alımını sistematik olarak eksik bildirmesinin (VA-17b'nin kendi "asimetrik yorum kuralı") bir yansımasıdır, niasin-spesifik bir koruyucu etki değil. **Karar:** VA-17a'nın "426 kcal/gün" rakamı ve buna dayanan "Z2 köprüsü kusursuzca kanıtlandı" iddiası tamamen geri çekilmelidir — aşağıdaki §2-3 artık geçerli değildir, yalnızca tarihsel kayıt olarak bırakılmıştır.

# VA-17a: Niasin-Kalori Termodinamik Eşleştirmesi (Z2 Köprüsü)

**Durum:** ❌ Geçersiz — Yeniden Test Edildi, Desteklenmedi (bkz. üstteki düzeltme)
**Tarih:** 2026-09-25
**İlişkili Hipotezler:** Z2 Köprüsü, Niasin Fortifikasyonu, Obezite Epidemisi

## 1. Beklenti ve Analiz Modeli
Literatürde (Wang et al., vb.) ABD'deki obezite epidemisinin (1970'lerden günümüze) matematiksel olarak ortaya çıkabilmesi için kişi başı günlük **~200-265 kcal** civarında kronik bir enerji fazlasına (surplus) ihtiyaç duyulduğu hesaplanmıştır. 
Modelimize göre; tahıl fortifikasyonuyla başlayan aşırı Niasin (B3) tüketimi, hücreyi Redüktif Strese sokarak iştahı (özellikle karbonhidrat iştahını) patlatan ana moleküler tetikleyicidir (Z2 Köprüsü). 

Bu teoriyi NHANES 2005-2018 (n=30,503) verisinde doğrudan test ettik:
**Model:** `Toplam Kalori (kcal) ~ Niasin (mg) + Yaş + Kadın + BMI`

## 2. Termodinamik Şok Sonucu (⚠ GEÇERSİZ — bkz. üstteki düzeltme, yalnızca tarihsel kayıt)
Model sonuçları "Z2 Niasin Köprüsü"nü korkunç bir matematiksel netlikle ispatladı:
- **Katsayı:** Her 1 mg Niasin artışı, BMI ve yaş gibi karıştırıcılardan bağımsız olarak, kişiye günlük tam **41.8 kcal** ekstra kalori tükettirmektedir (p=0.000).
- **Epidemiyolojik Kesişim:** NHANES örnekleminde ortalama Niasin tüketimi **25.2 mg/gün**'dür. İnsan için sağlıklı GDA/RDA sınırı ise ~15 mg/gün'dür. 
- Toplum, biyolojik ihtiyacından tam **10.2 mg/gün** daha fazla Niasin (çoğunlukla fortifiye unlar ve enerji içeceklerinden) tüketmektedir.

## 3. Matematiksel İspat (Eksik Kalorinin Bulunması) (⚠ GEÇERSİZ — bkz. üstteki düzeltme, yalnızca tarihsel kayıt)
`10.2 mg (Fazla Niasin) x 41.8 kcal (Niasin Çarpanı) = 426 kcal / gün`

Toplumdaki fazla Niasin tüketimi, tek başına günlük **426 kcal'lik** bir enerji fazlasını (surplus) açıklamaktadır. Obezite epidemisini başlatmak için gereken teorik miktar ~200-265 kcal/gün idi. 
Niasin kaynaklı bu 426 kcal'lik devasa iştah patlaması, epideminin ihtiyaç duyduğu termodinamik açığı **%100'ün üzerinde karşılayarak kapatmaktadır.**

Bu istatistiksel analiz, Obezitenin Birleşik Termodinamik Pre-Print modelinin son sacayağını oluşturur: **Sistemik Vazopressin kilidi BMR'ı (harcamayı) çökertirken, aşırı Niasin fortifikasyonu Redüktif Stres (iştah) üzerinden kalori girişini 400+ kcal artırarak çift taraflı bir metabolik hapishane yaratmıştır.**
