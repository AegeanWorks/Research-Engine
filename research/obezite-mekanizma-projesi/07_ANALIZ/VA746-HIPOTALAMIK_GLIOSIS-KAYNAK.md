# TRIAD_EVIDENCE; rule 7 application 572: hipotalamik_gliosis 108 -> 111 sources; 35050175 signaling altered without metabolic phenotype and initial weight artifact - VA746 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA746 - hipotalamik_gliosis kaynakca cesitlendi (418. tur); matris v682

## 1. Denetim ve hedef seçimi
Denetim VA745-kanonik-v670.csv'den sifirdan hesaplandi. hipotalamik_gliosis 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va746.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **27903745 (2017, Diabetes)** | AraC | Leptin duyarligi **ger geldi**. |
| **28542876 (2017, FEBS Lett)** | Lipidli astrosit | Mikroglia **göctü**. |
| **35050175 (2022, Metabolites)** | CTR KO | pSTAT3 ↓, kilo **ayni**. |

Sonuç: farklı kaynak **108 → 111**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32b37a4ffeqLndF7ZEC1E45H) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Uc hipotalamus/mikroglia, bir astrosit/iltihap, bir POMC-AgRP koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve ex vivo deneyseldir, oneri degildir; tam beşli olcum yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA745 | VA746 |
|---|---|---|
| Kenar | 7309 | **7325** (+16) |
| Düğüm | 2217 | **2220** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> hypothalamus/microglia; 28542876 -> astrocyte/inflammation; 35050175 -> POMC-AgRP

## 9. VA44 → VA746 zinciri
VA44-VA745 -> VA746: hipotalamik_gliosis kaynaga cikarildi; 108-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va746.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
