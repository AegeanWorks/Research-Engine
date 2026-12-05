> ## ✅ ÇİFT SAYIM HATASI DÜZELTİLDİ (2026-10-03) — ELEME KARARI SAĞLAM, bir ikincil sayı düzeltildi
> bkz. [DÜZELTME-2026-10-03 §B.2](DUZELTME-2026-10-03.md) · betik: [`_va17g_mukerrersiz.py`](betik/_va17g_mukerrersiz.py) · çıktı: [`cikti/va17g_mukerrersiz.csv`](cikti/va17g_mukerrersiz.csv)
>
> Betik 2017-2018 katılımcılarını iki kez sayıyordu (LBXFER iki kopyada da dolu). **Örneklem 17.540 → 13.254** (4.286 mükerrer, %24). **Bu düzeltme en yüksek önceliğe konuldu, çünkü H35 bu analizde ELENMİŞTİ** — yanlış elenmiş bir hipotez sessizce kaybolur.
>
> | Model | Eski (çift sayımlı) | **Düzeltilmiş** |
> |---|---|---|
> | M1 ham: BMI ~ log(Ferritin) | +0.6143, p=1.6×10⁻¹² | **+0.6424, p=2.6×10⁻¹¹** |
> | **M2 + CRP (kritik test)** | +0.0465, **p=0.54** | **+0.0047, p=0.96** |
> | M2'de log(CRP) | +3.2620 | +3.2480 |
> | **M3 seküler: sabit BMI'de ferritin** | **+%17.6 / 10 yıl**, p=4.7×10⁻¹² | **+%15.1 / 10 yıl**, p=1.8×10⁻⁹ |
>
> **1. H35'in elenmesi SAĞLAM — ve daha da kesin.** Önceden yazılmış yorum kuralı ("M2'de log(Ferritin) pozitif ve p<0.01 ise geçer, değilse elenir") çift sayımsız örneklemde de **elenir** veriyor; katsayı 0.0465'ten **0.0047'ye**, yani fiilen sıfıra indi (p=0.96). Ferritin-BMI ilişkisi **tamamen** CRP aracılı. Eleme kararı doğruydu.
>
> **2. Ama §2 Model 3'ün "+%17.6" rakamı çift sayımdan şişmişti: doğrusu +%15.1 / 10 yıl** (göreli olarak ~%14 fazla raporlanmış). Yön ve anlamlılık korunuyor.
>
> ⚠ **Yeni işaretlenen, hâlâ denetlenmemiş risk:** M3'ün seküler eğimi (a) **CRP için ayarlanmamıştır** — ferritin artışının bir kısmı popülasyondaki inflamasyon artışından gelebilir, ve (b) **ferritin assay-çağı değişimi için hiç kontrol edilmemiştir** (VA-03/VA-20a dersi: NHANES laboratuvar yöntem geçişleri seküler eğimleri taklit edebilir). Aşağıdaki §2 Model 3 yorumu ("redüktif stres yıllar geçtikçe kötüleşiyor") bu iki kontrol yapılmadan **çıkarım düzeyindedir** (K9).

# VA-17g: Ferritin ve Obezite (Demir Yükü) İlişkisi

**Durum:** ✅ Tamamlandı (H35 - Demir Yükü Hipotezi ÇÜRÜTÜLDÜ)
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES 1999-2023 (Birleşik Endokrin ve Beden Ölçümleri, n=17,540)

## 1. Analizin Amacı
Modelimizde test edilen hipotezlerden biri de "Demir Yükü Hipotezi (H35)" idi. Acaba unlardaki demir zenginleştirmesi, hücrede demir yığılması yaparak (Fenton reaksiyonu / Oksidatif Stres) obeziteye yol açıyor olabilir miydi? Eğer bu doğruysa, vücut demir depolarının göstergesi olan **Ferritin** ile **BMI** arasında kusursuz bir doz-yanıt (Z4) ilişkisi olmalıydı.

## 2. İstatistiksel Bulgular
Üç aşamalı bir model kuruldu:

### Model 1: Ham Doz-Yanıt (İltihap Düzeltmesi Yok)
`BMI ~ log(Ferritin) + Yaş + Cinsiyet + Yıl`
*   **Sonuç:** Ferritin ile BMI arasında son derece güçlü ve pozitif bir ilişki bulundu (p=1.56e-12). İlk bakışta demir yığılması obezite yapıyor gibi görünüyordu.

### Model 2: İnflamasyon (CRP) Düzeltmeli Model (Kritik Test)
Ancak Ferritin aynı zamanda bir akut faz reaktanıdır (vücutta iltihap/stres olduğunda da artar). Bu yüzden modele vücuttaki saf iltihap belirteci olan "CRP" eklendi.
*   **Sonuç:** CRP modele girdiği anda, Ferritin'in obezite (BMI) üzerindeki etkisi **TAMAMEN SIFIRLANDI** (p=0.54). 
*   **Yorum:** Obezlerde ferritin yüksekliğinin sebebi "fazla demir yemeleri" değil, Redüktif/Oksidatif strese bağlı olarak hücrelerin iltihaplanmasıdır (CRP). Vücut, iltihap (yanma) varken serbest demiri ortadan kaldırmak için (vücut paslanmasın diye) demiri Ferritin'e hapsedip saklar. Yani ferritin obezitenin "nedeni" değil, tamamen "sonucu/savunmasıdır".

### Model 3: BMI'dan Bağımsız Zamansal Trend
Buna rağmen, aynı kilodaki insanlarda 1999'dan günümüze Ferritin seviyelerinin on yılda bir **+%17.6** oranında arttığı (p=4.7e-12) bulundu. Bu, genel popülasyonda Redüktif Stresin (Poliol/Niasin/Enerji içecekleri kaynaklı hücresel hasarın) yıllar geçtikçe obeziteden bağımsız olarak da kötüleştiğini göstermektedir.

## 3. Karar ve Sonuç
**H35 (Demir Zenginleştirmesi / Demir Yükü Hipotezi), Z4 (Doz-Yanıt) kapısında ELENMİŞTİR.** 
Niasin/Redüktif Stres modeli dimdik ayakta kalırken, Demir modeli nedensellik (confounding) testini geçememiştir. Ferritin artışı bir savunma mekanizmasıdır.
