> ## ⚠ TEKRAR ÜRETİM VE eGFR ŞERHİ (2026-11-30)
> Bu çalışma alanında VA27'ye ait eşleşen CSV çıktı kaydı ve betiğin kullandığı `nhanes_birlesik.parquet` ile `vucut.parquet` girdileri bulunamadı. Betik modellerin özetini ekrana yazıyor; burada kayıtlı bir sonuç dosyası üretmiyor. Bu gözlem analizin geçmişte çalıştırılmadığını göstermez, fakat aşağıdaki sayılar mevcut diskten bağımsız olarak doğrulanamadı.
>
> Betikte eGFR'li model ayrıca eksik değerleri eliyor; iki modelin aynı katılımcılarla kurulduğu gösterilmemiştir. Katsayıların raporlanan benzerliği, böbrek fonksiyonunun veya başka karıştırıcıların rolünü dışlamaz ve nedensellik göstermez. Aynı örneklem üzerinde iki model ve kaydedilmiş çıktılarla yeniden değerlendirme gerekir.

> ## ⚠⚠ CONFOUNDER KONTROLSÜZ + ÇOK BASAMAKLI ZİNCİR — bkz. [DÜZELTME-2026-09-25 §A.1, A.2, §B](DUZELTME-2026-09-25.md)
> β=−0.0013 (çok küçük) tek katsayısından "vazopressin kemiği fiziksel olarak eritiyor" 4 basamaklı zincirine geçiliyor; ara adımlar ölçülmedi.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-26).** `va27_osmolalite_gravitostat.py`'ye eGFR eklendi. **Öngörümün aksine (VA-07/klotho gibi kaybolmasını bekliyordum), ilişki eGFR eklenince ZAYIFLAMADI, hafifçe GÜÇLENDİ**: sodyum katsayısı −0.0013 (p=0.015) → −0.0015 (p=0.005). eGFR'nin kendisi de anlamlı (β=−0.0015, p<0.0001) ama ~~sodyumun etkisini açıklamıyor~~ (bkz. yukarıdaki eGFR şerhi). **Katsayı büyüklüğü hâlâ çok küçük** — bu, 4 basamaklı nedensel zincir iddiasını değiştirmiyor (ara adımlar hâlâ ölçülmedi, hâlâ test edilmemiş); ~~yalnızca ham ilişkinin böbrek fonksiyonu vekili OLMADIĞINI gösteriyor~~; bu dışlama mevcut karşılaştırmadan çıkarılamaz.

# VA-27: Osmolalite ve Gravitostat'ın Yıkımı (Set-Point Tuzağı)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=15,632)

## 1. Analizin Amacı
Obezitenin en sinir bozucu yanı "Kilo Verme" süreci değil, o kilonun **mutlaka geri alınmasıdır**. Vücut belli bir yüksek kiloyu "savunmaya" (Set-Point) başlar. İsveç'teki bir üniversitenin keşfettiği "Gravitostat" teorisine göre; vücut ağırlığını ölçen içsel tartı sistemi, bacaklardaki (Femur) yük taşıyan kemiklerin içindeki osteositlerdir.

Peki bu tartı neden bozuluyor da beyin "kilo aldığımızı" anlamıyor? Neden vücut, 100 kilodayken kendini 70 kilo sanıp bizi acıktırıyor?
Bu hipotezi test etmek için, Kan Osmolalitesinin (Tatlandırıcılar ve Tuzun yarattığı kan yoğunluğunun) Gravitostatı (Femur Kemik Yoğunluğunu) fiziksel olarak eritip eritmediğini test ettik.

## 2. İstatistiksel Bulgular (NHANES)
Model: `Femur Boynu KMY ~ Sodyum(Tonisite) + BMI + Yaş + Cinsiyet`

*   Aynı yaş, aynı cinsiyet ve aynı kilodaki (BMI) insanları kıyasladık.
*   **Sonuç:** Kanın Sodyum yoğunluğu (Osmolalite / Susuzluk) arttıkça, Femur (Bacak) kemik yoğunluğu ile arasında **küçük ama anlamlı bir negatif ilişki bulunmuştur (Katsayı: -0.0013, p=0.015; eGFR kontrolünde -0.0015, p=0.005)**.

## 3. Sentez ve Obezite Biyofiziğine Katkısı (2026-09-26'da hedge edildi)
**Ölçülen:** Sodyum ve femur KMY arasındaki ilişki raporda küçük ve eGFR ayarlı olarak verilmiş; ~~gerçek ve böbrek fonksiyonunun bir vekili değil~~ hükmü gösterilmiş değildir.
**Ölçülmeyen ve spekülatif kalan:** "Vazopressin kemiği fiziksel olarak eritiyor", "beyin kilonuzu algılayamıyor", "bu yüzden rebound oluyor" cümlelerindeki ara adımların (vazopressin düzeyi, osteosit aktivitesi, beynin ağırlık algısı) **hiçbiri bu analizde ölçülmedi** (bkz. [DUZELTME §A.2](DUZELTME-2026-09-25.md)). Katsayının küçüklüğü (β=-0.0013 ila -0.0015) de bu denli dramatik bir anlatıyı ("fiziksel olarak eritiyor", "en acımasız kanıt") desteklemek için yetersizdir. ~~Sağlam olan tek şey: sodyum ile femur KMY arasında küçük, eGFR-bağımsız bir ilişki var~~; raporlanan eGFR ayarlı ilişki mevcut çıktı olmadan yeniden doğrulanamadı; bunun ötesindeki nedensel zincir bu projenin kendi test etmediği bir hipotezdir.
