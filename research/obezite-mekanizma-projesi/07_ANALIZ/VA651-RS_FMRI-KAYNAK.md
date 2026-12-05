# VA651 - RS_fMRI kaynakca cesitlendi (343. tur); matris v588

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-46 alt-ajan raporu yeniden dogrulandi; uc bolgesel karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA650-kanonik-v575.csv'den sifirdan hesaplandi. RS_fMRI 91-kaynak katmanindaydi. K13: scratch/k13-va651.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36585494 (2023, Int J Obes)** | Egzersiz + RYGB | Hipotalamik FC artti, DMN azaldi. |
| **39935840 (2025, Front Neurosci)** | T2DM | Secili baglantilar artti. |
| **40634469 (2025, Sci Rep)** | Karin obezitesi | Yon bolgeye gore degisti. |

Sonuç: farklı kaynak **91 → 94**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd52d23d9ffeFwCxMXDyoNxFyc) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Hipotalamus koprusu yalnizca 36585494'te.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve kucuk kohortlar, iştah olculmedi; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA650 | VA651 |
|---|---|---|
| Kenar | 6255 | **6263** (+8) |
| Düğüm | 1932 | **1935** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
485 uygulamanin ardindan rule 7, RS_fMRI'i 'tek yonlu ag bozulmasi' anlatisindan cikariyor: egzersiz hipotalamusu artirip DMN'i azaltti, T2DM'de genel kayip icinde secili baglantilar artti ve obezitede yon bolgeye gore degisiyor.

## 9. VA44 → VA651 zinciri
VA44-VA650 -> VA651: RS_fMRI kaynaga cikarildi; 91-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va651.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
