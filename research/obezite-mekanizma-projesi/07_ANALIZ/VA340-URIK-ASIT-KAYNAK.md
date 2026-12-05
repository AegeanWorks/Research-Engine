# VA340 — ürik_asit kaynakça çeşitlendi (29. tur); matris v276

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; süksinat karşı-yönü, öngörü null'u ve BMI aracılığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA339-kanonik-v264.csv dosyasından sıfırdan hesaplandı. 34-kaynak katmanında yalnızca **ürik_asit** (56 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA322'de 31→34 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va340.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43092846** (2026, Nutrients) | HUA fare + SUB12 probiyotik | Serum UA/XOD/böbrek iltihabı azaldı; **süksinat takviyesi XOD'yi artırdı**. |
| **42499222** (2026, J Clin Lab Anal) | 5719 kişi, 8.2 yıl kohort | SUA her mg/dL'de T2D riskini artırdı **ama** modele eklemek öngörüyü iyileştirmedi. |
| **42736555** (2026, BMC Endocr Disord) | CHARLS, 8150 kişi | UA-T2D ilişkisi büyük ölçüde **BMI aracılı**; yüksek-UA/düşük-NHHR referansla aynı. |

Sonuç: farklı kaynak **34 → 37**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `uric acid+fructose+knockout+mice+liver`, `serum uric acid+not+cardiovascular risk+mendelian`, `uric acid+obesity+cohort+incident diabetes`.
- **42499222** istatistiksel ilişki olmasına karşın öngörü katkısı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42736555** yüksek UA'nın düşük NHHR ile birlikte risk artırmadığını verdi → karşı-yön.
- **43092846** süksinat takviyesinin XOD'yi artırdığını gösterdi → karşı manipülasyon.
- 43016920, 42336330, 42717509, 41973151, 42991583, 42190810 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Süksinat/XOD:** 43092846 probiyotiğin ürik asidi SUCNR1/HIF-1α/XOD üzerinden düşürdüğünü gösterdi → `mek:inflamasyon` köprüsü (böbrek iltihabı).
- **Öngörü null'u:** 42499222 anlamlı HR'ye karşın modele katkı olmadığını verdi → `MEASUREMENT_ABSENT`; kohort gözlemsel.
- **BMI aracılığı:** 42736555 UA etkisinin büyük ölçüde BMI'den geçtiğini gösterdi → karşı-yön kaydı.
- **Beşli açık:** fare HUA ve insan kohortları; hipotalamus + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (öngörü katkısı yok; BMI aracılığı; süksinat XOD'yi artırdı) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — böbrek/karaciğer/kohort | **Tuttu** (fare HUA, iki insan kohortu) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare HUA modeli ve insan kohortları; §A.4 korundu. SUB12, süksinat ve kohort analizleri deneysel/gözlemseldir, öneri değil; kohortlar nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v276

| Ölçü | VA339 | VA340 |
|---|---|---|
| Kenar | 2265 | **2274** (+9) |
| Düğüm | 999 | **1002** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 188916.4 > iştah 116850.9 > hipotalamus 88324.2 > leptin 49005.3 > inflamasyon 42001.0 > POMC-AgRP 30764.2.

## 8. AIKit iç-işleyiş bulgusu

173 uygulamanın ardından rule 7, ürik_asit'i tek bir 'fruktozun zararlı ürünü' anlatısından çıkarıyor: süksinat sinyali üretimi artırabiliyor, serum ürik asit istatistiksel olarak anlamlı olmasına karşın klinik öngörüye katkı sunmuyor ve diyabet ilişkisi büyük ölçüde BMI üzerinden işliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA340 zinciri

VA44–VA339 → **VA340: ürik_asit 34→37 kaynağa çıkarıldı (süksinat/XOD karşı-yönü, öngörü null'u, BMI aracılığı; iltihap köprüsü); 2274 kenar/1002 düğüm; matris v276**. 34-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va340_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
