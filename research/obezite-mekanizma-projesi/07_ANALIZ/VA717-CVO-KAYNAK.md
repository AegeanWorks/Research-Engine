# TRIAD_EVIDENCE; rule 7 application 551: CVO 103 -> 106 sources; 40222363 V1a route negative and PVN-dependent; 39764696 AP non-portal and no prior portal-bed evidence - VA717 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA717 - CVO kaynakca cesitlendi (399. tur); matris v653

## 1. Denetim ve hedef seçimi
Denetim VA716-kanonik-v641.csv'den sifirdan hesaplandi. CVO 103-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va717.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40222363 (2025, Neuroendocrinology)** | SFO optogenetics | V1a **olumsuz**, PVN gerekli. |
| **40983715 (2025, Nat Neurosci)** | Septal GABA | Aşiri **su içimi**. |
| **39764696 (2025, J Neuroendocrinol)** | Kapiller | AP **portal degil**, BBB pencere. |

Sonuç: farklı kaynak **103 → 106**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd397e66dffe0FUfTBe86kTmju) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki hipotalamus, bir içme/iştah, bir BBB koprusu; susuzluk/GLP-1 dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan optogenetik ve anatomik deneyseldir, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA716 | VA717 |
|---|---|---|
| Kenar | 6991 | **7003** (+12) |
| Düğüm | 2130 | **2133** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 40222363/39764696 -> hypothalamus; 40983715 -> drinking behaviour; 39764696 -> BBB

## 9. VA44 → VA717 zinciri
VA44-VA716 -> VA717: CVO kaynaga cikarildi; 103-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va717.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
