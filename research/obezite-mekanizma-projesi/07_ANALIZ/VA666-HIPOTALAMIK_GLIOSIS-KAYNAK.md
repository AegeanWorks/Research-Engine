# VA666 - hipotalamik_gliosis kaynakca cesitlendi (356. tur); matris v602

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-49 alt-ajan raporu yeniden dogrulandi; uc null/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA665-kanonik-v590.csv'den sifirdan hesaplandi. hipotalamik_gliosis 93-kaynak katmanindaydi. K13: scratch/k13-va666.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **25685690 (2015, Mol Metab)** | NFkB | Gliosis baskilaninca yeme ** artti**. |
| **24848869 (2014, Endocrinology)** | Ghrelin | Sitokin artti, gliosis **yok**. |
| **36095276 (2022, Diabetes)** | Gestasyonel diyabet | Sadece alt grupta T2. |

Sonuç: farklı kaynak **93 → 96**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4c8e713ffeVVxaYF4JAIbEy2) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus, iki astrosit/iltihap, bir leptin koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/sican/insan).

## 6. Dürüst kısıt
Genetik ve MRI kesitseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA665 | VA666 |
|---|---|---|
| Kenar | 6417 | **6431** (+14) |
| Düğüm | 1977 | **1980** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
500 uygulamanin ardindan rule 7, hipotalamik gliosis'i 'zararli hasar' anlatisindan cikariyor: astrosit aktivitesi yemezi baskiliyor, ghrelin sitokinleri gliosis olmadan degistiriyor ve insan MRI sadece erken alt grupta sinyal veriyor.

## 9. VA44 → VA666 zinciri
VA44-VA665 -> VA666: hipotalamik_gliosis kaynaga cikarildi; 93-kaynak katmaninda 0 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va666.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
