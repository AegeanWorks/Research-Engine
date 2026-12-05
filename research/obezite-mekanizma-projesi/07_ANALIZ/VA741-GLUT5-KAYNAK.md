# TRIAD_EVIDENCE; rule 7 application 567: GLUT5 108 -> 111 sources; 41910623 GLUT5 downregulation opposite the obesity-promoting frame - VA741 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA741 - GLUT5 kaynakca cesitlendi (413. tur); matris v677

## 1. Denetim ve hedef seçimi
Denetim VA740-kanonik-v665.csv'den sifirdan hesaplandi. GLUT5 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va741.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39198571 (2024, Nat Ecol Evol)** | Meyve yarasasi | GLUT5 **artti**. |
| **41910623 (2026, J Comp Physiol B)** | Çıplak köstebek | GLUT5 **azaldi**. |
| **37242220 (2023, Nutrients)** | Ikiz | Yağ dokusu SLC2A5 **artti**. |

Sonuç: farklı kaynak **108 → 111**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32c2c75ffeQFz0LyCFT2dO9p) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Fruktoz ve DNL koprupleri; KHK/ürik asit koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve insan doku deneyseldir, oneri degildir; tasima akisi olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA740 | VA741 |
|---|---|---|
| Kenar | 7268 | **7277** (+9) |
| Düğüm | 2202 | **2205** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> fructose; 37242220 -> DNL

## 9. VA44 → VA741 zinciri
VA44-VA740 -> VA741: GLUT5 kaynaga cikarildi; 108-kaynak katmaninda 7 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va741.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
