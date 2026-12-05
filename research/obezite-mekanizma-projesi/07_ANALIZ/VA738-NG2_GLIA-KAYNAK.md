# TRIAD_EVIDENCE; rule 7 application 566: NG2_glia 107 -> 110 sources; 42331788 cuprizone abolishes rescue; 42746370 TLR2 null and mutant peptide null - VA738 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA738 - NG2_glia kaynakca cesitlendi (412. tur); matris v674

## 1. Denetim ve hedef seçimi
Denetim VA737-kanonik-v662.csv'den sifirdan hesaplandi. NG2_glia 107-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va738.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42331788 (2026, Transl Psychiatry)** | ALC | OPC **degismedi**, miyelin **artti**. |
| **42746370 (2026, NeuroImmune Pharmacol Ther)** | TLR2 | KO'da **etkisiz**. |
| **42725558 (2026, Alzheimers Dement)** | ENT1 | Baglanti **iyilesti**. |

Sonuç: farklı kaynak **107 → 110**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd33e548cffeWkbIMa4CpTbky1) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Tek iltihap koprusu; DNL/AMPK/hipotalamus koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve insan doku deneyseldir, oneri degildir; DNL kaniti yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA737 | VA738 |
|---|---|---|
| Kenar | 7236 | **7245** (+9) |
| Düğüm | 2193 | **2196** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 42746370 -> inflammation only

## 9. VA44 → VA738 zinciri
VA44-VA737 -> VA738: NG2_glia kaynaga cikarildi; 107-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va738.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
