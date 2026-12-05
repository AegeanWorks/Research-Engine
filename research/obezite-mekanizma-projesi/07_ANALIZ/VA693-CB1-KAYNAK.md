# VA693 - CB1 kaynakca cesitlendi (383. tur); matris v629

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-54 alt-ajan raporu yeniden dogrulandi; periferik null ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA692-kanonik-v617.csv'den sifirdan hesaplandi. CB1 99-kaynak katmanindaydi. K13: scratch/k13-va693.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39969070 (2025, Behav Pharmacol)** | Monlunabant | Merkezi etki, periferik **null**. |
| **41429684 (2025, Pharmacol Res)** | Ikili ligand | Hipotalamik sinyal, yeme **azaldi**. |
| **40650347 (2025, Br J Pharmacol)** | CB1 + SGLT2 | Bobrek hasari **azaldi**. |

Sonuç: farklı kaynak **99 → 102**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd41d9dbaffeEXRFo58hm4Hul6) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki iştah, bir hipotalamus koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/sican).

## 6. Dürüst kısıt
Ilaclar deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA692 | VA693 |
|---|---|---|
| Kenar | 6733 | **6746** (+13) |
| Düğüm | 2058 | **2061** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
527 uygulamanin ardindan rule 7, CB1'i 'periferik metabolik hedef' anlatisindan cikariyor: ilac merkezi istah baskiliyor, hipotalamik sinyali degistiriyor ve renal kombinasyonda issiz bir ortak olarak duruyor.

## 9. VA44 → VA693 zinciri
VA44-VA692 -> VA693: CB1 kaynaga cikarildi; 99-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va693.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
