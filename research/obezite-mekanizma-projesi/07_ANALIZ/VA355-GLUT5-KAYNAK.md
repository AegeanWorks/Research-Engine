# VA355 — GLUT5 kaynakça çeşitlendi (44. tur); matris v291

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; GLP-2 blokaji, 3HB baskısı ve GLUT8 ölçüm sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA354-kanonik-v279.csv dosyasından sıfırdan hesaplandı. 37-kaynak katmanında **GLUT5** (66 kenar) vardı; hedef GLUT5 seçildi (alfabetik ilk; son doğrudan hedef VA337'de 34→37 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va355.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39855562** (2025, Mol Metab) | Fare, GLP-2R blokaji | Fruktoz bağırsak glukoz algısını bozdu; Glp2r blokaji taşıyıcı artışını ve steatozu **önledi**. |
| **42330303** (2026, Diabetes) | STZ T1D fare + 3HB | 3HB GLUT5/GLUT2/SGLT1 aşırı ifadesini **baskıladı** (GPR109A/PI3K-AKT-mTOR). |
| **40638391** (2025, Cell Rep) | Fare, ANGPTL3 KD | Karaciğer fruktoz alımı azaldı; **GLUT8/slc2a8** ölçüldü, GLUT5 doğrudan ölçülmedi. |

Sonuç: farklı kaynak **37 → 40**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `SLC2A5+KO+fructose+mice+intestine`, `GLUT5+inhibitor+not+body weight`, `GLUT5+cancer+fructose+human cells`.
- **39855562** Glp2r blokajının koruyucu olduğunu verdi → karşı-yön.
- **42330303** 3HB'nin GLUT5'i baskıladığını kaydetti → karşı-yön.
- **40638391** knock-down ile fruktoz alımının azaldığını gösterdi → `PARTIAL_MEASUREMENT`.
- 41224716, 41408829, 42675041, 39106294, 41783576, 42360090, 41619507, 42509861 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **GLP-2:** 39855562 bağırsak taşıyıcı programını karaciğer steatozuna bağladı → fruktoz/DNL köprüleri.
- **Keton:** 42330303 GLUT5 düzenlemesini GPR109A sinyaline bağladı → fruktoz köprüsü.
- **Ölçüm sınırı:** 40638391 GLUT5 yerine GLUT8 ölçtü; taşıyıcı ailesi bağlamı olarak `PARTIAL_MEASUREMENT` ile kaydedildi.
- **Beşli açık:** fare bağırsak/karaciğer; hipotalamus + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (blokaj korudu; 3HB baskıladı; knockdown alımı azalttı) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — bağırsak/karaciğer/tümör | **Kısmen tuttu** (bağırsak/karaciğer; tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/sıçan modelleri; §A.4 korundu. Glp2(3-33), 3HB ve ANGPTL3 KD deneysel uygulamalardır, öneri değil; 40638391 GLUT5 yerine GLUT8 ölçtüği için ölçüm kapsamı açıkça sınırlandırıldı. Ledger'a yazılmadı.

## 7. Graf ve matris v291

| Ölçü | VA354 | VA355 |
|---|---|---|
| Kenar | 2447 | **2461** (+14) |
| Düğüm | 1044 | **1047** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 203298.8 > iştah 128798.4 > hipotalamus 98444.9 > leptin 50696.7 > inflamasyon 47171.8 > CBF 34363.0.

## 8. AIKit iç-işleyiş bulgusu

188 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz taşıyıcısı' anlatısından çıkarıyor: GLP-2 blokaji taşıyıcı programını geri alıyor, ketonlar GLUT5'i baskılıyor ve karaciğer fruktoz alımı GLUT8 üzerinden düzenleniyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA355 zinciri

VA44–VA354 → **VA355: GLUT5 37→40 kaynağa çıkarıldı (GLP-2 blokaji, 3HB baskısı, GLUT8 ölçüm sınırı; fruktoz/DNL köprüleri); 2461 kenar/1047 düğüm; matris v291**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va355_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
