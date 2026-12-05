# TRIAD_EVIDENCE; rule 7 application 569: RS_fMRI 108 -> 111 sources; 28944718 opposite hunger connectivity directions; 26145769 resting versus task differences - VA743 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA743 - RS_fMRI kaynakca cesitlendi (415. tur); matris v679

## 1. Denetim ve hedef seçimi
Denetim VA742-kanonik-v667.csv'den sifirdan hesaplandi. RS_fMRI 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va743.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28855582 (2017, Sci Rep)** | Hipotalamik tohum | Baglanti **degesti**, kilo **onardi**. |
| **28944718 (2017, J Psychopharmacol)** | Aclik | Yon **tersine dondu**. |
| **26145769 (2015, Psychiatry Res)** | Merkeziyet | Restte **azaldi**. |

Sonuç: farklı kaynak **108 → 111**; 6 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32bf922ffeJBDq2N9HcwnnXN) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Bir hipotalamus, bir iştah koprusu; CBF/gida-cue koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kesitsel kohortlar, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA742 | VA743 |
|---|---|---|
| Kenar | 7285 | **7291** (+6) |
| Düğüm | 2208 | **2211** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 28855582 -> hypothalamus; 28944718 -> appetite

## 9. VA44 → VA743 zinciri
VA44-VA742 -> VA743: RS_fMRI kaynaga cikarildi; 108-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va743.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
