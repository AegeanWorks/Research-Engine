# VA674 - urik_asit kaynakca cesitlendi (364. tur); matris v610

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-50 alt-ajan raporu yeniden dogrulandi; aracisizlik null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA673-kanonik-v598.csv'den sifirdan hesaplandi. urik_asit 95-kaynak katmanindaydi. K13: scratch/k13-va674.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23112875 (2012, PLoS One)** | Urat + KHK | KHK yukseldi, blokaj **onledi**. |
| **23035112 (2012, JBC)** | Oksidatif stres | DNL artti, blokaj korudu. |
| **28214020 (2017, J Hepatol)** | Cocuk NASH | Urat ve fruktoz **bagimsiz**. |

Sonuç: farklı kaynak **95 → 98**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4a3b9a7ffeD4yucsGYfxBzbz) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
KHK, DNL ve fruktoz koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare/cocuk).

## 6. Dürüst kısıt
Hayvan ve gozlemsel modeller deneyseldir, oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA673 | VA674 |
|---|---|---|
| Kenar | 6513 | **6525** (+12) |
| Düğüm | 2001 | **2004** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
508 uygulamanin ardindan rule 7, urik_asit'i 'fruktozun pasif urunu' anlatisindan cikariyor: KHK'yi indukliyor, DNL'yi besliyor ve insan kohortunda fruktozdan bagimsiz ilerliyor.

## 9. VA44 → VA674 zinciri
VA44-VA673 -> VA674: urik_asit kaynaga cikarildi; 95-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va674.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
