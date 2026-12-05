# TRIAD_EVIDENCE; rule 7 application 562: RS_fMRI 105 -> 108 sources; 39704789 functional rises versus structural declines; 36717308 low baseline predicts greater gain; 28718512 putamen null in other networks - VA728 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA728 - RS_fMRI kaynakca cesitlendi (408. tur); matris v664

## 1. Denetim ve hedef seçimi
Denetim VA727-kanonik-v652.csv'den sifirdan hesaplandi. RS_fMRI 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va728.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39704789 (2025, Eur Child Adolesc Psychiatry)** | PWS | Yapısal ↓, fonksiyonel ↑. |
| **36717308 (2023, Surg Obes Relat Dis)** | Bariatrik | Düşük baslangıç **daha fazla** kazanim. |
| **28718512 (2017, Hum Brain Mapp)** | Ikiz | Putamen ↓, üç ag **null**. |

Sonuç: farklı kaynak **105 → 108**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36bb82effekySSbsh2QrGwdk) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Tek iştah koprusu 28718512'de; CBF/hipotalamus sadece yokluk dali.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Kesitsel kohortlar, oneri degildir; fruktoz ve leptin olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA727 | VA728 |
|---|---|---|
| Kenar | 7124 | **7133** (+9) |
| Düğüm | 2163 | **2166** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 28718512 -> appetite only

## 9. VA44 → VA728 zinciri
VA44-VA727 -> VA728: RS_fMRI kaynaga cikarildi; 105-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va728.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
