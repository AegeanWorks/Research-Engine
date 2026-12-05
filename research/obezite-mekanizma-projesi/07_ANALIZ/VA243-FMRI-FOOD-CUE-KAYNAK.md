# VA243 — fMRI food-cue kaynakça çeşitlendi (3. tur); matris v179

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; üç insan çalışması, ikisi dış düğümlere köprü, biri aktivasyon düzeyinde null sonuç.

## 1. Denetim ve hedef seçimi

Denetim VA242-kanonik-v167.csv dosyasından sıfırdan hesaplandı. 19 kaynaklı en düşük mek grubunda **fMRI_food_cue** (22 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA216; mevcut katman REVIEW_LINK ağırlıklı). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va243.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **34245869** (2021, NeuroImage) | İnsan n=109, 3 Avrupa merkezi | Açlıkta ghrelin oksipital food-cue yanıtıyla, leptın medial PFC yüksek-kalorili cue yanıtıyla ilişkili; **tok durumda ilişki yok**, öğün sonrası ghrelin değişimiyle de yok; etkiler mütevazı. |
| **33868172** (2021, Front Endocrinol) | İnsan n=72 | Obezite × eklenmiş şeker etkileşimi post-glukoz GLP-1'i azalttı; düşük GLP-1, düşük-kalorili cue'lara yüksek striatal yanıtla ilişkili; bu yanıt, açık büfede yenen şekerle negatif ilişkili. |
| **40101866** (2025, NeuroImage) | İnsan çocuk n=53 | Düşük insülin duyarlılığı insula–kaudat bağlantısını artırdı, posterior insula–orta temporal bağlantısını azalttı; cinsiyet farkları prandiyal duruma bağlı; **ortalama food-cue beyin yanıtında fark yok**. |

Sonuç: farklı kaynak **19 → 22**; 8 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `no differences`, `not associated`, `null`, `mixed` (food cue + fMRI ile).
- `no differences` havuzunda **40101866** çıktı: bağlantı farkı var ama ortalama yanıt yok → aynı kaynaktan `EVIDENCE_LINK` + `MEASUREMENT_ABSENT`.
- `mixed` havuzunda **40730315** (50 çalışmalık sistematik derleme + meta-analiz) 'karışık sonuçlar' diyor; bu derleme kayıt olarak incelendi, ayrı REVIEW_LINK üretilmedi çünkü seçilen üç birincil zaten aynı sınırı taşıyor.
- `not associated` havuzunda 34687826 (kontrolsüz yeme ile cue reaktivitesi sınırlı ilişki) çıktı; seçilmedi.

## 4. Kopru ve sınırlar

- **Leptin köprüsü:** 34245869 leptını doğrudan ölçtü ve medial PFC cue yanıtıyla ilişkilendirdi → `mek:leptin` düğümüne `EVIDENCE_LINK`. Açlık/tok ayrımı korundu (`PARTIAL_MEASUREMENT`); 'leptin cue yanıtını azaltır' genellemesi yapılmadı.
- **İştah köprüsü:** 33868172 açık büfede yeme ölçtü → `mek:istah_davranis` düğümüne `EVIDENCE_LINK`. Maruziyet 75 g glukoz + alışılmış eklenmiş şeker; izole fruktoz değil (K12g), bu yüzden ayrıca `PARTIAL_MEASUREMENT`.
- **Aktivasyon vs bağlantı:** 40101866 bağlantıda fark bulup aktivasyonda fark bulmadı. 'İnsülin direnci food-cue yanıtını artırır' cümlesi artık hangi ölçüm düzeyinde sorulduğuna bağlı.
- **Beşli açık:** insan + hipotalamus + fruktoz + food-cue fMRI + iştah/leptin hiçbir kayıtta bir arada değil; üç çalışma da insan ama hipotalamus ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (40101866 aktivasyon null; 34245869 tok durumunda ilişki yok) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — fruktoz-a özgü olmayan adaylar | **Tuttu** (eklenmiş şeker/glukoz; K12g sınırlandırması) |
| En çok yanlış çıkması beklenen Ö1 | Tuttu; yeni birinciller bulundu |
| Taban-oran (%30) | 7 adayın 7'si EPMC'de doğrulandı; 3'ü seçildi → temkinli tahmin |

## 6. Dürüst kısıt

Üçü de insan ama hiçbiri hipotalamik ölçüm veya fruktoz maruziyeti içermiyor. §A.4 korundu; açık büfeye bağlı yeme ölçümü veri, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v179

| Ölçü | VA242 | VA243 |
|---|---|---|
| Kenar | 1293 | **1301** (+8) |
| Düğüm | 708 | **711** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 115051.0 > iştah 52758.7 > hipotalamus 43569.9 > leptin 31674.4 > POMC-AgRP 20651.0 > inflamasyon 19262.2.

## 8. AIKit iç-işleyiş bulgusu

77 uygulamanın ardından rule 7, aynı ölçümün iki farklı düzeyini (ortalama aktivasyon ve işlevsel bağlantı) ayrı kenar tipleriyle tutuyor. Bir çalışma hem 'fark var' hem 'fark yok' diyebiliyor; bunlar çelişki değil, farklı sorulara verilmiş farklı yanıtlar.

## 9. VA44 → VA243 zinciri

VA44–VA242 → **VA243: fMRI food-cue 19→22 kaynağa çıkarıldı (ghrelin/leptin açlıkta ilişkili tokta değil, eklenmiş şeker×obezite GLP-1 ve büfede yeme, insülin duyarlılığı bağlantıyı değiştirip aktivasyonu değiştirmiyor); 1301 kenar/711 düğüm; matris v179**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va243_fmri_food_cue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
