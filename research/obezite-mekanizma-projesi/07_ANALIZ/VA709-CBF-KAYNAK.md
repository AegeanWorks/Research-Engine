# TRIAD_EVIDENCE; rule 7 application 543: CBF 102 -> 105 sources; 38988142 CBF down with ALFF/ReHo up; 40330592 CSVD not individual components; 41691115 null intervention - VA709 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA709 - CBF kaynakca cesitlendi (399. tur); matris v645

## 1. Denetim ve hedef seçimi
Denetim VA708-kanonik-v633.csv'den sifirdan hesaplandi. CBF 102-kaynak katmanindaydi. K13: scratch/k13-va709.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38988142 (2024, Brain Behav)** | T2D | CBF **azaldi**, ALFF artti. |
| **40330592 (2025, Front Aging Neurosci)** | MetS+CSVD | CSVD **baskin** etken. |
| **41691115 (2026, EJCN)** | Badem | CBF **degismedi**. |

Sonuç: farklı kaynak **102 → 105**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b2e6c3ffeDdi7zj1xlMcOsR) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Tek RS-fMRI koprusu; hipotalamus ve gida-cue koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kesitsel ve crossover kohortlar, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA708 | VA709 |
|---|---|---|
| Kenar | 6911 | **6918** (+7) |
| Düğüm | 2106 | **2109** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 38988142 -> RS_fMRI only

## 9. VA44 → VA709 zinciri
VA44-VA708 -> VA709: CBF kaynaga cikarildi; 102-kaynak katmaninda 8 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va709.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
