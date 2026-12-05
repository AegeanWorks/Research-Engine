# VA341 — CB1 kaynakça çeşitlendi (30. tur); matris v277

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; damar kasılması, efor süresi ve ikincil sonuç null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA340-kanonik-v265.csv dosyasından sıfırdan hesaplandı. 35-kaynak katmanında **CB1** (62 kenar) vardı; hedef CB1 seçildi (alfabetik ilk; son doğrudan hedef VA323'te 32→35 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va341.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41751183** (2026, Biomedicines) | LDLR-CB1R çift KO, HFD | Fenilefrin kasılması arttı; CB1 yokluğunda damar duvarı/elastin değişti. |
| **42921228** (2026, ACS Pharmacol Transl Sci) | Fare, ICV AM251/AM630 | Her iki antagonist kuvveti artırdı **ama** yalnız CB1 blokaji efor **süresini** uzattı. |
| **42272837** (2026, Front Pharmacol) | Sıçan MCT-PH, JD5037+1400W | PH iyileşti **ama** akciger hipertrofisi/EKG/inotropide etki yok. |

Sonuç: farklı kaynak **35 → 38**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `CB1 receptor+KO+obesity+food intake+mice`, `cannabinoid CB1+not+body weight+human trial`, `endocannabinoid+adipocyte+insulin+human cells`.
- **41751183** CB1 yokluğunda aort kasılmasının arttığını verdi → karşı-yön.
- **42921228** CB1 blokajının efor süresini uzattığını kaydetti → karşı-yön.
- **42272837** bazı ikincil sonuçlarda etki olmadığını gösterdi → `MEASUREMENT_ABSENT`.
- 42004545, 41096816, 40777046, 42113966, 42965085, 41867680 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Damar:** 41751183 CB1'in patolojik damar duvar sinyalini düzenlediğini gösterdi → `PARTIAL_MEASUREMENT` (KO kasırmayı artırdı).
- **Motor:** 42921228 CB1 ve CB2 etkilerini kuvvet/süre ekseninde ayırdı → `ANIMAL_MECHANISM` + karşı-yön; parkinson modeli, obezite iddiası yok.
- **PH null'u:** 42272837 çift blokajın faydasına karşın bazı ölçümlerde etkisiz olduğunu verdi → `MEASUREMENT_ABSENT` + `mek:inflamasyon` köprüsü.
- **Beşli açık:** fare damar/motor ve sıçan PH; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (KO kasılması arttı; blokaj eforu uzattı; ikincil null'lar) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — merkezi/adipoz/klinik | **Kısmen tuttu** (damar, motor, pulmoner; adipoz/klinik bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/sıçan modelleri; §A.4 korundu. Genetik KO, AM251/AM630 ve JD5037 deneysel uygulamalardır, öneri değil; 42921228 parkinson, 42272837 PH modelidir. Ledger'a yazılmadı.

## 7. Graf ve matris v277

| Ölçü | VA340 | VA341 |
|---|---|---|
| Kenar | 2274 | **2285** (+11) |
| Düğüm | 1002 | **1005** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 190063.3 > iştah 117151.0 > hipotalamus 89037.8 > leptin 49110.9 > inflamasyon 42767.0 > POMC-AgRP 30847.2.

## 8. AIKit iç-işleyiş bulgusu

174 uygulamanın ardından rule 7, CB1'i tek bir 'iştah artırıcı reseptör' anlatısından çıkarıyor: yokluğu damar kasılmasını artırabiliyor, blokajı iştah dışı motor dayanıklılığı uzatıyor ve pulmoner fayda bazı ölçümlerde görünmüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA341 zinciri

VA44–VA340 → **VA341: CB1 35→38 kaynağa çıkarıldı (damar KO karşı-yönü, efor süresi, PH ikincil null'ları; iltihap köprüsü); 2285 kenar/1005 düğüm; matris v277**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va341_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
