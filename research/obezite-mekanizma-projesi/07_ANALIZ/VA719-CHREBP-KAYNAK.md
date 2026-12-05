# TRIAD_EVIDENCE; rule 7 application 553: ChREBP 104 -> 107 sources; 28628040 ChREBP loss worsens injury; 28661453 LXR gating not under fructose; 35141506 AMPK reverses - VA719 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA719 - ChREBP kaynakca cesitlendi (401. tur); matris v655

## 1. Denetim ve hedef seçimi
Denetim VA718-kanonik-v643.csv'den sifirdan hesaplandi. ChREBP 104-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va719.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28628040 (2017, JCI)** | ChREBP KO | Fruktoz **karaciger hasari** verdi. |
| **28661453 (2017, Nutrients)** | LXRα KO | Fruktozda etki **yok**. |
| **35141506 (2022, iScience)** | PHLPP1 | AMPK **geri çevirdi**. |

Sonuç: farklı kaynak **104 → 107**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd38776fdfferA35t8Hm5dRslZ) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki fruktoz/DNL, bir AMPK/DNL koprusu; glukoz dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan/balik deneyseldir, oneri degildir; doğrudan DNL akisi olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA718 | VA719 |
|---|---|---|
| Kenar | 7013 | **7024** (+11) |
| Düğüm | 2136 | **2139** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 28628040/28661453 -> fructose/DNL; 35141506 -> AMPK/DNL

## 9. VA44 → VA719 zinciri
VA44-VA718 -> VA719: ChREBP kaynaga cikarildi; 104-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va719.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
