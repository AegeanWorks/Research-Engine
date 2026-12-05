# VA298 — CBF kaynakça çeşitlendi (7. tur); matris v234

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; hipotalamik perfüzyon, CMRglu null'u ve yöntem sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA297-kanonik-v222.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **CBF** (47 kenar) vardı; hedef CBF seçildi (son doğrudan hedef VA282'de 25→28 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va298.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **37442357** (2023, Physiol Behav) | n=54 genç yetişkin, ASL | Tatlı tercihi ile glukoz sonrası **hipotalamik kan akımı** ve 6-12 aylık BMI artışı ilişkili. |
| **24130356** (2013, Diabetes Care) | n=28 Tip 1 diyabet, insulin krossover RCT | Insulin detemir kilo kaybettirdi, iştah bölgelerinde CBF **yükseldi** ama CMRglu **farkı yok**. |
| **32729160** (2020, NMR Biomed) | n=21 obez vs n=21 zayıf, ASL | Global gri madde CBF düşük; tek PLD/SNR sınırı kaydedildi. |

Sonuç: farklı kaynak **28 → 31**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `cerebral blood flow+obesity 2025-2026`, `cerebral perfusion+metabolic syndrome`, `ASL+BMI+no`, `CBF+weight loss+appetite`.
- **24130356** CBF artarken CMRglu'nun değişmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **32729160** tek PLD ve SNR kısıtlarını açıkça kaydetti → `MEASUREMENT_ABSENT` + `PARTIAL_MEASUREMENT`.
- 41895344, 42642765, 42755846, 40886675, 41017546, 40540874 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Hipotalamik CBF:** 37442357 doğrudan hipotalamik ASL ölçtü → `mek:hipotalamus` ve `mek:istah_davranis` köprüleri; uyarıcı glukozdur, fruktoz değil. Ölçümde insan+hipotalamus+CBF+iştah bir arada var, leptin/fruktoz eksik.
- **Perfüzyon≠metabolizma:** 24130356 insülin detemir ile iştah bölgelerinde CBF artarken glukoz metabolizması değişmedi → ayrışma `MEASUREMENT_ABSENT`.
- **Yöntem sınırı:** 32729160 tek PLD ve SNR kısıtlarını bildirdi → düşük CBF bulgusu ölçüm düzeyinde `PARTIAL_MEASUREMENT`.
- **Beşli açık:** fruktoz ve leptIN hiçbir kayıtta CBF ile birlikte ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (CMRglu null'u; yöntem sınırı) |
| Ö3 — beşli açık | **Kısmen tuttu** (hipotalamus+CBF+iştah var; fruktoz/leptIN yok) |
| Ö4 — kortikal/ASL MRI | **Kısmen tuttu** (37442357 istisna: hipotalamus ölçüldü) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan ASL/PET kohort ve RCT'leri; §A.4 korundu. İnsülin detemir/NPH kaynakta deneysel tedavidir, öneri değil. Glukoz uyarıları fruktoz değildir; merkezi fruktoz iddiası aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v234

| Ölçü | VA297 | VA298 |
|---|---|---|
| Kenar | 1787 | **1797** (+10) |
| Düğüm | 873 | **876** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 150132.2 > iştah 86681.1 > hipotalamus 70208.4 > leptIN 42647.2 > inflamasyon 29649.6 > POMC-AgRP 26947.7.

## 8. AIKit iç-işleyiş bulgusu

131 uygulamanın ardından rule 7, CBF için üç katmanı ayırıyor: tatlı tercihiyle eşleşen hipotalamik perfüzyon, iştah bölgelerinde artan CBF'ye karşın sabit glukoz metabolizması ve yöntem kaynaklı ölçüm sınırı. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA298 zinciri

VA44–VA297 → **VA298: CBF 28→31 kaynağa çıkarıldı (hipotalamik ASL→BMI, CMRglu null'u, yöntem sınırı; hipotalamus/iştah köprüleri); 1797 kenar/876 düğüm; matris v234**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va298_cbf_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
