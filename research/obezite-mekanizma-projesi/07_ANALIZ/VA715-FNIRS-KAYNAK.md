# TRIAD_EVIDENCE; rule 7 application 549: fNIRS 102 -> 105 sources; 42001989 task-specific activation decrease versus increase; 42461954 null training effect - VA715 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA715 - fNIRS kaynakca cesitlendi (405. tur); matris v651

## 1. Denetim ve hedef seçimi
Denetim VA714-kanonik-v639.csv'den sifirdan hesaplandi. fNIRS 102-kaynak katmanindaydi. K13: scratch/k13-va715.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42461954 (2026, PLoS One)** | Jump training | Kortikal etki **null**. |
| **42001989 (2026, Brain Res)** | Tai Chi | Statikte **azaldi**, dinamikte artti. |
| **38170031 (2023, Cureus)** | Dispepsi | Tercih ile **sinyal**. |

Sonuç: farklı kaynak **102 → 105**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b249f9ffetkRFYpgCRG2rgP) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Iştah ve gıda-cue koprupleri 38170031'de; CBF koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kesitsel/RCT kohortlar, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA714 | VA715 |
|---|---|---|
| Kenar | 6969 | **6976** (+7) |
| Düğüm | 2124 | **2127** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 38170031 -> appetite/food-cue

## 9. VA44 → VA715 zinciri
VA44-VA714 -> VA715: fNIRS kaynaga cikarildi; 102-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va715.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
