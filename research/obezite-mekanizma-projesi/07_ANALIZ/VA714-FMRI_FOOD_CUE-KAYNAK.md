# TRIAD_EVIDENCE; rule 7 application 548: fMRI_food_cue 102 -> 105 sources; 40403362 BMI-cue coupling present in children but absent in adults; 30041007 hormone-neural dissociation - VA714 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA714 - fMRI_food_cue kaynakca cesitlendi (404. tur); matris v650

## 1. Denetim ve hedef seçimi
Denetim VA713-kanonik-v638.csv'den sifirdan hesaplandi. fMRI_food_cue 102-kaynak katmanindaydi. K13: scratch/k13-va714.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40859695 (2025, IJED)** | Disinhibisyon | Zayif baglanti **daha fazla** yeme. |
| **30041007 (2018, Behav Brain Res)** | RYGB | Hormon-nöron **korelasyonsuz**. |
| **40403362 (2025, Appetite)** | Çocuk/eriskin | Eriskinde **null**. |

Sonuç: farklı kaynak **102 → 105**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b26fd6ffeCqh1XKsPvMOgW0) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Iki iştah koprusu; leptin, RS-fMRI ve CBF koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kesitsel gorev fMRI, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA713 | VA714 |
|---|---|---|
| Kenar | 6961 | **6969** (+8) |
| Düğüm | 2121 | **2124** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 40859695/30041007 -> appetite

## 9. VA44 → VA714 zinciri
VA44-VA713 -> VA714: fMRI_food_cue kaynaga cikarildi; 102-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va714.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
