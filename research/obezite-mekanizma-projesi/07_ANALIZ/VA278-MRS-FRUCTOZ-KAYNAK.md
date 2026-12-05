# VA278 — Beyin MRS/fruktoz kaynakça çeşitlendi (3. tur); matris v214

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; spektroskopik kanıt, yöntem siniri ve iştah ölçümü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA277-kanonik-v202.csv dosyasından sıfırdan hesaplandı. 24-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (30 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA264). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va278.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **29868598** (2018, Front Nutr) | Sıçan, %20 fruktoz, ¹³C-NMR beyin ekstraktı | Fruktoz beyin metabolizmasında **en büyük değişimi** yarattı; oksidatif metabolizm glikolize kaydı, laktat etkilendi. |
| **42480881** (2026, NeuroImage) | İnsan dinamik DMI/MRSI n=6 + beyin tümörü | Düşük SNR voxel bazlı metabolit nicemlemesini **kararsız** kıldı; self-supervised denoising LCModel uyumunu iyileştirdi (glukoz DMI). |
| **41085037** (2026, Int J Eat Disord) | İnsan AN n=16 vs kontrol n=16, düzenlenmiş MRS | dACC myo-inositol AN'de düştü ve yüksek enerji yoğunluklu yemeklere yönelik **yeme anksiyetesini** negatif öngördü. |

Sonuç: farklı kaynak **24 → 27**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `MR+brain fructose 2023-2026`, `1H-MRS+fructose+brain`, `MRS+fructose+hypothalamus`, `fructose+brain+MR spectroscopy+obesity`, `proton MRS+fructose`, `13C-MRS+brain+glucose`, `fructose+brain metabolism+spectroscopy`, `deuterium metabolic imaging+brain`.
- `beyin fruktoz` aramaları **0 hit** verdi; doğrudan MRS+fruktoz literatürü son derece seyrek.
- **42480881** SNR/güvenilirlik sınırını gösterdi → `MEASUREMENT_ABSENT`; zaten grafikteki **41873554** (HOD sinyali 'cautionary tale') aynı uyarıyı destekliyor.
- 42123692, 42429375, 43043510, 40297675, 40089786, 41205649, 41843684 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Spektroskopik kanıt:** 29868598 doğrudan ¹³C-NMR ile fruktozun beyin metabolizmasını değiştirdiğini gösterdi → `mek:fruktoz` köprüsü; ama ex-vivo ekstrakt, in-vivo MRS değil (`PARTIAL_MEASUREMENT`).
- **Yöntem siniri:** 42480881 dinamik MRSI'nin düşük SNR'de kararsızlığını kaydetti → bu düğümden çıkarılacak sonlanımlar ölçüm düzeyinde ayrı kenar tipiyle tutuluyor.
- **İştah köprüsü:** 41085037 gerçek yeme-anksiyetesi davranışını ölçtü → `mek:istah_davranis` köprüsü; myo-inositol fruktoz değil, şeker öncüsü (`PARTIAL_MEASUREMENT`).
- **Beşli açık:** hiçbir kayıtta MRS ile hipotalamik fruktoz + iştah/leptin bir arada ölçülmedi (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/yöntem sınırı | **Tuttu** (42480881 SNR kararsızlığı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — hayvan/kortikal MRS | **Kısmen tuttu** (29868598 hayvan, 41085037 insan dACC; hipotalamus ölçülmedi) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 7'si zaten grafikte |

## 6. Dürüst kısıt

Hayvan ex-vivo NMR, insan MRS yöntem çalışması ve klinik iştah MRS; §A.4 korundu. 29868598 in-vivo MRS değil, doku ekstraktı NMR'ı. 42480881 glukoz DMI ölçtü, fruktoz değil; yöntem sınırı olarak kullanıldı. Ledger'a yazılmadı.

## 7. Graf ve matris v214

| Ölçü | VA277 | VA278 |
|---|---|---|
| Kenar | 1572 | **1581** (+9) |
| Düğüm | 813 | **816** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 139539.4 > iştah 73258.2 > hipotalamus 59250.9 > leptin 38331.2 > POMC-AgRP 25221.0 > inflamasyon 23893.5.

## 8. AIKit iç-işleyiş bulgusu

111 uygulamanın ardından rule 7, beyin MRS/fruktoz için üç katmanı ayırıyor: direkt spektroskopik metabolik kayma, ölçüm aracının SNR kararsızlığı ve insan yeme-iştah ölçümü. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor; hipotalamik fruktoz boşluğu korunuyor.

## 9. VA44 → VA278 zinciri

VA44–VA277 → **VA278: MRS_BRAIN_FRUCTOZ 24→27 kaynağa çıkarıldı (¹³C-NMR metabolik kayma, DMI SNR sınırı, dACC myo-inositol/iştah köprüsü); 1581 kenar/816 düğüm; matris v214**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va278_mrs_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
