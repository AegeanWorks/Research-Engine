# TRIAD_EVIDENCE; rule 7 application 560: BBB 106 -> 109 sources; 41706741 apoER2 loss null with region-restricted apoE3 decrease; 39992249 APOE epsilon4 amplifies permeability - VA732 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA732 - BBB kaynakca cesitlendi (406. tur); matris v668

## 1. Denetim ve hedef seçimi
Denetim VA731-kanonik-v656.csv'den sifirdan hesaplandi. BBB 106-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va732.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41706741 (2026, PLoS One)** | ApoER2 KO | Insulin tasimasi **null**. |
| **39681485 (2024, Acupunct Res)** | Elektroakupunktur | Boyama **azaldi**, hipotalamik iltihap **azaldi**. |
| **39992249 (2025, Alzheimers Dement)** | TyG + APOE4 | Geçirgenlik **artti**. |

Sonuç: farklı kaynak **106 → 109**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd34e51b0ffe3w6y2st7NvrHxY) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Bir hipotalamus, bir iltihap koprusu; CVO/CBF koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve insan kohort deneyseldir, oneri degildir; elektroakupunktur deneysel kosul, tedavi onerisi degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA731 | VA732 |
|---|---|---|
| Kenar | 7173 | **7183** (+10) |
| Düğüm | 2175 | **2178** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 39681485 -> hypothalamus/inflammation

## 9. VA44 → VA732 zinciri
VA44-VA731 -> VA732: BBB kaynaga cikarildi; 106-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va732.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
