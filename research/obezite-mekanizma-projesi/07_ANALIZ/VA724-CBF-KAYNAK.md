# TRIAD_EVIDENCE; rule 7 application 558: CBF 105 -> 108 sources; 36126514 CBF down with hunger up; 34022537 high activity null; 38128733 central improvement with peripheral null - VA724 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA724 - CBF kaynakca cesitlendi (404. tur); matris v660

## 1. Denetim ve hedef seçimi
Denetim VA723-kanonik-v648.csv'den sifirdan hesaplandi. CBF 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va724.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36126514 (2022, NeuroImage Clin)** | Hidrokortizon | CBF **azaldi**, açlık artti. |
| **34022537 (2021, Neurobiol Aging)** | Obezite | Yüksek aktivitede **null**. |
| **38128733 (2024, AJCN)** | Kuruyemis | Merkezi +, periferik **null**. |

Sonuç: farklı kaynak **105 → 108**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36c336affelaNd7RI9M70CBR) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Tek hipotalamus koprusu 36126514'te; fruktoz ve leptin birlikte olculmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Insan RCT/kohort, oneri degildir; aktivite dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA723 | VA724 |
|---|---|---|
| Kenar | 7073 | **7082** (+9) |
| Düğüm | 2151 | **2154** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 36126514 -> hypothalamus only

## 9. VA44 → VA724 zinciri
VA44-VA723 -> VA724: CBF kaynaga cikarildi; 105-kaynak katmaninda 8 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va724.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
