# TRIAD_EVIDENCE; rule 7 application 561: FGF21 106 -> 109 sources; 42335894 ketogenic arm worsens while methionine diet improves; 41605998 KMR up versus CMR down Fgf21 - VA733 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA733 - FGF21 kaynakca cesitlendi (407. tur); matris v669

## 1. Denetim ve hedef seçimi
Denetim VA732-kanonik-v657.csv'den sifirdan hesaplandi. FGF21 106-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va733.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42335894 (2026, Cell Metab)** | Metiyonin | Ketojenik **kotu**, FGF21 gerekli. |
| **41812727 (2026, JSHS)** | Protein seyreltme | Isı uretimi **artti**. |
| **41605998 (2026, Nutrients)** | Moringa KMR | Fgf21 **yükseldi**. |

Sonuç: farklı kaynak **106 → 109**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd34e3849ffeDVWQZ1uQGwSM4f) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Kopru yok; GLP-1 sadece baslikta geciyor, dugum eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan diyet deneyseldir, oneri degildir; 41978191 FGF21 icermedigi icin 41605998 ile degistirildi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA732 | VA733 |
|---|---|---|
| Kenar | 7183 | **7192** (+9) |
| Düğüm | 2178 | **2181** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; none supported

## 9. VA44 → VA733 zinciri
VA44-VA732 -> VA733: FGF21 kaynaga cikarildi; 106-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va733.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
