# TRIAD_EVIDENCE; rule 7 application 550: hipotalamik_gliosis 102 -> 105 sources; 35922659 thalamus positive while hypothalamus null in full cohort; sex-specific emergence - VA716 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA716 - hipotalamik_gliosis kaynakca cesitlendi (406. tur); matris v652

## 1. Denetim ve hedef seçimi
Denetim VA715-kanonik-v640.csv'den sifirdan hesaplandi. hipotalamik_gliosis 102-kaynak katmanindaydi. K13: scratch/k13-va716.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33461064 (2021, BBRC)** | Normal yaslanma | A1 astrosit **baskin**. |
| **37860765 (2023, iScience)** | Metformin | STING/NLRP3 **azaldi**. |
| **35922659 (2022, Sci Rep)** | TSPO PET | Talamus +, hipotalamus **null**. |

Sonuç: farklı kaynak **102 → 105**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b229a9ffe48kEhpofBqUZHt) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Hipotalamus, astrosit, mikroglia ve iltihap koprupleri; fruktoz olculmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve PET deneyseldir, oneri degildir; beşli açık korundu. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA715 | VA716 |
|---|---|---|
| Kenar | 6976 | **6991** (+15) |
| Düğüm | 2127 | **2130** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 33461064 -> hypothalamus/astrocyte/microglia/inflammation; 37860765 and 35922659 -> hypothalamus/microglia/inflammation

## 9. VA44 → VA716 zinciri
VA44-VA715 -> VA716: hipotalamik_gliosis kaynaga cikarildi; 102-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va716.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
