# VA405 — fMRI_food_cue kaynakça çeşitlendi (92. tur); matris v339

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-4 raporları geliş sırasıyla işlendi; iki null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA402-kanonik-v327.csv'den sıfırdan hesaplandı. 45-kaynak katmanında **fMRI_food_cue** vardı (son doğrudan VA388, 42→45). K13: scratch/k13-va405.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35715625** (2022, Int J Obes, RCT) | 60 kişi, intranazal insulin | Açlık **azaldı** AMA düşük kalorili ipuçlarına istek **arttı**. |
| **39088267** (2024, JCI Insight) | 42 bariatrik hasta, FTO AT | AT taşıyıcıları daha az kilo kaybetti, ipucu BOLD'u yüksek; ghrelin ile negatif. |
| **40071542** (2025, Hum Brain Mapp) | 51 kişi, cihazlı aktivite | Aktivite/sedanter zaman hipokampus/striatum yanıtlarıyla ilişkili. |

Sonuç: farklı kaynak **45 → 48**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8442506ffe3yISW9w0Ma6eo1) EPMC core taraması; üç PMID yeniden doğrulandı. VEP/EEG, resting-state ve ilgisiz adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah** köprüsü, bir **hipokampus** köprüsü; leptin/fruktoz ölçülmedi (MEASUREMENT_ABSENT), beşli açık (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (açlık/istek ayrışması, ghrelin ilişkisi), Ö3 TUTTU, Ö4 TUTTU (insan fMRI).

## 6. Dürüst kısıt
İntranazal insulin deneyseldir, öneri değil; korelasyonlar nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v339
| Ölçü | VA402 | VA405 |
|---|---|---|
| Kenar | 3049 | **3062** (+13) |
| Düğüm | 1188 | **1191** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
236 uygulamanın ardından rule 7, gıda ipucu fMRI'yi 'obezitede reward yanıtı yüksek' anlatısından çıkarıyor: insulin açlığı azaltırken isteği artırıyor, FTO risk taşıyıcıları cerrahi sonrası daha yüksek ipucu aktivasyonu gösteriyor ve hareket/sedanter zaman farklı bölgeleri yönlendiriyor.

## 9. VA44 → VA405 zinciri
VA44–VA402 → **VA405: fMRI_food_cue 45→48 kaynağa çıkarıldı; 3062 kenar/1191 düğüm; matris v339**; 45-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va405_fmri_food_cue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
