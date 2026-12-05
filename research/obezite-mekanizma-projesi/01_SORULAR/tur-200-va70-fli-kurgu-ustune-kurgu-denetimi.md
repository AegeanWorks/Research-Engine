# Tur 200 — VA-70: Fatty Liver Index (FLI) Hesaplamasında "Kurgu-Üstüne-Kurgu" Denetimi

## 1. Özet Kartı
| Öğe | Durum / Hedef |
|---|---|
| Yeni İddia | 795 |
| Şerh Düşülen | 767 (T186'daki "FLI -10.10 düştü" iddiası) |
| Kapanan Borç | VA-70 |
| Öz-Düzeltme | - |

## 2. K13 ÖN-KAYIT (Arama ÖNCESİ)
* **Ö1 — Tautoloji Tahmini:** FLI (Fatty Liver Index) formülü GGT ve Trigliseridin yanı sıra **BMI ve Bel Çevresine (Waist)** çok güçlü katsayılarla bağlıdır. Eğer önceki ajan (`va42_egzersiz_yogunluk_fli_seker.py` betiğinde) egzersiz yoğunluğunun Karaciğer Yağlanmasına etkisini ölçerken FLI'yi bağımlı değişken yapıp **BMI ve Bel Çevresini kovaryat (kontrol değişkeni) olarak modele eklemediyse**, ortaya çıkan "FLI -10.10 puan düştü" sonucu tamamen bir matematiksel kurgudur (tautolojidir). Egzersizin BMI ve bel çevresini düşürdüğü zaten biliniyor; FLI'nin düşmesi karaciğere özgü bir etkiyi değil, yalnızca genel kilo kaybını yansıtır.
* **Güven:** Çok Yüksek. 
* **Doğrulama Ölçütü:** İlgili Python betiğinin regresyon kodunda (`FLI ~ VIGOROUS ...`) BMI ve BEL değişkenlerinin kontrol edilip edilmediğine bakılması.

## 3. Doğrulama (Betik Kodunun İncelenmesi)
* `07_ANALIZ/betik/va42_egzersiz_yogunluk_fli_seker.py` dosyası incelendi.
* Satır 63-69 arasında FLI hesaplaması standart formülle yapılmış: `y = 0.953*ln(TG) + 0.139*BMI + 0.718*ln(GGT) + 0.053*BEL - 15.745`
* Satır 118'deki regresyon denklemi: `'FLI ~ VIGOROUS + MODERATE + KARB_PCT + LIF_YOG + YAS + C(CINSIYET) + DR1TKCAL'`
* **Bulgu:** Modele `BMI` veya `BEL` kontrol değişkeni olarak EKLENMEMİŞTİR.
* **Sonuç:** VPA'nın (yüksek yoğunluklu egzersiz) FLI'yi -10.10 puan düşürmesi, karaciğer yağlanmasına spesifik, bağımsız bir fizyolojik etki olduğunu kanıtlamaz. Bu düşüşün büyük bir kısmı, egzersizin BMI ve bel çevresini düşürmesinden kaynaklanan doğrudan matematiksel bir sonuçtur. Kısacası, endeksin içine gömülü olan "obeziteyi", yine endeks üzerinden "karaciğer yağlanması" diye satmak tipik bir **hesaplama tiyatrosudur (kurgu-üstüne-kurgu)**.

## 4. Ne Değişti (Sonuç)
VA-70 borcunun şüphesi %100 doğrulanmıştır. Egzersizin FLI üzerindeki dramatik etkisi, bağımsız bir "karaciğer" bulgusu değil, genel adipozite (BMI/Bel) kaybının FLI formülündeki yansımasıdır. İddia 767'deki "VPA FLI'yi -10.10 düşürdü" bulgusu teknik olarak (sayısal olarak) doğru olsa da, karaciğer spesifik bir etki ima ettiği için nedensel çıkarım açısından kurgusaldır.

`iddia-defteri.md` içine 795. iddia eklendi ve INDEX'teki VA-70 borcu kapatıldı.
