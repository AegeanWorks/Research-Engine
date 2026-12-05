# TRIAD_EVIDENCE; rule 7 application 554: NG2_glia 104 -> 107 sources; 39251890 reserve protects conduction but not high frequency; 42578521 new versus stable myelin; 36732069 supplementation reverses - VA720 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA720 - NG2_glia kaynakca cesitlendi (402. tur); matris v656

## 1. Denetim ve hedef seçimi
Denetim VA719-kanonik-v644.csv'den sifirdan hesaplandi. NG2_glia 104-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va720.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39251890 (2024, Nat Neurosci)** | Lipid reserve | NG2 kimliği **cozulmedi**. |
| **42578521 (2026, Glia)** | Stres | Yeni miyelin ** kurtardi**, eski sabit. |
| **36732069 (2023, J Neurosci)** | Kreatin | AMPK **degisti**, takviye hizlandi. |

Sonuç: farklı kaynak **104 → 107**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3875c33ffeLgLjn8OeEEHqgH) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Tek AMPK koprusu; DNL, mikroglia ve hipotalamus koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; katabolizma DNL kaniti degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA719 | VA720 |
|---|---|---|
| Kenar | 7024 | **7032** (+8) |
| Düğüm | 2139 | **2142** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 36732069 -> AMPK only

## 9. VA44 → VA720 zinciri
VA44-VA719 -> VA720: NG2_glia kaynaga cikarildi; 104-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va720.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
