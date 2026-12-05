# VA656 - fMRI_food_cue kaynakca cesitlendi (347. tur); matris v592

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-47 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA655-kanonik-v580.csv'den sifirdan hesaplandi. fMRI_food_cue 92-kaynak katmanindaydi. K13: scratch/k13-va656.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41340173 (2025, Gut Microbes)** | Sosyal destek | Iyi yeme ile yukselen kortikal yanit. |
| **42104912 (2026, Eur Eat Disord Rev)** | Kilo baskisi | Kuyda aktivite, davranis **null**. |
| **41667838 (2026, Int J Obes)** | Degisim konusmasi | BMI'e gore **ters** istek. |

Sonuç: farklı kaynak **92 → 95**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd512725cffeOBU0gVTyd6bb7y) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc iştah koprusu; leptin/hipotalamus/RS-fMRI/fNIRS desteklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel kohortlar, fruktoz ve leptin olculmedi; oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA655 | VA656 |
|---|---|---|
| Kenar | 6309 | **6320** (+11) |
| Düğüm | 1947 | **1950** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
490 uygulamanin ardindan rule 7, gida-cue fMRI'i 'saglikli yeme = dusuk yanit' anlatisindan cikariyor: sosyal destek yukseltiyor, kilo baskisi kuyda iz birakip davranista kalmıyor ve BMI yaniti ters ceviriyor.

## 9. VA44 → VA656 zinciri
VA44-VA655 -> VA656: fMRI_food_cue kaynaga cikarildi; 92-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va656.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
