# VA-22c · VİSSERAL YAĞ ARTAKALANI — KEŞİF TARAMASI

**Tarih:** 2026-09-25 · **Kanıt kodu:** D3/E1 kesitsel keşif — **hiçbiri kanıt değil, hepsi aday**
**Veri:** NHANES DXA VAT (2011–2018) × genişletilmiş VT · n=11 903 temel örneklem, 26 aday
**Betik:** [va22c_visseral_artakalan.py](betik/va22c_visseral_artakalan.py) · **Test ettiği:** [S22.2](VA22-RAPOR.md)

---

## 1. SORU VE UYARI

[VA-22](VA22-RAPOR.md): aynı BMI'da kişiler **visseral** yağda ayrışıyor (subkutanda değil). Bu tarama, o artakalanı (BMI+BMI²+yaş+yaş²+cinsiyet+etnikten arındırılmış ln-VAT) 26 aday değişkenle **tek tek** ilişkilendiriyor.

> **⚠ n≈10 000'de neredeyse her şey istatistiksel olarak anlamlı çıkar.** 26 adayın **19'u** Bonferroni eşiğini (p<0.00167) geçti. Bu bir keşiftir, doğrulama değil. Aşağıda **etki büyüklüğüne** ve **yön mantığına** göre üç gruba ayrıştırıyorum.

## 2. ⚠⚠ EN ÖNEMLİ BULGU: DİYET DEĞİŞKENLERİNİN HEPSİ AYNI ARTEFAKT YÖNÜNDE

| Aday | Katsayı | p |
|---|---|---|
| Kalori | **−0.050** | <0.0001 |
| **Protein** | **−0.047** | <0.0001 |
| Lif | −0.047 | <0.0001 |
| Şeker | −0.022 | <0.0001 |

**Dördü de negatif: daha az bildirilen diyet → daha çok artakalan visseral yağ.**

> Bu, [VA-17b](VA17-RAPOR.md) ve [VA-21](02_LITERATUR/iddia-defteri.md)'de defalarca belgelenen **eksik bildirim yönü**dür: yüksek adipoziteli kişiler enerji alımlarını sistematik olarak düşük bildirir. Dört diyet değişkeninin **hepsinin aynı yönde** çıkması, bunun dört ayrı gerçek mekanizmadan çok **tek bir ölçüm yanlılığından** geldiğini düşündürür.
>
> **⚠⚠ Bu doğrudan açık duran [Tur 18](../01_SORULAR/tur-18-protein-seyrelme-H04.md) (H04, protein seyrelme) ile çakışıyor.** Tur 18'in Ö4'ü *"NHANES'te protein % ile BMI arasında negatif ilişki bekliyorum ama ters nedensellik tarafından büyütülmüş olabilir"* diyordu. Bu tarama tam o ilişkiyi buldu (**−0.047, p<0.0001**) — ama **kaynağı yorumlanamaz**: gerçek bir "protein leverage" etkisi mi, yoksa yüksek visseral yağlı kişilerin protein alımını daha çok eksik bildirmesi mi? **Bu iki hipotez bu veriyle ayırt edilemez.**
> **Tur 18 için sonuç:** Z4'ü kendi verimizle test ederken bu artefaktı **analiz öncesi planına yazmadan** yapmamalı — VA-17b'nin asimetrik yorum kuralı buraya da uygulanmalı.

## 3. MUHTEMELEN AŞAĞI-AKIŞ BELİRTEÇLERİ (metabolik sendromun sonucu, sürücüsü değil)

| Aday | Katsayı | Yön | Yorum |
|---|---|---|---|
| SHBG | −0.102 | ↓ | klasik metabolik sendrom belirteci |
| D vitamini | −0.090 | ↓ | yağ dokusunda sekestrasyon bilinir |
| Beyaz küre | +0.123 | ↑ | sistemik inflamasyon |
| Testosteron | −0.039 | ↓ | metabolik sendromla bilinen ilişki |
| İdrar albumin | +0.019 | ↑ | erken renal hasar |

> Bunların hepsi literatürde **visseral adipozitenin sonucu** olarak iyi belgelidir. Kesitsel veri yönü çözemez ama önsel olasılık aşağı-akış lehinedir. **Sürücü adayı olarak öne çıkarılmazlar.**

## 4. ⚠ ÇEVRESEL — ETKİ BÜYÜKLÜĞÜ İHMAL EDİLEBİLİR

| Aday | Katsayı | p |
|---|---|---|
| Kurşun | +0.030 | <0.0001 |
| Kadmiyum | +0.016 | 0.0003 |
| Cıva | **−0.016** | 0.0001 |
| Kotinin | +0.005 | <0.0001 |
| BPA | +0.007 | 0.14 (Bonferroni'yi geçmedi) |
| MEHP (ftalat) | −0.008 | 0.13 (geçmedi) |

> Katsayılar log-ölçekte 0.005–0.030 — yani analitte **1 log-birim** artış, artakalan VAT'ı **%0.5–3** değiştiriyor. n çok büyük olduğu için istatistiksel olarak "anlamlı" ama **pratik büyüklük küçük**.
> **Kurşun ve kadmiyum pozitif, cıva negatif** — tutarlı bir "ağır metal → visseral yağ" hikâyesi yok, karışık yön. [VA-21](VA21-RAPOR.md)'in bu üç metalin hepsinin **sert biçimde düştüğünü** gösterdiğini hatırlayın (−21 ila −37%/10 yıl) — yani bu ilişkiler doğru olsa bile **sürücü olamazlar** (Z1 zaten başarısız).
> **BPA ve MEHP (H10/H11'in test maddeleri) Bonferroni'yi GEÇEMEDİ.** VA-21'in seküler eleme sonucunu güçlendiriyor: bu iki obezojen adayının kesitsel ilişkisi de zayıf.

## 5. DAVRANIŞSAL — en tutarlı ve en makul grup

| Aday | Katsayı | Yön | Yorum |
|---|---|---|---|
| **Aktivite yok** (PAQ605=2) | +0.036 | ↑ | düzenli aktivitesi olmayanlarda daha çok VAT |
| **Uyku saati** | +0.017 | ↑ | ⚠ yön ters — daha çok uyku → daha çok VAT (beklenmedik) |
| **Sigara (100+ içmiş)** | +0.021 | ↑ | (kodlama: 1=içmiş, 2=içmemiş; içmeyenlerde −0.021, yani içenlerde daha yüksek) |
| **Alkol (gün/ay)** | +0.024 | ↑ | |
| **Kilo döngüsü** | +0.014 | ↑ | ⚠ [VA-06](VA06-RAPOR.md)'yı ÇELİŞKİLİ biçimde tamamlıyor |
| Depresyon maddesi | +0.020 | ↑ | |

> ### ⚠ Kilo döngüsü — VA-06 ile gerilim
> [VA-06](VA06-RAPOR.md): kilo döngüsü sayısı **toplam DXA yağ yüzdesini** yordamıyordu (p=0.48, Dulloo "collateral fattening" yok).
> **Burada aynı değişken (WHQ225), sabit BMI'de visseral yağ artakalanını anlamlı yordu** (p<0.0001).
> **Çelişkili değil — tamamlayıcı olabilir:** kilo döngüsü toplam yağ **miktarını** değiştirmiyor ama yağın **dağılımını** visserale kaydırıyor olabilir. Bu, VA-06'nın sormadığı bir soruydu. → **VA-22d öncelikli hedefi.**

> ### ⚠ Uyku yönü beklenmedik
> Daha **fazla** uyku, daha **yüksek** artakalan VAT ile ilişkili. [H08](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) (uyku kısalması) zaten Z1'de elenmişti; bu bulgu o eleme kararıyla **çelişmiyor** (yön tersi de olsa, kısalmanın sürücü olmadığı sonucu etkilenmiyor) ama ham ilişkinin **pozitif** çıkması dikkat çekici ve tek başına yorumlanamaz — SLD012 kısa (2015+) ve ters nedensellik güçlü olasılık (yüksek VAT → uyku apnesi → daha uzun ama düşük kaliteli uyku).

## 6. ÖNCEDEN YAZILAN KARAR KURALINA GÖRE SONUÇ

**Bonferroni'yi geçen 19/26 aday.** Ama §2–5 ayrıştırması gösteriyor ki bunların büyük kısmı ya (a) ölçüm artefaktı (diyet), (b) aşağı-akış belirteci, ya da (c) etki büyüklüğü ihmal edilebilir.

**İleri takibe değer, gerçekten yeni üç aday:**

| Aday | Neden öncelikli |
|---|---|
| **Kilo döngüsü** | VA-06 ile gerilim — "toplam değil dağılım" hipotezi test edilmeli |
| **Fiziksel aktivite** | En büyük etki büyüklüklerinden biri, yön mekanistik olarak beklenen |
| **Sigara** | Tutarlı yön, bilinen literatürle uyumlu (santral adipozite) |

## 7. SINIRLAMALAR

1. **⚠ Bu bir keşif taramasıdır.** Hiçbir tekil sonuç "VAT'ın sürücüsü budur" diye okunmamalı.
2. **Kesitsel** — nedensellik hiçbiri için çözülmedi.
3. **Diyet değişkenleri eksik bildirim yanlılığına açık** (§2) — bu grup özellikle güvenilmez.
4. Küçük alt örneklemli adaylar (TSH/T4 n=866) düşük güçlü; null sonuçları güvenilir değil.
5. Ağırlık yaklaşıklığı: her aday MEC ağırlığıyla test edildi, kendi alt örneklem ağırlığıyla değil.
6. Çoklu test düzeltmesi (Bonferroni) muhafazakârdır ama **bağımlı testler** için tam doğru değildir (adaylar birbiriyle korele olabilir).

## 8. AÇILAN İŞLER

| ID | İş |
|---|---|
| **VA-22d** | **Kilo döngüsü × visseral/subkutan ayrımı**, VA-06 metodolojisiyle tekrar — "toplam değil dağılım" hipotezi |
| **VA-22e** | Fiziksel aktivite ve sigara için **çok değişkenli** model (tek tek değil birlikte) |
| **Tur 18 notu** | H04 (protein seyrelme) Z4 testi yazılırken **eksik bildirim asimetrisi analiz öncesi plana yazılmalı** — bu tarama negatif protein-VAT ilişkisini buldu ama kaynağı ayırt edilemez |

## 9. ÜRETİLEN

`cikti/va22c_artakalan_tarama.csv` — 26 aday × (n, katsayı, GA, p)
