# VA672 - fMRI_food_cue kaynakca cesitlendi (362. tur); matris v608

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-50 alt-ajan raporu yeniden dogrulandi; uc null/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA671-kanonik-v596.csv'den sifirdan hesaplandi. fMRI_food_cue 95-kaynak katmanindaydi. K13: scratch/k13-va672.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43015395 (2026, Int J Obes)** | Direnc antrenmani | Davranis degisti, noronal **null**. |
| **35544121 (2022, JCEM)** | Cocuk zayiflama | Merkezi/cevresel **ayristi**. |
| **36092648 (2022, Front Hum Neurosci)** | Band | Kontrol bolgesi **azaldi**. |

Sonuç: farklı kaynak **95 → 98**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4a41ff4ffe5l1jlShyKP5HPw) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kucuk ve kesitsel kohortlar, fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA671 | VA672 |
|---|---|---|
| Kenar | 6490 | **6499** (+9) |
| Düğüm | 1995 | **1998** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
506 uygulamanin ardindan rule 7, gida-cue fMRI'i davranisla sinyal paralelligi anlatisindan cikariyor: antrenman davranisi sinyalsiz degistiriyor, zayiflamada merkez ve cevre ayrisiyor ve band gevsetmesi bolgeyi ters ceviriyor.

## 9. VA44 → VA672 zinciri
VA44-VA671 -> VA672: fMRI_food_cue kaynaga cikarildi; 95-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va672.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
