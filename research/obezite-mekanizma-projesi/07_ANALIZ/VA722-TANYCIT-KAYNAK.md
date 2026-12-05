# TRIAD_EVIDENCE; rule 7 application 556: tanycit 104 -> 107 sources; 42684473 conservation warranted not demonstrated; 39975575 genetic rescue; 32515035 structural only - VA722 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA722 - tanycit kaynakca cesitlendi (404. tur); matris v658

## 1. Denetim ve hedef seçimi
Denetim VA721-kanonik-v646.csv'den sifirdan hesaplandi. tanycit 104-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va722.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42684473 (2026, J Comp Physiol A)** | TSH-TSHR | Korunum **kanitlanmadi**. |
| **39975575 (2025, Research)** | Itgb1 | Androjen etkisi **geri dondu**. |
| **32515035 (2021, J Comp Neurol)** | Tanycit uclari | POMC ile **yapisal** temas. |

Sonuç: farklı kaynak **104 → 107**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd38729f3ffeSSV20Agtoc7suk) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Hipotalamus, astrosit, POMC-AgRP ve BBB koprupleri; glukoz/GLP-1 dugumu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve anatomik deneyseldir, oneri degildir; beşli açık korundu. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA721 | VA722 |
|---|---|---|
| Kenar | 7042 | **7059** (+17) |
| Düğüm | 2145 | **2148** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 42684473/39975575 -> hypothalamus/astrocyte; 32515035 -> POMC-AgRP/hypothalamus/BBB

## 9. VA44 → VA722 zinciri
VA44-VA721 -> VA722: tanycit kaynaga cikarildi; 104-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va722.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
