# VA295 — Beyin MRS/fruktoz kaynakça çeşitlendi (5. tur); matris v231

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; MRS glukoz düşüşü, taşıma/TCA ayrışması ve nöroenerjetik-iştah null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA294-kanonik-v219.csv dosyasından sıfırdan hesaplandı. 27-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (37 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA278'de 24→27 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va295.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41638639** (2026, Am J Physiol) | Genç yetişkin obez/kontrol, ¹³C-MRS | Akut hiperglidemide obezlerde beyin glukozu **düşük**; plazma aromatik amino asit/glukagon ile negatif korelasyon. |
| **38764181** (2024, Obesity) | n=11 zayıf vs n=7 obez, ¹³C-MRS+klamp | Beyin glukoz taşıma oranı ~%20 **düşük** AMA serebral TCA akışı **aynı**; NEFA ile negatif korelasyon. |
| **41470820** (2025, Nutrients) | n=30, burun içi C vitamini RCT, ³¹P-MRS | Obez grupta PCr düşüşü azaldı, insulin yanıtı iyileşti **ama gıda alımı değişmedi**. |

Sonuç: farklı kaynak **27 → 30**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `MRS+brain+glucose 2024-2026`, `deuterium metabolic imaging+brain`, `1H-MRS+brain+metabolites+obesity`, `MRS+brain+fructose`.
- **38764181** taşıma kapasitesi düşerken TCA akışının değişmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **41470820** nöroenerjetik iyileşmeye karşın gıda alımının değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **42128812** tekrarlayan hipogliseminin beyin glukoz taşımasını artırmadığını gösterdi → null kayıt; 3-kaynak sınırı nedeniyle eklenmedi.
- 41762352, 42480881, 42216701, 38472611, 41185142 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **MRS glukoz düşüşü:** 41638639 obezitede merkezi glukoz yanıtının körelmesini periferik amino asit/glukagon değişimleriyle ilişkilendirdi → ikincil analiz, `PARTIAL_MEASUREMENT`.
- **Taşıma≠metabolizma:** 38764181 MRS ile taşıma kapasitesi düşükken TCA akışının korunduğunu gösterdi → bu ayrışma `MEASUREMENT_ABSENT` ile tutuldu.
- **Nöroenerjetik/iştah:** 41470820 ³¹P-MRS ile PCr'yi ölçtü ve standart büfe ile gida alımını kaydetti → `mek:istah_davranis` köprüsü; etki glukoz değil. Fruktoz hiçbirinde ölçülmedi.
- **Beşli açık:** insan MRS kortikal/glukoz ölçümleri; hipotalamus ve fruktoz yok → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (TCA akışı aynı; gida alımı değişmedi; hipoglisemi null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/hipotalamus yok) |
| Ö4 — hayvan/kortikal/tümör MRS | **Kısmen tuttu** (insan kortikal MRS; hayvan/tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan MRS kohort/RCT'leri; §A.4 korundu. Burun içi C vitamini kaynakta deneysel uygulamadır, öneri değil. Glukoz/amino asit ölçümleri fruktoz değildir; merkezi fruktoz iddiası aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v231

| Ölçü | VA294 | VA295 |
|---|---|---|
| Kenar | 1752 | **1761** (+9) |
| Düğüm | 864 | **867** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 149071.9 > iştah 83785.7 > hipotalamus 67418.7 > leptin 42537.7 > inflamasyon 29461.5 > POMC-AgRP 26744.1.

## 8. AIKit iç-işleyiş bulgusu

128 uygulamanın ardından rule 7, beyin MRS/fruktoz için üç katmanı ayırıyor: obezitede körelen merkezi glukoz yanıtı, taşıma kapasitesi değişirken korunan TCA akışı ve nöroenerjetiği iyileşip iştahı değiştirmeyen C vitamini müdahalesi. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA295 zinciri

VA44–VA294 → **VA295: MRS_BRAIN_FRUCTOZ 27→30 kaynağa çıkarıldı (merkezi glukoz körelmesi, taşıma/TCA ayrışması, nöroenerjetik/iştah null'u); 1761 kenar/867 düğüm; matris v231**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va295_mrs_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
