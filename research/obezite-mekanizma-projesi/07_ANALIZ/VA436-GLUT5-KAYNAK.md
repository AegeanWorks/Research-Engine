# VA436 — GLUT5 kaynakça çeşitlendi (125. tur); matris v372

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-10 alt-ajan raporu yeniden doğrulandı; SGLT1 null'u ve glukoz-sınırlı fayda ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA435-kanonik-v360.csv'den sıfırdan hesaplandı. 51-kaynak katmanında **GLUT5** vardı (son doğrudan VA410, 46→49→51). K13: scratch/k13-va436.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38713062** (2023, Br J Nutr) | Yüksek fruktozlu sıçan, SGLT1 inhibitörü | SGLT1 inhibitörü **etkisiz**; emilim GLUT5 ile. |
| **37738413** (2023, Cancer Res) | Pankreas tümörü + fare | GLUT5/AMPK-mTORC1 ile hayatta kalma. |
| **40575013** (2025, Immunother Adv) | GLUT5 ile donanmış T hücreleri | Fayda yalnızca glukoz **sınırlıyken**. |

Sonuç: farklı kaynak **51 → 54**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7f89e85ffeDRFBvolrDpuRmd) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/SGLT5/bioinformatik/demir emilimi adaylar elendi.

## 4. Kopru ve sınırlar
Üç **fruktoz**, iki **KHK**, bir **AMPK** köprüsü; tümör/hücre kapsamı merkezi iştah iddiası değildir.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (SGLT1 null'u, karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/tümör/hücre).

## 6. Dürüst kısıt
SGLT1 inhibitörü ve T hücre mühendisliği deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA435 | VA436 |
|---|---|---|
| Kenar | 3491 | **3507** (+16) |
| Düğüm | 1287 | **1290** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
269 uygulamanın ardından rule 7, GLUT5'i 'fruktozu emen tek taşıyıcı' anlatısından çıkarıyor: nadir şekerler SGLT1'den bağımsız geçiyor, tümör hücreleri glukoz yokken AMPK ile hayatta kalıyor ve mühendislik hücreleri yalnızca glukoz kıtlığında fayda görüyor.

## 9. VA44 → VA436 zinciri
VA44–VA435 → **VA436: GLUT5 51→54 kaynağa çıkarıldı; 51-kaynak katmanında MRS_BRAIN_FRUCTOZ ve RS_fMRI kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va436_glut5_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
