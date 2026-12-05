# VA324 — FGF21 kaynakça çeşitlendi (13. tur); matris v260

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; karaciğer stres yolları, FGF21 knockdown karşı-yönü ve morfoloji null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA323-kanonik-v248.csv dosyasından sıfırdan hesaplandı. 32-kaynak katmanında **FGF21** (50 kenar) vardı; hedef FGF21 seçildi (alfabetik ilk; son doğrudan hedef VA305'te 29→32 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va324.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42461584** (2026, Obesity) | Fare karaciğer ASK1 + insan karaciğer | ASK1, ATF4 ile FGF21'i artırdı; HFD farede kilo düştü, enerji harcaması arttı; FGF21 knockdown faydayı **kısmen geri aldı**; insan ASK1↔FGF21 pozitif, BMI↔negatif. |
| **41538425** (2026, Diabetes) | Fare karaciğer PPA1 KO | GCN2/eIF2α/ATF4 ile FGF21 arttı, browning/termoregenez; FGF21 knockdown korumayı **kısmen geri aldı**. |
| **43056432** (2026, Diabetes) | Fare kas DRP1 KO | Obezite direnci, FGF21/GDF15 myokinleri arttı **ama** mitokondriyal morfoloji/solunum değişmedi. |

Sonuç: farklı kaynak **32 → 35**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `FGF21+knockout+obesity+energy expenditure`, `FGF21+not+weight loss+human trial`, `FGF21+fructose+liver+mice`.
- **42461584 / 41538425** FGF21 knockdown'ın koruyucu fenotipi kısmen geri aldığını gösterdi → karşı-yön.
- **43056432** metabolik faydanın mitokondriyal morfoloji değişimi olmadan gerçekleştiğini kaydetti → `MEASUREMENT_ABSENT`.
- **42100018** FGF21 nötralizasyonunun pachymic acid etkisini azalttığını verdi → karşı manipülasyon.
- 42957849, 42570698, 42435974, 42883860, 43024104, 42588053, 42564630, 41638650 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **ASK1–ATF4–FGF21:** 42461584 karaciğer stres kinazını FGF21 sentezine bağladı; insan korelasyonu gözlemsel, nedensellik kurmaz.
- **PPA1:** 41538425 FGF21'in koruyucu etkinin yalnızca kısmi medyatörü olduğunu gösterdi → `PARTIAL_MEASUREMENT`.
- **DRP1:** 43056432 kas myokinlerini artırırken morfoloji/solunum ölçümlerinde değişim olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **Beşli açık:** fare karaciğer/kas ve insan karaciğer korelasyonu; hipotalamus + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (FGF21 knockdown kısmi geri alma; morfoloji null'u) |
| Ö3 — beşli açık | **Tuttu** (merkezi/fruktoz ölçümü yok) |
| Ö4 — karaciğer/adipoz/klinik | **Kısmen tuttu** (karaciğer/kas; klinik kohort yerine insan karaciğer korelasyonu) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare karaciğer/kas modelleri ve insan karaciğer korelasyonu; §A.4 korundu. AAV-shRNA, genetik KO ve nötralize edici antikor deneysel uygulamalardır, öneri değil; insan verisi korelasyoneldir. Ledger'a yazılmadı.

## 7. Graf ve matris v260

| Ölçü | VA323 | VA324 |
|---|---|---|
| Kenar | 2066 | **2076** (+10) |
| Düğüm | 951 | **954** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 172194.6 > iştah 104930.7 > hipotalamus 80989.3 > leptin 45993.6 > inflamasyon 37260.9 > CBF 29098.3.

## 8. AIKit iç-işleyiş bulgusu

157 uygulamanın ardından rule 7, FGF21'i tek bir 'karaciğerden gelen faydalı hormon' anlatısından çıkarıyor: farklı karaciğer stres yolları aynı hormonu indükliyor, knockdown faydayı yalnızca kısmen geri alıyor ve kas myokinleri morfoloji değişmeden sistemik etki yaratıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA324 zinciri

VA44–VA323 → **VA324: FGF21 32→35 kaynağa çıkarıldı (ASK1/ATF4, PPA1/GCN2, DRP1 myokin null'u); 2076 kenar/954 düğüm; matris v260**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va324_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
