# TRIAD_EVIDENCE; rule 7 application 560: KHK 105 -> 108 sources; 36515213 liver fat improved while HbA1c null; 33840666 fructolysis repressed while glycolysis unchanged - VA726 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA726 - KHK kaynakca cesitlendi (406. tur); matris v662

## 1. Denetim ve hedef seçimi
Denetim VA725-kanonik-v650.csv'den sifirdan hesaplandi. KHK 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va726.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34302121 (2021, Int J Obes)** | IL-4Rα KO | KHK **azaldi**. |
| **36515213 (2023, Diabetes Obes Metab)** | PF-06835919 | Yağ **iyilesti**, HbA1c null. |
| **33840666 (2021, J Oleo Sci)** | Miyo-inozitol | KHK **baskilandi**, glikoliz ayni. |

Sonuç: farklı kaynak **107 → 110**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36bf8f5ffeOdPUWw816saeWS) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Fruktoz ve DNL koprupleri; glukoz dugumu kullanilmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Ilac ve hayvan deneyseldir, oneri degildir; kilo sonucu 36515213'te yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA725 | VA726 |
|---|---|---|
| Kenar | 7101 | **7114** (+13) |
| Düğüm | 2157 | **2160** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 34302121/33840666 -> fructose/DNL; 36515213 absence branches

## 9. VA44 → VA726 zinciri
VA44-VA725 -> VA726: KHK kaynaga cikarildi; 105-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va726.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
