# VA376 — ürik_asit kaynakça çeşitlendi (65. tur); matris v312

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; aracılık null'u, cinsiyet null'u ve BMI etkileşim null'u ayrı tiplerle tutuldu. 40-kaynak katmanı tamamlandı.

## 1. Denetim ve hedef seçimi

Denetim VA375-kanonik-v300.csv dosyasından sıfırdan hesaplandı. 40-kaynak katmanında yalnızca **ürik_asit** (71 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA358'de 37→40 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va376.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42639183** (2026, Food Sci Nutr) | 5773 İranlı, PHDI kohortu | Yüksek diyet uyumu hiperurisemi riskini **%25 azalttı**; HOMA-IR aracılık %91, DOĞRUDAN ETKİ anlamsız. |
| **42960139** (2026, Front Nutr) | 16.572 kişi, UHR-karotis | HR 1.06; erkeklerde anlamlı, **kadınlarda değil**; ayrım iyileşmesi yok. |
| **43040401** (2026, Genomics Inform) | 8884 Koreli, SLC2A9/ABCG2 | Varyantlar ilişkili **AMA** BMI/obezite etkileşimi yok. |

Sonuç: farklı kaynak **40 → 43**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `SUA+incident+cohort+diabetes`, `SUA+kidney+children+cohort`, `SUA+fructose+rats+sugar`; K5 not-associated/no-association/inverse sorguları.
- **42639183** diyetin doğrudan etkisinin anlamsız olduğunu, ilişkinin HOMA-IR ile aracılık edildiğini verdi → `MEASUREMENT_ABSENT`.
- **42960139** kadınlarda ilişki olmadığını ve risk sınıflandırmasını iyileştirmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **43040401** BMI/obezite etkileşimi olmadığını gösterdi → `MEASUREMENT_ABSENT`.
- 42574488, 43058476, 42736555, 42499222, 42513352, 42991583, 43083157, 42302737 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Diyet:** 42639183 gezegensel sağlık diyetinin ürik asidi dolaylı (insulin duyarlılığı) yolla etkilediğini gösterdi → korelasyon, doğrudan etki yok.
- **Biomarker:** 42960139 UHR'nin karotis lezyonlarını öngördüğünü ama klinik ayrım sağlamadığını verdi → kapsam sınırı.
- **Genetik:** 43040401 ürik asit lokuslarının BMI'ye göre değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **Beşli açık:** insan kohortları; hipotalamus + ürik_asit + fruktoz + iştah/leptin bir arada yok (K12e). Bu turda köprü eklenmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (doğrudan etki, kadın ve BMI etkileşim null'ları) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — kardiyovasküler/böbrek/kohort | **Tuttu** (insan kohortları ve GWAS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan prospektif/retrospektif kohortlar ve GWAS; §A.4 korundu. Diyet önerisi yok; aracılık analizinin geniş güven aralığı ve ayrım iyileşmemesi açıkça belirtildi. Ledger'a yazılmadı.

## 7. Graf ve matris v312

| Ölçü | VA375 | VA376 |
|---|---|---|
| Kenar | 2709 | **2718** (+9) |
| Düğüm | 1107 | **1110** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 227964.0 > iştah 147018.6 > hipotalamus 107677.8 > inflamasyon 54386.4 > leptin 53486.0 > CBF 39196.5.

## 8. AIKit iç-işleyiş bulgusu

209 uygulamanın ardından rule 7, ürik_asit'i tek bir 'yüksek = kötü' anlatısından çıkarıyor: diyet etkisi insulin duyarlılığıyla aracılık ediyor, ürikasit-HDL oranı kadınlarda işlemiyor ve ürikat lokusları BMI'ye göre değişmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA376 zinciri

VA44–VA375 → **VA376: ürik_asit 40→43 kaynağa çıkarıldı (aracılık null'u, cinsiyet null'u, BMI etkileşim null'u); 2718 kenar/1110 düğüm; matris v312**. 40-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va376_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
