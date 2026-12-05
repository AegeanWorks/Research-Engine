# TRIAD_EVIDENCE; rule 7 application 561: MRS_BRAIN_FRUCTOZ 105 -> 108 sources; 9011324 no specific resonance and no MS subtype split; 8733731 k5 negligible and reverse flux unchanged - VA727 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA727 - MRS_BRAIN_FRUCTOZ kaynakca cesitlendi (407. tur); matris v663

## 1. Denetim ve hedef seçimi
Denetim VA726-kanonik-v651.csv'den sifirdan hesaplandi. MRS_BRAIN_FRUCTOZ 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va727.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **9011324 (1996, CR Acad Sci III)** | CSF MRS | Fruktoz **artti**, tip ayrimi yok. |
| **8733731 (1996, Neuroreport)** | 19F NMR | k5 **ihmal edilebilir**. |
| **3110372 (1987, J Neurochem)** | 3-FDG | Florlu fruktoz **piki**. |

Sonuç: farklı kaynak **105 → 108**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36bd48fffeuh1QDJVGDrs7Gt) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Tek fruktoz koprusu; hipotalamus, CBF ve BBB koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
CSF ve radyoaktiv analog deneyseldir, oneri degildir; dogal fruktoz piki 3110372'te analogdur. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA726 | VA727 |
|---|---|---|
| Kenar | 7114 | **7124** (+10) |
| Düğüm | 2160 | **2163** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> fructose only

## 9. VA44 → VA727 zinciri
VA44-VA726 -> VA727: MRS_BRAIN_FRUCTOZ kaynaga cikarildi; 105-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va727.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
