# VA388 — fMRI_food_cue kaynakça çeşitlendi (77. tur); matris v324

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; BMI null'u, öncü kanıt ve kesitsel GDM bağlantısı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA387-kanonik-v312.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında **fMRI_food_cue** (67 kenar) vardı; hedef fMRI_food_cue seçildi (alfabetik ilk; son doğrudan hedef VA370'te 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va388.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40845935** (2025, Physiol Behav) | 47 yetişkin, gıda Pavlovyen + fMRI | Sign-tracking WHR ile ilişkili **AMA BMI ile değil**. |
| **40681585** (2025, Sci Rep) | Ergen, food fussiness fMRI | Meyve/sebze isteği ve yanıtı farklı; öncü kanıt. |
| **39198584** (2024, Int J Obes) | 90 çocuk, GDM maruziyeti | Hipokampal-ödül FC arttı (kesitsel). |

Sonuç: farklı kaynak **42 → 45**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `food cue+fMRI+obesity+reward+children`, `food cue reactivity+weight loss+human`, `food image+fMRI+insulin+human`; K5 no-difference/not-significant/no-change sorguları.
- **40845935** BMI ile ilişki olmadığını verdi → `MEASUREMENT_ABSENT`.
- **40681585** sonuçları öncü kanıt olarak sundu → `PARTIAL_MEASUREMENT`.
- **39198584** kesitsel GDM tasarımını açıkça belirtti → `PARTIAL_MEASUREMENT`.
- 42657320, 43051149, 42949946, 42477311, 42834140, 42938517 zaten grafikte; derlemeler/önbaskılar elendi.

## 4. Kopru ve sınırlar

- **Pavlovyen:** 40845935 gıda ipucu değerinin merkezi yağlanmayla ilişkili ama BMI ile ilişkisiz olduğunu verdi → iştah köprüsü + null.
- **Fussiness:** 40681585 meyve/sebze ve yüksek enerjili ipuçlarına farklı yanıtı ölçtü → iştah köprüsü.
- **GDM:** 39198584 hipokampal-ödül bağlantısını anne gestasyonel diyabetiyle ilişkilendirdi → hipokampus/iştah köprüleri.
- **Beşli açık:** insan+hipotalamus+fMRI_food_cue+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (BMI null'u; WHR ilişkisi; kesitsel sınır) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan reward/kortikal | **Tuttu** (üçü de insan fMRI) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan gıda ipucu fMRI kohortları; §A.4 korundu. 40681585 öncü, 39198584 kesitseldir; hiçbiri nedensel mekanizma kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v324

| Ölçü | VA387 | VA388 |
|---|---|---|
| Kenar | 2847 | **2858** (+11) |
| Düğüm | 1143 | **1146** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 237468.0 > iştah 158546.8 > hipotalamus 110799.0 > inflamasyon 57655.4 > leptin 54708.1 > CBF 43765.4.

## 8. AIKit iç-işleyiş bulgusu

221 uygulamanın ardından rule 7, fMRI_food_cue'yu tek bir 'obezite reward yanıtı artışı' anlatısından çıkarıyor: sign-tracking merkezi yağlanmayla ilişkilenip BMI'yle ilişkilenmiyor, seçici yeme ipucu yanıtları değiştiriyor ve anne GDM maruziyeti hipokampal-ödül bağlantısını yükseltiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA388 zinciri

VA44–VA387 → **VA388: fMRI_food_cue 42→45 kaynağa çıkarıldı (BMI null'u, fussiness öncü yanıtı, GDM hipokampal FC; iştah/hipokampus köprüleri); 2858 kenar/1146 düğüm; matris v324**. 42-kaynak katmanında yalnızca tanycit kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va388_fmri_food_cue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
