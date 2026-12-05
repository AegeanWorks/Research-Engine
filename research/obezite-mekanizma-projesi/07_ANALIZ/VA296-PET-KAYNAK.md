# VA296 — Beyin PET kaynakça çeşitlendi (4. tur); matris v232

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; DBS null'u, GLP-1R KO eşleşmesi ve genetik varyant ayrımı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA295-kanonik-v220.csv dosyasından sıfırdan hesaplandı. 27-kaynak katmanında **PET_beyin_metabolizma** (36 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA256). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va296.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40783486** (2025, Transl Psychiatry) | Zucker sıçan, lateral hipotalamus DBS | Kilo alımı ve gıda alımı **azalmadı**; hipokampal hipermetabolizma/sinaptogenez oldu ama biliş iyileşmedi. |
| **39389952** (2024, Nutr Diabetes) | GLP-1R KO fare, DMRS+FDG-PET+rs-fMRI | Metabolik hız ve FDG alımı **azaldı**, rs-fMRI bağlantılılığı düştü. |
| **37601408** (2023, Brain Commun) | n=725 yaşlı, FNDC5 rs1746661 | Bellek bölgelerinde glukoz metabolizması azaldı, Aβ PET arttı **ama biliş/CSF değişmedi**. |

Sonuç: farklı kaynak **27 → 30**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `FDG-PET+brain+obesity 2024-2026`, `PET+brain glucose+metabolic syndrome`, `PET+brain+insulin resistance`, `PET+hypothalamus+glucose`.
- **40783486** hipotalamik DBS'in kilo/gıda alımını etkilemediğini bildirdi → `MEASUREMENT_ABSENT`.
- **37601408** PET değişikliklerine karşın biliş/CSF belirteçlerinin aynı olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- 41213081, 40926735, 40775126, 39644424, 37824728, 41596611 zaten grafikte; 38651416 protokol olduğu için elendi.

## 4. Kopru ve sınırlar

- **DBS null'u:** 40783486 doğrudan hipotalamusu uyarmasına karşın obeziteyi düzelttiğini göstermedi → 'hipotalamusu uyarmak yeterli' anlatısına karşı kayıt; `mek:hipotalamus`, `mek:istah_davranis`, `mek:hipokampus` köprüleri.
- **GLP-1R eşleşmesi:** 39389952 aynı hayvanlarda PET metabolizması ve rs-fMRI bağlantılılığını birlikte ölçtü → `mek:RS_fMRI` köprüsü.
- **Genetik varyant:** 37601408 FNDC5 alelinin metabolik PET imzasını değiştirdiğini ama klinik/CSF sonlanımlarını etkilemediğini gösterdi → hedef–sonlanım ayrışması.
- **Beşli açık:** PET glukoz/Aβ ölçümleri; fruktoz ve iştah/leptin birlikte yok → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (DBS kilo/gida etkilemedi; biliş/CSF null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/iştah ölçümü yok) |
| Ö4 — kortikal/tümör/klinik | **Kısmen tuttu** (insan kohort ve hayvan PET; tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 6'sı zaten grafikte, 1'i protokol nedeniyle elendi |

## 6. Dürüst kısıt

İnsan kohort ve sıçan/fare PET çalışmaları; §A.4 korundu. Derin beyin stimülasyonu kaynakta deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v232

| Ölçü | VA295 | VA296 |
|---|---|---|
| Kenar | 1761 | **1773** (+12) |
| Düğüm | 867 | **870** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 149547.2 > iştah 84455.6 > hipotalamus 68158.3 > leptin 42588.1 > inflamasyon 29486.8 > POMC-AgRP 26820.1.

## 8. AIKit iç-işleyiş bulgusu

129 uygulamanın ardından rule 7, beyin PET için üç katmanı ayırıyor: hipotalamik uyarımın obeziteyi düzeltmemesi, GLP-1R yokluğunda metabolizma ve bağlantılılığın birlikte bozulması ve genetik bir varyantın PET imzası bırakıp klinik sonlanım bırakmaması. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA296 zinciri

VA44–VA295 → **VA296: PET_beyin_metabolizma 27→30 kaynağa çıkarıldı (DBS null'u, GLP-1R KO metabolizma-bağlantı eşleşmesi, FNDC5 varyant ayrımı; hipotalamus/iştah/hipokampus/RS-fMRI köprüleri); 1773 kenar/870 düğüm; matris v232**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va296_pet_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
