# TRIAD_EVIDENCE; rule 7 application 544: GLUT5 102 -> 105 sources; 27258609 uricosuric urate lowering without GLUT5 change; 30565998 renal flux not attributable to GLUT5 - VA710 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA710 - GLUT5 kaynakca cesitlendi (400. tur); matris v646

## 1. Denetim ve hedef seçimi
Denetim VA709-kanonik-v634.csv'den sifirdan hesaplandi. GLUT5 102-kaynak katmanindaydi. K13: scratch/k13-va710.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **1634504 (1992, JBC)** | Insan GLUT5 | Fruktoz-seçici **tasima**. |
| **27258609 (2016, Pharmacol Rep)** | Allopurinol | GLUT5 **azaldi**, benzbromaron etkisiz. |
| **30565998 (2019, AJP Renal)** | Böbrek | GLUT5 **sorumlu degil**. |

Sonuç: farklı kaynak **102 → 105**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b2d034ffeixrPBauwl4FhlP) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Fruktoz ve ürik asit koprupleri; DNL/KHK koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Doku ve hayvan deneyseldir, oneri degildir; hipotalamus ve iştah olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA709 | VA710 |
|---|---|---|
| Kenar | 6918 | **6927** (+9) |
| Düğüm | 2109 | **2112** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> fructose; 27258609 -> uric acid

## 9. VA44 → VA710 zinciri
VA44-VA709 -> VA710: GLUT5 kaynaga cikarildi; 102-kaynak katmaninda 7 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va710.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
