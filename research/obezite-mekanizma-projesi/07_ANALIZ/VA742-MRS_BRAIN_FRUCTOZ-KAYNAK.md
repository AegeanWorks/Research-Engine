# TRIAD_EVIDENCE; rule 7 application 568: MRS_BRAIN_FRUCTOZ 108 -> 111 sources; 3108615 pharmacologic suppression of the polyol peak; 1903044 aging increase - VA742 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA742 - MRS_BRAIN_FRUCTOZ kaynakca cesitlendi (414. tur); matris v678

## 1. Denetim ve hedef seçimi
Denetim VA741-kanonik-v666.csv'den sifirdan hesaplandi. MRS_BRAIN_FRUCTOZ 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va742.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37693649 (2023, Front Aging Neurosci)** | CSF NMR | Fruktoz **ayirici**. |
| **1903044 (1991, NMR Biomed)** | Yasli sican | Sorbitol indeksi **yükseldi**. |
| **3108615 (1987, Magn Reson Med)** | Sorbinil | Tepe **baskilandi**. |

Sonuç: farklı kaynak **108 → 111**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32c15a0ffesR5BdqBubuBcsr) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Tek fruktoz koprusu; hipotalamus/CBF/BBB koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
CSF ve 19F analog deneyseldir, oneri degildir; dogal fruktoz piki dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA741 | VA742 |
|---|---|---|
| Kenar | 7277 | **7285** (+8) |
| Düğüm | 2205 | **2208** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> fructose only

## 9. VA44 → VA742 zinciri
VA44-VA741 -> VA742: MRS_BRAIN_FRUCTOZ kaynaga cikarildi; 108-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va742.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
