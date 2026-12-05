# TRIAD_EVIDENCE; rule 7 application 565: hipotalamik_gliosis 105 -> 108 sources; 35784876 PVN positive with arcuate null; 35742824 SHU9119 abolishes benefit; 39724960 intervention reversal - VA731 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA731 - hipotalamik_gliosis kaynakca cesitlendi (411. tur); matris v667

## 1. Denetim ve hedef seçimi
Denetim VA730-kanonik-v655.csv'den sifirdan hesaplandi. hipotalamik_gliosis 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va731.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35784876 (2022, Front Physiol)** | Minosiklin | PVN +, ARC **null**. |
| **35742824 (2022, IJMS)** | CX3CL1 | POMC uyarilabilirligi **geri dondu**. |
| **39724960 (2025, J Lipid Res)** | 30 hafta HFD | Mikroglia/spin **tersine dondu**. |

Sonuç: farklı kaynak **105 → 108**; 20 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36b69e5ffeTLHsvQIu9R47Bk) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Uc hipotalamus/mikroglia/iltihap, bir POMC-AgRP koprusu; GLP-1 dugumu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve ilac deneyseldir, oneri degildir; semaglutide dugum olarak eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA730 | VA731 |
|---|---|---|
| Kenar | 7153 | **7173** (+20) |
| Düğüm | 2172 | **2175** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> hypothalamus/microglia/inflammation; 35742824 -> POMC-AgRP

## 9. VA44 → VA731 zinciri
VA44-VA730 -> VA731: hipotalamik_gliosis kaynaga cikarildi; 105-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va731.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
