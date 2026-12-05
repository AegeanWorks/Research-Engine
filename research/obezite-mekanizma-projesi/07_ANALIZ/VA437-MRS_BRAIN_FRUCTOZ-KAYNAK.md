# VA437 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (126. tur); matris v373

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-11 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA436-kanonik-v361.csv'den sıfırdan hesaplandı. 51-kaynak katmanında **MRS_BRAIN_FRUCTOZ** vardı (son doğrudan VA418, 48→51). K13: scratch/k13-va437.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42128812 (2026, JCEM)** | T1D, tekrarlayan hipoglisemi MRS | Glukoz taşınması **değişmedi** (null). |
| **41054910 (2025, Eur J Neurosci)** | βHB ester + oksipital MRS | Glutamat ve uyarılabilirlik arttı. |
| **42720751 (2026, Diabetologia)** | Diyabetik nöropati, talamik MRS | Pi:ATP düştü, ağrı ile ilişkili. |

Sonuç: farklı kaynak **51 → 54**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7ea1f7bffe8zDEhIbxvvLj40) EPMC core taraması; üç PMID yeniden doğrulandı. Karaciğer/ex-vivo/derleme adaylar elendi.

## 4. Kopru ve sınırlar
İki **PET_beyin_metabolizma** ve bir **fruktoz/hipotalamus** köprüsü; hiçbir kayıt beyin fruktozu ölçmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (taşıma null'u), Ö3 TUTTU (fruktoz yok), Ö4 TUTTU (insan beyni).

## 6. Dürüst kısıt
Hipoglisemi klamp/keton ester deneyseldir, öneri değil; laktat/glutamat sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA436 | VA437 |
|---|---|---|
| Kenar | 3507 | **3517** (+10) |
| Düğüm | 1290 | **1293** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
270 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütüyor ama fruktoz iddiasını genişletmiyor: tekrarlayan hipoglisemi taşımayı artırmıyor, keton glutamayı değiştiriyor ve diyabetik ağrı talamik enerjiyi yansıtıyor.

## 9. VA44 → VA437 zinciri
VA44–VA436 → **VA437: MRS_BRAIN_FRUCTOZ 51→54 kaynağa çıkarıldı; 51-kaynak katmanında RS_fMRI kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va437_mrs_brain_fruktoz_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
