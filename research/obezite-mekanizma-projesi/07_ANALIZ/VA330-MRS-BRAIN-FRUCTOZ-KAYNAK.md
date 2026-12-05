# VA330 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (19. tur); matris v266

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; oksidatif/glukoz ayrımı, beyin-perifer uyumsuzluğu ve PET görünmezliği ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA329-kanonik-v254.csv dosyasından sıfırdan hesaplandı. 33-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (53 kenar) vardı; hedef MRS_BRAIN_FRUCTOZ seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va330.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41934329** (2026, J Cereb Blood Flow Metab) | İnsan, 8 RRMS + 8 kontrol, 3T DMI | Beyaz madde 2H-Glx oksidasyonu EDSS ile **negatif** (r=-.71) AMA 2H-Glc değişmedi (r=-.13, p=.76). |
| **40273422** (2026, Invest Radiol) | İnsan, 6 gönüllü, 7T bSSFP DMI | SNR 3 kat, çözünürlük 2 kat; beyin Glc AUC'si interstisyel Glc'nin **1/3.4'ü**. |
| **41712132** (2026, Magma) | İnsan, 5 MRI-negatif/FDG-PET-pozitif epilepsi, 7T DMI | 2H-Glc bölgesel farkı küçük, 2H-Glx belirgin; DMI konvansiyonel yöntemin görmediği değişimi yakaladı. |

Sonuç: farklı kaynak **33 → 36**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Altı ayrı sorgu: `MRS+brain+fructose+metabolites`, `MRS+13C fructose+brain+human`, `fructose+brain+spectroscopy+not+liver`, `DMI+brain+glucose+human`, `13C MRS+brain+glucose+mouse`, `1H MRS+brain+obesity+human`.
- **41934329** glukoz alımı değişmezken oksidatif metabolizmanın düştüğünü gösterdi → `MEASUREMENT_ABSENT`.
- **40273422** beyin glukozunun periferden 3.4 kat düşük olduğunu verdi → karşı-yön/ayrışma.
- **41712132** Glc farkı küçük, Glx farkı belirgin olduğunu kaydetti → `MEASUREMENT_ABSENT` + PET köprüsü.
- 41873554, 41762352, 42216701, 41863390, 42712815, 40820229, 41893947, 42978998 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Oksidatif/Glc ayrımı:** 41934329 DMI'nin glukoz alımını değil oksidatif dönüşümü yansıttığını gösterdi → `MEASUREMENT_ABSENT`.
- **Beyin-perifer:** 40273422 dinamik MRSI'yı zaman boyutuyla kaydetti → `TEMPORAL_CONTEXT`; sistemik CGM ile beyin sinyali ayrışıyor.
- **PET köprüsü:** 41712132 FDG-PET-pozitif ama MRI-negatif olgularda DMI'nin ek bilgi verdiğini gösterdi → `mek:PET_beyin_metabolizma` köprüsü.
- **Beşli açık:** insan beyin ²H-glukoz MRS; fruktoz doğrudan ölçülmedi, hipotalamus/iştah/leptin yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (Glc değişmezliği; beyin-perifer 3.4x fark; küçük Glc bölgesel etki) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/hipotalamus/iştah bir arada yok) |
| Ö4 — beyin spektroskopi | **Tuttu** (üçü de insan beyin MRS/DMI) |
| En çok yanlış çıkmasını beklediğim Ö1 | **Kısmen yanlış** — dar literatüre karşın üç birincil bulundu |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan beyin MRS/DMI çalışmaları; §A.4 korundu. Oral ²H-glukoz ve FDG-PET deneysel ölçümlerdir, öneri değil; ²H-glukoz fruktoz değildir, düğüme yöntemsel komşuluk olarak bağlandı. Ledger'a yazılmadı.

## 7. Graf ve matris v266

| Ölçü | VA329 | VA330 |
|---|---|---|
| Kenar | 2137 | **2147** (+10) |
| Düğüm | 969 | **972** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 177028.4 > iştah 110354.2 > hipotalamus 83153.0 > leptin 47428.7 > inflamasyon 37838.0 > POMC-AgRP 29877.9.

## 8. AIKit iç-işleyiş bulgusu

163 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u tek bir 'beyin şeker sinyali' anlatısından çıkarıyor: oksidatif dönüşüm glukoz alımından ayrışıyor, beyin sinyali_periferden farklı seyrediyor ve DMI FDG-PET'in görünmediği değişimi yakalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA330 zinciri

VA44–VA329 → **VA330: MRS_BRAIN_FRUCTOZ 33→36 kaynağa çıkarıldı (oksidatif/Glc ayrımı, beyin-perifer uyumsuzluğu, PET görünmezliği; PET köprüsü); 2147 kenar/972 düğüm; matris v266**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va330_mrs_beyin_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
