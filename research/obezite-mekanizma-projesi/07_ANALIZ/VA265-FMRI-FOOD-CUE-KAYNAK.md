# VA265 — Food-cue fMRI kaynakça çeşitlendi (4. tur); matris v201

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dinamik iştah durumu, açık null ve PET eş-ölçüm köprüsü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA264-kanonik-v189.csv dosyasından sıfırdan hesaplandı. 22 kaynaklı mek grubunda **fMRI_food_cue** (28 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA256). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va265.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40806034** (2025, Nutrients) | İnsan n=58 | Gıda-cue videosu sırasında HMM ile tanımlanan varsayılan-mod/frontoparietal sinir durumları anlık iştahı izledi; BMI ve yeme isteğiyle ilişkili, 6 aylık BMI yörüngesini öngördü. |
| **34687826** (2022, Appetite) | İnsan n=40 kadın | Kontrolsuz yeme düzeyi, yemek tüketimi ve etkileşiminin **food-cue reaktivitesine etkisi yok**; go/no-go performansı da etkilenmedi. |
| **40877587** (2025, Commun Med) | İnsan n=49 PET+fMRI | Obezitede striatal D2/3R bağlanması değişti ve food-cue salientliğiyle ilişkili; striatum BOLD yanıtı ventral striatum D2/3R ile korele; cerrahi yanıt verenler kontrole yaklaştı. |

Sonuç: farklı kaynak **22 → 25**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `uncontrolled eating+no effects+food cue`, `dynamic vs static+not significant`, `food cue video+appetite+fMRI`, `bariatric surgery+fMRI+PET+striatum`.
- `uncontrolled eating+no effects` havuzunda **34687826** çıktı: cue reaktivitesinde etki yok → `MEASUREMENT_ABSENT`.
- `dynamic vs static` havuzunda 42949946 (pilot) görüldü; Ödül bölgelerinde etki anlamsız, aynı null kategorisi, tekrar üretilmedi.
- 40101866, 41495379 ve 40770924 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **İştah köprüsü:** 40806034 anlık iştah derecelendirmesi ölçtü → `mek:istah_davranis` düğümüne `EVIDENCE_LINK`; 6 aylık izlem `TEMPORAL_CONTEXT`.
- **PET köprüsü:** 40877587 aynı kişilerde PET ve fMRI ölçtü → `mek:PET_beyin_metabolizma` düğümüne gerçek eş-ölçüm `EVIDENCE_LINK`.
- **Null:** 34687826 kontrolsuz yemenin cue reaktivitesini değiştirmediğini gösterdi → 'obezite cue'ye daha güçlü yanıt verir' genellemesi bu örneklemde desteklenmiyor.
- **Beşli açık:** üçü de insan ama hipotalamus, fruktoz ve leptin bir arada ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (34687826 cue null; 42949946 ödül bölgesi null) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — kortikal kompartman | **Tuttu** (fMRI korteks/striatum; hipotalamus ölçülmedi) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

İnsan fMRI çalışmaları; video paradigması doğal ama kontrol sınırlı. §A.4 korundu; bariatrik cerrahi kaynakta uygulandı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v201

| Ölçü | VA264 | VA265 |
|---|---|---|
| Kenar | 1457 | **1464** (+7) |
| Düğüm | 774 | **777** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 130742.1 > iştah 64504.2 > hipotalamus 54489.7 > leptin 36122.2 > POMC-AgRP 23794.5 > inflamasyon 20927.5.

## 8. AIKit iç-işleyiş bulgusu

98 uygulamanın ardından rule 7, food-cue fMRI'ı tek bir 'ödül yanıtı' ölçüsü olmaktan çıkarıyor: dinamik sinir durumları iştahı öngörüyor, bazı örneklemlerde cue reaktivitesi hiç değişmiyor ve PET eş-ölçümü reseptör düzeyini bağlıyor. Aynı düğüm üç farklı güvenilirlik düzeyi taşıyor.

## 9. VA44 → VA265 zinciri

VA44–VA264 → **VA265: food-cue fMRI 22→25 kaynağa çıkarıldı (dinamik iştah durumları/6 ay, kontrolsuz yeme null'u, PET-fMRI striatal köprü); 1464 kenar/777 düğüm; matris v201**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va265_fmri_food_cue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
