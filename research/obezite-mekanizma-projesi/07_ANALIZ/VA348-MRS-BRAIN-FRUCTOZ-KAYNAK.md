# VA348 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (37. tur); matris v284

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; bölgesel sinyal ayrımı, akış farkı ve odak null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA347-kanonik-v272.csv dosyasından sıfırdan hesaplandı. 36-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (62 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va348.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39705365** (2024, Sci Adv) | HP MR + fare izotop izleme | Beyaz maddede laktat↑, derin gri maddede redoks↑; TCA girişi/glutamat akışı bölgeye özgü. |
| **42201469** (2026, Magma) | 9.4T sıçan döteryum MRSI | Striatum platosu/akışı hipokampustan yüksek; piruvat dilüsyonu **aynı**. |
| **41020176** (2025, Brain Commun) | HP ¹³C-piruvat MRSI, epilepsi | Epileptik dokuda yüksek laktat haritalandı; klinik öncesi. |

Sonuç: farklı kaynak **36 → 39**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `MRS+brain+fructose+metabolites`, `MRS+13C fructose+brain+human`, `fructose+brain+spectroscopy+not+liver`; döteryum/HP aramaları.
- **39705365** beyaz ve gri maddede farklı yönlü sinyal verdi → karşı-yön.
- **42201469** bölgesel akış farkına karşın piruvat dilüsyonunda fark olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **41020176** laktatın odaklaşmış alanlarda arttığını gösterdi → karşı-yön.
- 41762352, 41863390, 42712815, 42071250, 40820229, 42216701, 42978998, 40273422, 41712132 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Bölgesellik:** 39705365 aynı taramada zıt bölgesel metabolik programlar gösterdi → `TEMPORAL_CONTEXT` (dinamik alım).
- **Akış modeli:** 42201469 striatum/hipokampus farkını nicel akış olarak verdi → `MEASUREMENT_ABSENT` (Kdil null'u).
- **Epilepsi:** 41020176 HP-MRSI'nin odak haritalama potansiyelini gösterdi → `PARTIAL_MEASUREMENT` (klinik öncesi).
- **Beşli açık:** fare/sıçan MRS; sinyal glukoz/laktat, fruktoz doğrudan ölçülmedi (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu; bir 503 yeniden denendi) |
| Ö2 — null/karşı-yön | **Tuttu** (zıt bölgesel sinyal; Kdil null'u; odak laktat) |
| Ö3 — beşli açık | **Tuttu** (fruktoz doğrudan ölçülmedi) |
| Ö4 — beyin spektroskopi | **Tuttu** (HP MR ve döteryum MRSI) |
| En çok yanlış çıkmasını beklediğim Ö1 | **Kısmen yanlış** — dar literatüre karşın üç birincil bulundu |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 9'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/sıçan MRS çalışmaları; §A.4 korundu. Hiperkutupsallaştırma ve izotop infüzyonu deneysel yöntemlerdir, öneri değil; bu kayıtlar fruktoz ölçmez, glukoz/laktat akışını ölçer. Ledger'a yazılmadı.

## 7. Graf ve matris v284

| Ölçü | VA347 | VA348 |
|---|---|---|
| Kenar | 2355 | **2366** (+11) |
| Düğüm | 1023 | **1026** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 195835.7 > iştah 121845.8 > hipotalamus 93880.5 > leptin 50003.9 > inflamasyon 45414.4 > CBF 33711.0.

## 8. AIKit iç-işleyiş bulgusu

181 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u tek bir 'beyin şekeri sinyali' anlatısından çıkarıyor: beyaz madde laktatı ile derin gri redoks kapasitesi ayrışıyor, bölgesel oksidatif akış değişirken piruvat dilüsyonu sabit kalıyor ve laktat epileptik odakları haritalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA348 zinciri

VA44–VA347 → **VA348: MRS_BRAIN_FRUCTOZ 36→39 kaynağa çıkarıldı (bölgesel sinyal/akış ayrımı, Kdil null'u, odak laktat); 2366 kenar/1026 düğüm; matris v284**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va348_mrs_beyin_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
