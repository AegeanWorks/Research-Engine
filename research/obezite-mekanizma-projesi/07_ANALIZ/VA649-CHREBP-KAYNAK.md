# VA649 - ChREBP kaynakca cesitlendi (340. tur); matris v585

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-46 alt-ajan raporu yeniden dogrulandi; uc koruyucu/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA648-kanonik-v573.csv'den sifirdan hesaplandi. ChREBP 91-kaynak katmanindaydi. K13: scratch/k13-va649.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29534502 (2018, Nutrients)** | KO | Fruktoz emilemedi. |
| **31974143 (2020, Diabetes)** | Karaciger KO | Glukojen hasari artti, ChREBP korudu. |
| **36352530 (2023, J Mol Cell Biol)** | FTO | ChREBP mRNA stabilleşti. |

Sonuç: farklı kaynak **91 → 94**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd52d7f15ffepIlRZAa0cxitQ3) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki fruktoz, bir KHK, bir DNL koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; glukoz koprusu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA648 | VA649 |
|---|---|---|
| Kenar | 6224 | **6239** (+15) |
| Düğüm | 1926 | **1929** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
483 uygulamanin ardindan rule 7, ChREBP'i lipogenezi acan faktor anlatisindan cikariyor: yoklugu fruktozu emilmez kiliyor, karacigerde glukojen hasarina karsi koruyor ve FTO mRNA'sini stabil ederek yag birikimini surduruyor.

## 9. VA44 → VA649 zinciri
VA44-VA648 -> VA649: ChREBP kaynaga cikarildi; 91-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va649.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
