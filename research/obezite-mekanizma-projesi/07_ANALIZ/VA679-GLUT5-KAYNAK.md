# VA679 - GLUT5 kaynakca cesitlendi (369. tur); matris v615

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-51 alt-ajan raporu yeniden dogrulandi; GLUT5 degismeden alim azalmasi null tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA678-kanonik-v603.csv'den sifirdan hesaplandi. GLUT5 96-kaynak katmanindaydi. K13: scratch/k13-va679.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37507736 (2023, J Exp Clin Cancer Res)** | GLUT5 + anjiyogenez | Fruktoz damar **artirdi**. |
| **28955901 (2016, BBRC)** | Brd4 | SLC2A5 indüksiyonu **söndü**. |
| **36496710 (2022, Foods)** | Kahve | Alim azaldi, GLUT5 **ayni**. |

Sonuç: farklı kaynak **96 → 99**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd47d8f7effez6RX8bLk8sVQge) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc fruktoz koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare/hucre).

## 6. Dürüst kısıt
Tumor ve hucre modelleri deneyseldir, oneri degildir; GLUT5 akisi dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA678 | VA679 |
|---|---|---|
| Kenar | 6569 | **6577** (+8) |
| Düğüm | 2016 | **2019** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
513 uygulamanin ardindan rule 7, GLUT5'i 'tek emilim kapisi' anlatisindan cikariyor: tumer damarlanmasinda rol aliyor, epigenetik olarak aciliyor ve kahve onu degistirmeden fruktoz alimini azalttiyor.

## 9. VA44 → VA679 zinciri
VA44-VA678 -> VA679: GLUT5 kaynaga cikarildi; 96-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va679.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
