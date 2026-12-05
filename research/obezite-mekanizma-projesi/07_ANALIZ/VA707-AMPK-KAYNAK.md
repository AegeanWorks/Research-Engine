# TRIAD_EVIDENCE; rule 7 application 541: AMPK 102 -> 105 sources; 23152807 fructose and uric acid suppress AMPK; 28355557 protection without oxidation change - VA707 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA707 - AMPK kaynakca cesitlendi (397. tur); matris v643

## 1. Denetim ve hedef seçimi
Denetim VA706-kanonik-v631.csv'den sifirdan hesaplandi. AMPK 102-kaynak katmanindaydi. K13: scratch/k13-va707.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28355557 (2017, Cell Rep)** | Karaciger AMPK | Fruktoz steatozu **tamamen önlendi**. |
| **23152807 (2012, PLoS One)** | AMPD2/ürat | AMPK **baskilandi**. |
| **11724780 (2002, JBC)** | ChREBP | Ser568'de **fosforillandi**. |

Sonuç: farklı kaynak **102 → 105**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b330f7ffeYTy6szeoo0NEuj) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
DNL ve ChREBP koprupleri; hipotalamus koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kas/doku düzeyi mekanizmalar, oneri degildir; iştah ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA706 | VA707 |
|---|---|---|
| Kenar | 6887 | **6897** (+10) |
| Düğüm | 2100 | **2103** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 28355557/11724780 -> DNL; 11724780 -> ChREBP

## 9. VA44 → VA707 zinciri
VA44-VA706 -> VA707: AMPK kaynaga cikarildi; 102-kaynak katmaninda 10 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va707.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
