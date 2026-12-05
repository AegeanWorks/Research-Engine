# VA453 — RS_fMRI kaynakça çeşitlendi (142. tur); matris v389

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-13 alt-ajan raporu yeniden doğrulandı; BED null'u ve negatif FC karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA452-kanonik-v377.csv'den sıfırdan hesaplandı. 54-kaynak katmanında **RS_fMRI** kaldı (son doğrudan VA438, 51→54). K13: scratch/k13-va453.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42833098 (2027, Psychiatry Res Neuroimaging)** | Ergen BED rs-fMRI | Grup farkı **yok** (null). |
| **40991106 (2025, Brain Imaging Behav)** | BMI connectome parmakizi | BMI öngördü, dürtüsellikle ilişkili. |
| **40541132 (2025, Clin Nutr)** | Gıda bağımlılığı, obezite | Kortiko-striatal FC **negatif**. |

Sonuç: farklı kaynak **54 → 57**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7d05411ffewYumIM6smjx2JS) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/derleme/görev-paradigma adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **fMRI_food_cue** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (BED null'u, negatif FC), Ö3 TUTTU, Ö4 TUTTU (insan rs-fMRI).

## 6. Dürüst kısıt
Korelasyonel bağlantı nedensellik kurmaz; BMC eşleştirmesi kalan farkları sınırlar. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA452 | VA453 |
|---|---|---|
| Kenar | 3718 | **3728** (+10) |
| Düğüm | 1338 | **1341** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
286 uygulamanın ardından rule 7, RS_fMRI'i 'yeme bozukluğunda bozulmuş bağlantı' anlatısından çıkarıyor: BED'de sağlam bir fark bulunamıyor, BMI parmakizi dürtüsellikle ilişkileniyor ve gıda bağımlılığında bağlantı işareti tersine dönüyor.

## 9. VA44 → VA453 zinciri
VA44–VA452 → **VA453: RS_fMRI 54→57 kaynağa çıkarıldı; 54-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va453_rsfmri_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
