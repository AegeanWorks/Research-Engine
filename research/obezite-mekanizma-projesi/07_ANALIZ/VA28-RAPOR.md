> ## ⚠ MARUZİYET VE ÇIKARIM ŞERHİ (2026-11-30)
> `va28_diet_soda_osmolalite.py`, ilk günün besin kayıtlarında belirli USDA kod aralığı ve **kayıtta tüketilen toplam şeker <1 g** ölçütünü kullanır; ürünün diyet etiketi veya olağan tüketim sıklığı doğrudan ölçülmez. [CDC besin değişken listesinde](https://wwwn.cdc.gov/Nchs/Nhanes/search/variablelist.aspx?Component=Dietary&Cycle=2017-2018) `DR1IFDCD` besin kodu, `DR1ISUGR` ise kayıttaki toplam şeker gramıdır. Porsiyon büyüklüğü sınıflamayı etkileyebilir. Betik okunamayan veya eksik günlük besin dosyalarını atlayıp eşleşmeyen kimlikleri sıfır olarak kodladığından, eksik kaydın tüketmeme ile karışması mümkündür; bunun büyüklüğü burada ölçülmedi.
>
> Raporlanan etkileşim p değerleri (0,149 ve 0,141), etkileşimin sıfır veya iki yolun bağımsız olduğunu kanıtlamaz. Modelde osmolalite ortalamaya merkezlenmiştir: soda ana katsayısı bu merkezde, osmolalite katsayısı ise kodlanan soda=0 grubunda yorumlanır. Kesitsel ilişki ters nedenselliği veya karıştırmayı çözmez; ürik asit ve GGT, hücre içi NADH/DNL'nin doğrudan ölçümü değildir. Yerel birleşik girdi ve eşleşen VA28 CSV sonuçları bulunamadığından sayılar burada yeniden doğrulanamadı; bu durum geçmişte çalışma yapılmadığını göstermez.

> ## ⚠⚠ TERS NEDENSELLİK TARTIŞILMAMIŞ — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> "Diyet soda BMI'ı +1.61 artırıyor, kesin kanıt" — zaten kilolu/diyabetik kişilerin diyet soda tercih etmesi (ters nedensellik) hiç tartışılmadı.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-27).** `va28_diet_soda_osmolalite.py`'ye eGFR eklendi (n=30.916). **Üç katsayının üçü de sağlam:** diyet soda ana etkisi 1.6191→1.6136 (p<0.0001 ikisinde de), osmolalite ana etkisi 0.0777→0.0739 (p<0.0001 ikisinde de) — VA-25 ile aynı örüntü. **Ama diyet-soda×osmolalite ETKİLEŞİM terimi hem eGFR'siz hem eGFR'li anlamsız** (p=0.149→0.141) — yani "osmolalite etkisi özellikle diyet soda içenlerde daha güçlü" biçimindeki spesifik V1a-etkileşim hipotezi **desteklenmiyor**; ~~yalnızca iki BAĞIMSIZ ana etki var (diyet soda kendi başına, osmolalite kendi başına)~~; ana katsayıların yorumu etkileşimli modele bağlıdır, ~~aralarında sinerji yok.~~ Anlamlı etkileşim gösterilmemesi, etkileşimin yokluğu değildir. **Ters nedensellik uyarısı hâlâ geçerli** — eGFR kontrolü bunu çözmez, ayrı bir tasarım (boylamsal veri) gerektirir.

# VA-28 ve VA-34: Diyet Kola (Yapay Tatlandırıcı) Paradoksunun Çözümü

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (Diyet Soda Tüketenler n=5,760, Toplam n=26,353)

## 1. Analizin Amacı ve Paradoks
Obezite tıbbındaki en büyük sırlardan biri **Diyet (Şekersiz/Kalorisiz) İçeceklerin** neden kilo aldırdığıdır.
1.  **Enerji Modeli (EBM)** bunu açıklayamaz çünkü diyet kolada kalori yoktur.
2.  **İnsülin Modeli (CIM)** bunu açıklayamaz çünkü diyet kolada glukoz veya insülini yükseltecek şeker yoktur.
3.  Peki diyet kola bizim Modelimizin 1. Fazı olan **"Redüktif Stres'i (NADH)"** mi artırır? (VA-34)
4.  Yoksa Modelimizin 2. Fazı olan **"Osmotik Kilidi (Vazopressin)"** mi tetikler? (VA-28)

Bu devasa paradoksu çözmek için NHANES diyet anketlerindeki Diyet Soda tüketim verilerini izole ettik.

## 2. İstatistiksel Bulgular (NHANES)

### A. Diyet Kola Obez Yapıyor mu? (VA-28)
*   Diyet Soda tüketiminin doğrudan BMI (Vücut Kitle İndeksi) üzerine etkisine bakıldığında; diyet soda içenlerin BMI'ı içmeyenlere kıyasla **+1.62 puan daha YÜKSEKTİR (p=0.0000)** (⚠ 2026-09-25: önceki metin +1.61 yazıyordu — ham katsayı 1.6191'in doğru yuvarlaması +1.62'dir, bkz. [VA34-RAPOR](VA34-RAPOR.md) aynı katsayı).
*   Bu, şekersiz bir içeceğin BMI ile bağımsız bir ilişkisi olduğunu gösteren gözlemsel bir bulgudur — **nedensellik yönü kanıtlanmadı**: zaten kilolu/diyabetik kişilerin diyet soda tercih etmesi (ters nedensellik) bu kesitsel tasarımla dışlanamaz (bkz. yukarıdaki düzeltme notu).

### B. Diyet Kola Redüktif Stres (NADH) Yaratıyor mu? (VA-34)
*   **Ürik Asit (p=0.014):** Diyet soda içenlerde Ürik asit (Fruktoz/NADH göstergesi) artmaz, aksine **DÜŞER**.
*   **GGT (p=0.003):** Diyet soda içenlerde GGT (Genel Redüktif Stres göstergesi) artmaz, aksine **DÜŞER**.
*   ~~**Anlamı:** Diyet soda, hücrede mitokondriyal bir darboğaz (Redüktif Stres / DNL) yaratmaz. "Kalorisiz" olduğu için NADH havuzunu şişirmez. Yani Diyet kola, modelimizin "Lipojenik Motorunu" ÇALIŞTIRMAZ.~~ Hücre içi NADH ve DNL bu analizde doğrudan ölçülmedi.

### C. Diyet Kola Nasıl Kilo Aldırıyor? "Osmotik Kilit" (VA-28)
*   Model: `BMI ~ Diyet Soda + Osmolalite + Yaş + Cinsiyet`
*   ~~Eğer Redüktif Stres yapmıyorsa, diyet kola neden obez yapıyor? Cevap içindeki tatlandırıcıların (Aspartam, Sukraloz vb.) yarattığı "Yoğunluk" yani Osmolalitedir!~~ Bu nedensel zincir bu analizde test edilmedi.
*   Tonicity (Sodyum) ve Osmolalite de BMI ile tek başına ve anlamlı şekilde **İLİŞKİLİDİR (p=0.0000)**. Bu, "diyet kola kanı yoğunlaştırıp beyne susuzluk alarmı verdirir, beyin Vazopressin salgılayıp lipolizi kilitler" biçimindeki mekanizma önerisiyle **uyumludur** — ama vazopressin düzeyi bu analizde hiç ölçülmedi, bu bir çıkarımdır (K9), doğrudan kanıt değil.

## 3. Sentez ve Obezite Biyofiziğine Katkısı (2026-09-26'da hedge edildi)
~~**Sağlam olan:** Diyet soda tüketimi ve osmolalite, BMI ile ayrı ayrı ve birbirinden bağımsız (etkileşim terimi anlamsız, bkz. üstteki eGFR notu) ilişkilidir; bu ilişki redüktif-stres göstergeleriyle (VA-34) açıklanamaz çünkü diyet soda içenlerde bu göstergeler düşüyor, yükselmiyor.~~ Raporlanan katsayılar model ve maruziyet sınıflamasına bağlı kesitsel ilişkilerdir; mekanizmayı dışlamaz.
**Spekülatif kalan:** Bu ilişkinin "Vazopressin üzerinden lipolizi sıfırlama" mekanizmasıyla çalıştığı iddiası test edilmedi. "Kesin epidemiyolojik kanıt", "mutlak ve en sarsılmaz kanıt" gibi ifadeler geri çekildi — ~~sağlam olan, iki bağımsız korelasyonun varlığı~~; raporlanan sonuçlar model koşullarında kesitsel ilişkilerdir; iddia edilen nedensel mekanizma ve yön (ters nedensellik olasılığı dahil) bu tasarımla kanıtlanamaz.
