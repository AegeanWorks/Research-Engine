# VA681 - POMC-AgRP kaynakca cesitlendi (372. tur); matris v617

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-52 alt-ajan raporu yeniden dogrulandi; POMC null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA680-kanonik-v605.csv'den sifirdan hesaplandi. POMC-AgRP 96-kaynak katmanindaydi. K13: scratch/k13-va681.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41022303 (2025, Mol Metab)** | Dax1 | Isi uretimi artti, DIO **direnc**. |
| **41754099 (2026, Nutrients)** | BHB | POMC artti, leptin duyarliligi. |
| **42790775 (2026, Metabolism)** | GR KO | AgRP azaldi, POMC **null**. |

Sonuç: farklı kaynak **96 → 99**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4626b4cffeu6ddkuRgHqfE46) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus, iki leptin, bir iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Genetik ve keton deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA680 | VA681 |
|---|---|---|
| Kenar | 6588 | **6602** (+14) |
| Düğüm | 2022 | **2025** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
515 uygulamanin ardindan rule 7, POMC-AgRP'yi 'iki nöronun sabit dengesi' anlatisindan cikariyor: Dax1 AgRP'de isi uretimi baskiliyor, keton POMC'yu yukseltiyor ve GR kaybi AgRP'yi POMC'dan ayiriyor.

## 9. VA44 → VA681 zinciri
VA44-VA680 -> VA681: POMC-AgRP kaynaga cikarildi; 96-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va681.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
