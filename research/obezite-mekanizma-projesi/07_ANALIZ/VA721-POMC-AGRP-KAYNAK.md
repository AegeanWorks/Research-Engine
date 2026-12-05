# TRIAD_EVIDENCE; rule 7 application 555: POMC-AgRP 104 -> 107 sources; 41039657 anti-obesity via silencing AgRP not exciting POMC; 42893998 CRHR2行为 selective; 37422762 null on ad libitum - VA721 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA721 - POMC-AgRP kaynakca cesitlendi (403. tur); matris v657

## 1. Denetim ve hedef seçimi
Denetim VA720-kanonik-v645.csv'den sifirdan hesaplandi. POMC-AgRP 104-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va721.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41039657 (2026, Obesity)** | Topiramat | AgRP **susturuldu**, POMC etkisiz. |
| **42893998 (2026, Nat Commun)** | AgRP devresi | CRHR2 **sadece** yeme. |
| **37422762 (2023, Cell Rep)** | AgRP ablasyon | Kilo **degismedi**. |

Sonuç: farklı kaynak **104 → 107**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd38741c0ffeweN9yup6AUDcN2) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Uc hipotalamus, iki iştah koprusu; fruktoz ve leptin olculmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; beşli açık korundu. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA720 | VA721 |
|---|---|---|
| Kenar | 7032 | **7042** (+10) |
| Düğüm | 2142 | **2145** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> hypothalamus; 42893998/37422762 -> appetite

## 9. VA44 → VA721 zinciri
VA44-VA720 -> VA721: POMC-AgRP kaynaga cikarildi; 104-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va721.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
