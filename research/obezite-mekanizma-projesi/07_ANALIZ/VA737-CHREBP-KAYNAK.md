# TRIAD_EVIDENCE; rule 7 application 565: ChREBP 107 -> 110 sources; 23161873 lipogenic genes down with liver lipid unchanged; 16705063 ob/ob counter; 32705195 AMPK epistasis reversal - VA737 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA737 - ChREBP kaynakca cesitlendi (411. tur); matris v673

## 1. Denetim ve hedef seçimi
Denetim VA736-kanonik-v661.csv'den sifirdan hesaplandi. ChREBP 107-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va737.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23161873 (2013, Endocrinology)** | ASO | Gen **azaldi**, yağ ayni. |
| **16705063 (2006, AJP Endo)** | ob/ob ChREBP KO | AgRP **azaldi**. |
| **32705195 (2020, Mol Med Rep)** | Trimetazidin | AMPK inhibitörü etkiyi **sildi**. |

Sonuç: farklı kaynak **107 → 110**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd33e738effecc04cHVbvhJsbd) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Uc DNL, bir fruktoz, bir hipotalamus, bir AMPK koprusu; glukoz dugumu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; 16705063'te hipotalamik ChREBP degil AgRP olculdu. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA736 | VA737 |
|---|---|---|
| Kenar | 7221 | **7236** (+15) |
| Düğüm | 2190 | **2193** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 23161873/16705063/32705195 -> DNL; 23161873 -> fructose; 16705063 -> hypothalamus; 32705195 -> AMPK

## 9. VA44 → VA737 zinciri
VA44-VA736 -> VA737: ChREBP kaynaga cikarildi; 107-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va737.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
