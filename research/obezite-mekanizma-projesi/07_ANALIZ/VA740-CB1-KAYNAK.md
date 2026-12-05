# TRIAD_EVIDENCE; rule 7 application 566: CB1 108 -> 111 sources; 39362071 female hypothalamic CB1R null; 42736367 social reward positive but food reward null - VA740 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA740 - CB1 kaynakca cesitlendi (412. tur); matris v676

## 1. Denetim ve hedef seçimi
Denetim VA739-kanonik-v664.csv'den sifirdan hesaplandi. CB1 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va740.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39362071 (2024, Horm Behav)** | Anne obezite | Dişi hipotalamik CB1R **null**. |
| **40330886 (2025, J Eat Disord)** | CP55940 | Öğün sayisi **degismedi**. |
| **42736367 (2026, Neuropsychopharmacol)** | VTA | Sosyal +, gida **null**. |

Sonuç: farklı kaynak **108 → 111**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32c4714ffeY80CxTbPGYgyQb) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Bir hipotalamus, bir iştah koprusu; gida odul daginda counter.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; VTA hipotalamus degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA739 | VA740 |
|---|---|---|
| Kenar | 7255 | **7268** (+13) |
| Düğüm | 2199 | **2202** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 39362071 -> hypothalamus; 40330886 -> appetite

## 9. VA44 → VA740 zinciri
VA44-VA739 -> VA740: CB1 kaynaga cikarildi; 108-kaynak katmaninda 8 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va740.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
