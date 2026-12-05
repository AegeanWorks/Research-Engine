# TRIAD_EVIDENCE; rule 7 application 542: CB1 102 -> 105 sources; 39681558 accumbens versus VTA opposite; 41182267 hedonia up while hippocampal CB1 down; 37212036 blockade lowered ligands - VA708 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA708 - CB1 kaynakca cesitlendi (398. tur); matris v644

## 1. Denetim ve hedef seçimi
Denetim VA707-kanonik-v632.csv'den sifirdan hesaplandi. CB1 102-kaynak katmanindaydi. K13: scratch/k13-va708.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39681558 (2024, Nat Commun)** | ABHD6 | NAc **onledi**, VTA etkisiz. |
| **41182267 (2026, Cannabis Cannabinoid Res)** | Dronabinol | Hedoni artti, CB1 **dustu**. |
| **37212036 (2023, Biomol Biomed)** | CB1 antagonist | Periferik eCB **azaldi**. |

Sonuç: farklı kaynak **102 → 105**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b30bb2ffenWSWToVOQMUaSv) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Iki iştah, bir iltihap koprusu; hipotalamus koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Deneysel farmakoloji ve hayvan modelleri, oneri degildir; merkezi CB1 olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA707 | VA708 |
|---|---|---|
| Kenar | 6897 | **6911** (+14) |
| Düğüm | 2103 | **2106** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 39681558/41182267 -> appetite; 37212036 -> inflammation

## 9. VA44 → VA708 zinciri
VA44-VA707 -> VA708: CB1 kaynaga cikarildi; 102-kaynak katmaninda 9 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va708.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
