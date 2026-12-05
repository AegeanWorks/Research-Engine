# VA653 - CVO kaynakca cesitlendi (344. tur); matris v589

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-47 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA652-kanonik-v577.csv'den sifirdan hesaplandi. CVO 92-kaynak katmanindaydi. K13: scratch/k13-va653.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37361995 (2023, Front Cell Neurosci)** | AP + leptin | Leptin kendini yenilemeyi **azaltti**. |
| **40700519 (2025, Sci Transl Med)** | ODN | GLP1 anoreksisi **zayifladi**. |
| **40335095 (2025, Mol Pharm)** | PAS-leptin | Native leptin **etkisiz**. |

Sonuç: farklı kaynak **92 → 95**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd512fe7cffeVwoFn35n514FoL) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Leptin, BBB, hipotalamus ve iştah koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/rodent).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; susuzluk dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA652 | VA653 |
|---|---|---|
| Kenar | 6272 | **6286** (+14) |
| Düğüm | 1938 | **1941** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
487 uygulamanin ardindan rule 7, CVO'yu 'leptin gecidi' anlatisindan cikariyor: leptin hucre yenilenmesini baskiliyor, beyin sapinda glial sinyal enerji dengesini kuruyor ve uzun etkili leptin bariyerleri asiyor.

## 9. VA44 → VA653 zinciri
VA44-VA652 -> VA653: CVO kaynaga cikarildi; 92-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va653.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
