# TRIAD_EVIDENCE; rule 7 application 552: FGF21 103 -> 106 sources; 28938434 insulin not glucose drives FGF21; 32640184 sugar suppressed while weight and expenditure null; 30338119 low-dose null - VA718 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA718 - FGF21 kaynakca cesitlendi (400. tur); matris v654

## 1. Denetim ve hedef seçimi
Denetim VA717-kanonik-v642.csv'den sifirdan hesaplandi. FGF21 103-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va718.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **30338119 (2018, Obes Sci Pract)** | Fruktoz dozu | 10 g'da **null**, yüksek dozda artti. |
| **28938434 (2017, JCEM)** | OGTT | Insulin **surucu**, glukoz degil. |
| **32640184 (2020, Cell Metab)** | VMH | Şeker **azaldi**, kilo ayni. |

Sonuç: farklı kaynak **103 → 106**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd397cd8bffe9yPqiMBs6l7UKh) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Fruktoz, hipotalamus ve iştah koprupleri; glukoz/GLP-1 dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Insan doz serisi ve fare deneyseldir, oneri degildir; ayni kayitta beşli olcum yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA717 | VA718 |
|---|---|---|
| Kenar | 7003 | **7013** (+10) |
| Düğüm | 2133 | **2136** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 30338119 -> fructose; 32640184 -> hypothalamus/appetite

## 9. VA44 → VA718 zinciri
VA44-VA717 -> VA718: FGF21 kaynaga cikarildi; 103-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va718.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
