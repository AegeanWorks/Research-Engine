# TRIAD_EVIDENCE; rule 7 application 571: fNIRS 108 -> 111 sources; 43107220 systemic rather than cortical signal; 42041817 lower activation with better regulation; 42662898 null error rates - VA745 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA745 - fNIRS kaynakca cesitlendi (417. tur); matris v681

## 1. Denetim ve hedef seçimi
Denetim VA744-kanonik-v669.csv'den sifirdan hesaplandi. fNIRS 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va745.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43107220 (2026, Neuroimage Rep)** | DMD | Sinyal **sistematik**, kortikal degil. |
| **42041817 (2026, Brain Sci)** | Egzersiz | VLPFC **azaldi**, durum iyilesti. |
| **42662898 (2026, J Exerc Sci Fit)** | HIIT | Hata **null**. |

Sonuç: farklı kaynak **108 → 111**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32b511bffeXBpKZ6V9TDZWPj) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Kopru yok; gida/iştah olcumu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Biliş/egzersiz odakli insan calismalari, metabolik ilgi dolaylidir; oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA744 | VA745 |
|---|---|---|
| Kenar | 7301 | **7309** (+8) |
| Düğüm | 2214 | **2217** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; none supported

## 9. VA44 → VA745 zinciri
VA44-VA744 -> VA745: fNIRS kaynaga cikarildi; 108-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va745.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
