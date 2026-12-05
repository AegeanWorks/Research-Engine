# VA671 - RS_fMRI kaynakca cesitlendi (361. tur); matris v607

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-50 alt-ajan raporu yeniden dogrulandi; uc karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA670-kanonik-v595.csv'den sifirdan hesaplandi. RS_fMRI 95-kaynak katmanindaydi. K13: scratch/k13-va671.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40909136 (2025, Front Neurosci)** | OSA + T2DM | Yerel aktivite azaldi, baglanti artti. |
| **39823163 (2025, Diabetes Obes Metab)** | Bariyatrik | Bolgeye gore zit yon. |
| **40072905 (2025, GigaScience)** | BMI tahmini | Gorev istirahatten **iyi**. |

Sonuç: farklı kaynak **95 → 98**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4a45fb7ffe7ts0ri5vKk1RfX) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Desteklenen kopru yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel kohortlar, iştah olculmedi; nedensellik kurulmaz. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA670 | VA671 |
|---|---|---|
| Kenar | 6481 | **6490** (+9) |
| Düğüm | 1992 | **1995** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
505 uygulamanin ardindan rule 7, RS_fMRI'i tek yonlu ag imzasi anlatisindan cikariyor: yerel ve uzak sinyal zit gidiyor, iltihap bolgeye gore farkli ve gorev istirahatten daha bilgi veriyor.

## 9. VA44 → VA671 zinciri
VA44-VA670 -> VA671: RS_fMRI kaynaga cikarildi; 95-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va671.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
