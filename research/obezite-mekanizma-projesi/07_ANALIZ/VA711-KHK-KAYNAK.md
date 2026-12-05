# TRIAD_EVIDENCE; rule 7 application 545: KHK 102 -> 105 sources; 25187370 KHK ablation erased the fructose phenotype; 37237888 osthole reversal - VA711 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA711 - KHK kaynakca cesitlendi (401. tur); matris v647

## 1. Denetim ve hedef seçimi
Denetim VA710-kanonik-v635.csv'den sifirdan hesaplandi. KHK 102-kaynak katmanindaydi. K13: scratch/k13-va711.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **25187370 (2015, Diabetes)** | KHK KO | Fruktoz etkisi **sildi**. |
| **37237888 (2023, Antioxidants)** | Osthol | KHK aktivitesi **geri dondu**. |
| **35884822 (2022, Biomedicines)** | Bempedoik | KHK/DNL **azaldi**. |

Sonuç: farklı kaynak **102 → 105**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b2b5fdffeSTtWcT9Cn1NgvQ) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Fruktoz, ürik asit ve DNL koprupleri; hipotalamus yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan modelleri ve ilac deneyseldir, oneri degildir; merkezi KHK olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA710 | VA711 |
|---|---|---|
| Kenar | 6927 | **6937** (+10) |
| Düğüm | 2112 | **2115** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> fructose; 37237888 -> uric acid; 35884822 -> DNL

## 9. VA44 → VA711 zinciri
VA44-VA710 -> VA711: KHK kaynaga cikarildi; 102-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va711.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
