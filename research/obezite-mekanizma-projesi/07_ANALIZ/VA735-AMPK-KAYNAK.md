# TRIAD_EVIDENCE; rule 7 application 563: AMPK 107 -> 110 sources; 43064284 context dependent reversal of p-AMPK; 42980480 metformin versus Compound C epistasis - VA735 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA735 - AMPK kaynakca cesitlendi (409. tur); matris v671

## 1. Denetim ve hedef seçimi
Denetim VA734-kanonik-v659.csv'den sifirdan hesaplandi. AMPK 107-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va735.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43005538 (2026, Food Sci Nutr)** | Liquiritigenin | AMPK inhibisyonu etkiyi **sildi**. |
| **43064284 (2026, Eur J Pharmacol)** | Metformin | p-AMPK **yon degistirdi**. |
| **42980480 (2026, Endocr Relat Cancer)** | YAP | Compound C **geri getirdi**. |

Sonuç: farklı kaynak **107 → 110**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd33eb25cffeCcoXDpVMyvWlMP) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki DNL, bir iltihap koprusu; glukoz dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan/hucre deneyseldir, oneri degildir; dogrudan AMPK fosforilasyonu 42980480'de yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA734 | VA735 |
|---|---|---|
| Kenar | 7199 | **7209** (+10) |
| Düğüm | 2184 | **2187** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 43005538/42980480 -> DNL; 43005538 -> inflammation

## 9. VA44 → VA735 zinciri
VA44-VA734 -> VA735: AMPK kaynaga cikarildi; 107-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va735.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
