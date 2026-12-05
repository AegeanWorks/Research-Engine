# VA-35: Osmolalite (Sodyum) ve Serbest T3 — Doğrudan Test

**Durum:** 🔍 Test Edildi, Desteklenmedi (Null Bulgu)
**Tarih:** 2026-09-26 (betik 2026-09-25'te yazılmış ama hiç çalıştırılıp raporlanmamıştı — "yetim betik", bkz. [INDEX §6n](../INDEX.md))
**Kullanılan Veri:** NHANES 2007-2012 (Tiroid Profili yalnızca bu döngülerde var, n=3.115)

## 1. Analizin Amacı ve Öngörü
VA-20a, 1988-2012 arası Serbest T3/T4 oranının (deiyodinaz aktivitesinin) seküler olarak çöktüğünü bulmuş ve bunun olası iki mekanizmasından birinin "Osmotik Kilit" (yüksek osmolalite/sodyum, vücudu su tutmak için metabolizmayı yavaşlatmaya zorlar) olduğunu öne sürmüştü — ama bu mekanizma o analizde doğrudan test edilmemişti. VA-35 bunu doğrudan test eder: BMI'dan bağımsız olarak, Serum Sodyumu (LBXSNASI, tonisite göstergesi) yüksek olan bireylerin Serbest T3'ü daha mı düşüktür?

Model: `Serbest T3 ~ Sodyum + BMI + Yaş + Kadın` (WLS, PSU-küme robust SE)

## 2. İstatistiksel Bulgular

| Değişken | Katsayı | p |
|---|---|---|
| Sodyum (LBXSNASI) | −0.0059 | 0.171 |
| BMI | +0.0038 | 0.006 |
| Yaş | −0.0088 | <0.0001 |
| Kadın | −0.1778 | <0.0001 |

Sodyumun yönü öngörülen yönde (negatif) ama **istatistiksel olarak anlamsız** (p=0.171, n=3.115).

## 3. Yorum

Bu, "Osmotik Kilit → BMR Çöküşü" zincirinin **doğrudan biyokimyasal testi** ve **desteklenmedi**. Yön doğru ama etki büyüklüğü küçük ve güven aralığı sıfırı kapsıyor. Örneklem, tiroid profili yalnızca 2007-2012 döngülerinde toplandığı için nispeten küçük (n=3.115) — bu, gerçek bir null mu yoksa güç (power) yetersizliği mi ayırt edilemiyor; ikisi arasında ayrım yapacak bir post-hoc güç hesabı yapılmadı.

Bu sonuç VA-20a'nın seküler trendini çürütmez (o ayrı bir zaman-serisi bulgusu, gerçek olabilir), ama VA-20a'nın önerdiği **iki mekanizmadan biri olan "osmotik kilit"i bu kesitsel veri düzeyinde desteklemiyor**. VA-20a'daki "Redüktif Stres" mekanizması ayrıca [VA-38](VA38-RAPOR.md)'de test edildi ve o da beklenenin tersi yönde çıktı — yani VA-20a'nın seküler T3/T4 düşüşünün *nedeni* hâlâ açık bir soru.

**Büyük Sentez'e etkisi:** Bu analiz [two-axis-synthesis.tex](../06_MAKALELER/two-axis-synthesis.tex)'te kaynak olarak **kullanılmadı** (makale zaten yalnızca VA-20a'nın ham seküler trend bulgusunu, mekanizma iddiası olmadan kullanıyordu) — bu null sonuç mevcut makaleyi etkilemiyor, ama gelecekte "osmotik kilit BMR'ı doğrudan düşürür" biçiminde bir iddia yazılırsa bu dosyaya bakılmalı.
