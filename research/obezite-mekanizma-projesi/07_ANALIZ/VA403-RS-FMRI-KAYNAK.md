# VA403 — RS_fMRI kaynakça çeşitlendi (94. tur); matris v341

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-4 raporu yeniden doğrulandı; iki karşı-yön ve bir null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA402-kanonik-v327.csv'den sıfırdan hesaplandı. 45-kaynak katmanında **RS_fMRI** vardı (son doğrudan VA386, 42→45). K13: scratch/k13-va403.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40840855** (2025, Brain Res) | 23 obez + 36 kontrol | Palidal entropi azaldı; FC parietal'e **azalıp** sağ paliduma **arttı**. |
| **42436276** (2026, Neuropsychopharmacology) | İntranazal insulin, ergen | Depresyonda ΔrsFC **köreldi**. |
| **41443113** (2026, J Psychosom Res) | 37 kişi, mobil müdahale | Kilo düştü, insula FC **arttı**, bingering azaldı. |

Sonuç: farklı kaynak **45 → 48**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd844b50dffeZ7XB2S2a6HnNlo) EPMC core taraması; üç PMID yeniden doğrulandı. Sinyal-gücü/protokol/prediktif çalışmalar elendi.

## 4. Kopru ve sınırlar
İki **iştah**, bir beyin-metabolizma görüntüleme köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (FC çift-yönü, körelen insulin yanıtı), Ö3 TUTTU, Ö4 TUTTU (insan rs-fMRI).

## 6. Dürüst kısıt
İntranazal insulin ve mobil müdahale deneyseldir, öneri değil; aracılık analizi nedensel değil. Ledger'a yazılmadı.

## 7. Graf ve matris v341
| Ölçü | VA404 | VA403 |
|---|---|---|
| Kenar | 3079 | **3089** (+10) |
| Düğüm | 1194 | **1197** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
238 uygulamanın ardından rule 7, RS_fMRI'yi 'obezite=her yerde düşük bağlantı' anlatısından çıkarıyor: palidal entropi düşerken FC bazı hedeflere artıyor, depresyonda insulin yanıtı köreliyor ve kilo kaybıyla insula bağlantısı yükseliyor.

## 9. VA44 → VA403 zinciri
VA44–VA404 → **VA403: RS_fMRI 45→48 kaynağa çıkarıldı; 3089 kenar/1197 düğüm; matris v341**; 45-kaynak katmanında yalnızca tanycit kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va403_rs_fmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
