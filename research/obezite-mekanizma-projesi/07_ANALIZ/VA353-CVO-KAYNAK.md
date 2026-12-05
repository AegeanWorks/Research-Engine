# VA353 — CVO kaynakça çeşitlendi (42. tur); matris v289

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; Cx43 metabolik null'u, peptit durumu ve amilin sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA352-kanonik-v277.csv dosyasından sıfırdan hesaplandı. 37-kaynak katmanında **CVO** (61 kenar) vardı; hedef CVO seçildi (alfabetik ilk; son doğrudan hedef VA335'te 34→37 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va353.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41227339** (2025, Cells) | Fare DVC Cx43 knockdown | Astrosit/mikroglia morfolojisi değişti **AMA** metabolik fenotip değişmedi. |
| **41510371** (2026, J Poult Sci) | Civciv ICV NPY/α-MSH | Susamlikta α-MSH içmeyi bastırdı, NPY etkisiz; ad libitum NPY artırdı, mRNA değişmedi. |
| **42675707** (2026, Medicine) | MS/control kohort, serum amilin | Amilin düştü **AMA** ayırt edicilik zayıf, tek başına belirteç değil. |

Sonuç: farklı kaynak **37 → 40**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `area postrema+glucagon+mice+food intake`, `median eminence+barrier+not+review`, `circumventricular organ+leptin+transport+rats`; lezyon/KO/SFO aramaları.
- **41227339** yapısal değişime karşın metabolik null kaydetti → `MEASUREMENT_ABSENT`.
- **41510371** içme durumuna göre zıt peptit etkileri verdi → karşı-yön.
- **42675707** zayıf ayırt edicilik bildirdi → `MEASUREMENT_ABSENT`.
- 41638399, 42742987, 40904345, 40864749 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **DVC:** 41227339 glial tampon sistemi olduğunu gösterdi → `MEASUREMENT_ABSENT` + `mek:astrosit` köprüsü.
- **Peptitler:** 41510371 merkezi NPY/α-MSH etkisinin duruma bağlı olduğunu verdi → iştah köprüsü.
- **Amilin:** 42675707 düşük düzeylerin zayıf belirteç olduğunu kaydetti → `PARTIAL_MEASUREMENT`.
- **Beşli açık:** fare DVC, civciv ICV, insan kohort; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (metabolik null; zıt peptit etkileri; zayıf ayırt edicilik) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — AP/NTS/ME | **Kısmen tuttu** (DVC, ICV dolaylı; AP/NTS doğrudan ölçülmedi) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 4'ü zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/civciv/insan modelleri; §A.4 korundu. RNAi, ICV peptit uygulaması ve ELISA deneysel/ölçümsel yöntemlerdir, öneri değil; 42675707 nörolojik kohortdur, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v289

| Ölçü | VA352 | VA353 |
|---|---|---|
| Kenar | 2423 | **2436** (+13) |
| Düğüm | 1038 | **1041** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 198632.5 > iştah 127942.8 > hipotalamus 98332.6 > leptin 50524.4 > inflamasyon 46916.1 > CBF 34180.0.

## 8. AIKit iç-işleyiş bulgusu

186 uygulamanın ardından rule 7, CVO'yu tek bir 'kan-beyin penceresi' anlatısından çıkarıyor: glial yapı değişirken metabolizma korunuyor, aynı peptit içme durumuna göre zıt çalışıyor ve düşük amilin zayıf bir belirteç olarak kalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA353 zinciri

VA44–VA352 → **VA353: CVO 37→40 kaynağa çıkarıldı (Cx43 null'u, peptit durumu, amilin sınırı; astrosit/iştah köprüleri); 2436 kenar/1041 düğüm; matris v289**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va353_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
