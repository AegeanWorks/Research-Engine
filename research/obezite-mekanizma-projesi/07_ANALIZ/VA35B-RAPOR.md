# VA-35b: Diyet Soda ve İstirahat Nabzı — Doğrudan Test

**Durum:** 🔍 Test Edildi, Desteklenmedi (Null Bulgu)
**Tarih:** 2026-09-26 (betik 2026-09-25'te yazılmış ama hiç çalıştırılıp raporlanmamıştı — "yetim betik", bkz. [INDEX §6n](../INDEX.md))
**Kullanılan Veri:** NHANES 2005-2018 (n=31.683)

## 1. Analizin Amacı ve Öngörü
[VA-28](VA28-RAPOR.md), diyet soda tüketiminin osmolalite üzerinden Vazopressin salgılattığını ve bunun BMI'ı bağımsız olarak artırdığını bulmuştu. Vazopressinin bilinen bir diğer etkisi tansiyonu (V1a reseptörü, vazokonstriksiyon) yükseltmesidir. Eğer BMR de bu yolla çöküyorsa, refleks bradikardi (tansiyon yükselirken nabzın düşmesi) beklenebilir. Hipotez: Diyet soda tüketenlerin istirahat nabzı, BMI'dan bağımsız olarak daha düşüktür.

Model: `Nabız (BPXPLS) ~ Diyet Soda + BMI + Yaş + Kadın` (WLS, PSU-küme robust SE)

## 2. İstatistiksel Bulgular

| Değişken | Katsayı | p |
|---|---|---|
| Diyet Soda | +0.3782 | 0.116 |
| BMI | +0.2471 | <0.0001 |
| Yaş | −0.1094 | <0.0001 |
| Kadın | +2.7964 | <0.0001 |

Diyet soda katsayısı **öngörülenin ters yönünde** (pozitif, yani nabız hafifçe daha yüksek — beklenen "düşük nabız/bradikardi" değil) ve **istatistiksel olarak anlamsız** (p=0.116).

## 3. Yorum

Bu, "Vazopressin kilidi → BMR/nabız çöküşü" hipotezinin nabız üzerinden **doğrudan testi** ve **desteklenmedi**: ne yön ne de anlamlılık hipotezle uyuşuyor. Bu tek başına Vazopressin-BMR zincirini çürütmez (nabız, BMR'ın kaba ve çok nedenli bir vekilidir — kafein/refleks kompanzasyon mekanizmaları burada gürültü kaynağı olabilir), ama bu spesifik dolaylı kanıt yolunu kapatıyor.

**Not:** Bu betikte eGFR kontrolü yapılmadı — nabız, böbrek fonksiyonuyla VA-25/28'deki BMI/KMY sonlanımları kadar doğrudan ilişkili değil, bu yüzden eGFR-karıştırıcı riski buradaki öncelik listesinde düşük. Sonuç zaten null olduğu için bu kontrol eklense de yorumu değiştirmesi beklenmez.

**Büyük Sentez'e etkisi:** [two-axis-synthesis.tex](../06_MAKALELER/two-axis-synthesis.tex)'te kaynak olarak **kullanılmadı**, etkilenmiyor.
