# TRIAD_EVIDENCE; rule 7 application 562: fMRI_food_cue 106 -> 109 sources; 18927395 blunted striatal response; 22776461 accumbens independent of hunger - VA734 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA734 - fMRI_food_cue kaynakca cesitlendi (408. tur); matris v670

## 1. Denetim ve hedef seçimi
Denetim VA733-kanonik-v658.csv'den sifirdan hesaplandi. fMRI_food_cue 106-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va734.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23069840 (2013, Diabetes Care)** | Obezite | Insülin ile **iliskili** aktivasyon. |
| **18927395 (2008, Science)** | TaqIA | Striatum **baskilandi**. |
| **22776461 (2012, NeuroImage)** | NAc | Açlikla **iliskisiz**. |

Sonuç: farklı kaynak **106 → 109**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd34e1958ffeu9eVyi8qqm5mbP) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Uc iştah koprusu; leptin/RS-fMRI/CBF koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kesitsel gorev fMRI, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA733 | VA734 |
|---|---|---|
| Kenar | 7192 | **7199** (+7) |
| Düğüm | 2181 | **2184** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> appetite

## 9. VA44 → VA734 zinciri
VA44-VA733 -> VA734: fMRI_food_cue kaynaga cikarildi; 106-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va734.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
