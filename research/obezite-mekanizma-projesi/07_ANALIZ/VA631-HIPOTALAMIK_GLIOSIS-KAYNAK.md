# VA631 — hipotalamik_gliosis kaynakça çeşitlendi (322. tur); matris v567

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-43 alt-ajan raporu yeniden doğrulandı; erkek null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA630-kanonik-v555.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 87-kaynak katmanındaydı. K13: scratch/k13-va631.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28092346 (2017, Nutr Diabetes)** | Post-weaning diyet | Astrositoz arttı, pSTAT3 **azaldı**. |
| **32993686 (2020, J Neuroinflamm)** | 3xTg + HFD | Dişi kötüleşti, erkek **null**. |
| **30572001 (2019, Mol Cell Endocrinol)** | TCPTP | Leptin morfolojiyi değiştirdi. |

Sonuç: farklı kaynak **87 → 90**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6417371ffeQHLp2tMclRQ42v) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit/leptin**, iki **iltihap**, bir **mikroglia** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/hücre).

## 6. Dürüst kısıt
Hayvan ve hücre modelleri deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA630 | VA631 |
|---|---|---|
| Kenar | 5992 | **6011** (+19) |
| Düğüm | 1872 | **1875** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
465 uygulamanın ardından rule 7, hipotalamik gliosis'i 'herkeste aynı hasar' anlatısından çıkarıyor: diyet sinyali leptini bozuyor, Alzheimer modelinde yalnızca dişiler kötüleşiyor ve astrosit şeklini TCPTP belirliyor.

## 9. VA44 → VA631 zinciri
VA44–VA630 → **VA631: hipotalamik_gliosis kaynağa çıkarıldı; 87-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va631.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
