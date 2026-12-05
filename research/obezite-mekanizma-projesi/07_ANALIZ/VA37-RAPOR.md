> ## ⚠⚠ İLAÇ KONTROLÜ YOK — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> "Metformin teorisi istatistiksel olarak doğrulanmıştır" deniyor ama analizde **metformin kullanan/kullanmayan ayrımı hiç yapılmadı** — [VA-03e](VA03E-RAPOR.md)'nin ilaç-kontrolü metodolojisi burada uygulanmalıydı. GGT ayrıca çok nedenli bir belirteçtir (VA-03'te zaten sabit-BMI'de düştüğü gösterilmişti).
>
> **✅ İLAÇ AYRIMI TAMAMLANDI (2026-09-26).** `va37_pharma_test.py`'ye antidiyabetik/metformin kullanan-kullanmayan ayrımı eklendi (VA-03e'nin `ilac_kalem.parquet` yöntemiyle). **Sonuç, öngörümün (K13: benzer katsayı beklenirdi) TAM TERSİ çıktı:** LOG_GGT~HbA1c katsayısı ilaç kullanmayanlarda 0.113 (p<0.0001) iken, metformin kullananlarda **0.377'ye (>3 katına) yükseliyor** (p<0.0001, n=4.064); herhangi bir antidiyabetik kullanan grupta 0.289 (n=6.136). BMI katsayısı da ilaç kullanan grupta işaret değiştiriyor (negatif, muhtemelen tedavi-yoğunluğu/hastalık-süresi karışıklığı). **Yorum:** Bu, orijinal "GGT→HbA1c ilişkisi metforminin redüktif stresi düşürdüğünün ispatı" iddiasını **desteklemiyor** — eğer metformin GGT'nin temsil ettiği yolağı düzeltiyor olsaydı, ilaç kullananlarda ilişkinin zayıflaması beklenirdi; tam tersine güçlenmesi, GGT'nin metformine özgü bir mekanizma değil, daha ağır/kontrolsüz metabolik hastalığın (hepatik steatoz dahil) genel bir belirteci olduğunu düşündürüyor. Kesitsel tasarım nedeniyle ters nedensellik (ilaç kullanımı zaten hastalık şiddetinin vekili) burada da çözülemez. **"İstatistiksel olarak doğrulanmıştır" ifadesi geri çekilmelidir** — aşağıdaki §3 buna göre okunmalı.

# VA-37: Farmakolojik Hedef Testi (Redüktif Stres ve Diyabet)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=59,762)

## 1. Analizin Amacı
Metforminin neden diyabet üzerinde "mucizevi" bir iyileşme yarattığını modelimiz çerçevesinde açıklamıştık: Metformin, mitokondrideki Kompleks I'i inhibe ederek Niasin/Poliol yolağının yarattığı "Redüktif Stres (NADH Yığılması)" krizine panzehir olur. 
Bu farmakolojik teoriyi test etmek için, doğrudan hedefe (NADH) odaklandık. Redüktif stresin (GGT enzimiyle ölçülen) doğrudan Diyabeti (HbA1c) artırıp artırmadığına baktık. BMI'ın obezite etkisini dışarıda bırakmak için BMI'ı modele kontrol değişkeni olarak ekledik.

## 2. İstatistiksel Bulgular
Model: `HbA1c ~ LOG(GGT) + BMI + Yaş + Cinsiyet`

*   **Redüktif Stresin Etkisi (LOG_GGT):** BMI'dan (kilodan) tamamen bağımsız olarak, GGT'deki (Redüktif Stres) artış, Diyabet Skoru olan HbA1c'yi **şiddetle ve doğrudan YÜKSELTMEKTEDİR (Katsayı: +0.1522, p=0.0000).**
*   Yani tamamen aynı boy ve kiloda (Aynı BMI) iki insan düşünün. Biri enerji içeceği (Niasin) tüketip hücresini Redüktif strese soktuğu an, kilosu hiç değişmese bile kan şekeri (HbA1c) fırlamaya ve diyabet olmaya başlar. 

## 3. Karar ve Büyük Senteze Etkisi
Metforminin "Redüktif stresi düşürerek kan şekerini düzelttiği" teorimiz **İstatistiksel olarak doğrulanmıştır.** 
Eğer diyabet sadece yağ dokusu (kilo) yüzünden olsaydı, BMI kontrol edildikten sonra GGT'nin (Redüktif stresin) hiçbir anlamlı etkisi kalmamalıydı. Ancak Redüktif stres (NADH), obeziteden *tamamen bağımsız* olarak insülin direncini ve hücresel felci yaratan asıl "Üretim Motorudur". Metformin işte tam olarak bu motora müdahale ettiği için dünyanın en başarılı (ve kilo kaybından bağımsız çalışan) diyabet ilacıdır!
