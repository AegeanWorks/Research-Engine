# TRIAD_EVIDENCE; rule 7 application 559: GLUT5 105 -> 108 sources; 21489572 effects independent of excess energy; 33558456 human correlation not causal; 21890532 polyol inhibition lowers product - VA725 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA725 - GLUT5 kaynakca cesitlendi (405. tur); matris v661

## 1. Denetim ve hedef seçimi
Denetim VA724-kanonik-v649.csv'den sifirdan hesaplandi. GLUT5 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va725.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **21489572 (2011, Metabolism)** | Sukroz | GLUT5 **artti**, enerji bagimsiz. |
| **33558456 (2021, Nutr Diabetes)** | T2D miyokard | Fruktoz/sorbitol **yükseldi**. |
| **21890532 (2011, Cardiovasc Res)** | MetS | Poliol inhibisyonu **azaltti**. |

Sonuç: farklı kaynak **105 → 108**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36c1e51ffeyUJkNV2hB3aMI5) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Fruktoz, DNL, KHK, ürik asit ve endojen yol koprupleri; hipotalamus yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve doku deneyseldir, oneri degildir; 27535960 yerine daha ilgili 21890532 secildi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA724 | VA725 |
|---|---|---|
| Kenar | 7082 | **7101** (+19) |
| Düğüm | 2154 | **2157** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 21489572 -> fructose/DNL/KHK/urate; 33558456 -> fructose/KHK/polyol/DNL; 21890532 -> fructose/endogenous route

## 9. VA44 → VA725 zinciri
VA44-VA724 -> VA725: GLUT5 kaynaga cikarildi; 105-kaynak katmaninda 7 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va725.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
