# VA694 - CVO kaynakca cesitlendi (384. tur); matris v630

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-54 alt-ajan raporu yeniden dogrulandi; obezite null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA693-kanonik-v618.csv'den sifirdan hesaplandi. CVO 99-kaynak katmanindaydi. K13: scratch/k13-va694.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **25830096 (2015, Mol Metab)** | SFO Agtr1a | Leptin kilo etkisi **zayifliyor**. |
| **19020290 (2009, AJP Reg)** | SFO leptin | Reseptor ve STAT3, yeme **null**. |
| **22103447 (2012, J Neuroendocrinol)** | DIO | SFO leptin etkisi **yok**. |

Sonuç: farklı kaynak **99 → 102**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd41d1a79ffetDSIXMrNhmu6yH) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc leptin, iki hipotalamus, bir BBB koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null/karsi-yon), O3 TUTTU, O4 TUTTU (fare/sican).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; susuzluk dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA693 | VA694 |
|---|---|---|
| Kenar | 6746 | **6760** (+14) |
| Düğüm | 2061 | **2064** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
528 uygulamanin ardindan rule 7, CVO'yu 'sabit leptin kapisi' anlatisindan cikariyor: reseptor sinyalini veriyor ama obezite etkiyi siliyor ve anjiyotensin bu yaniti ayarliyor.

## 9. VA44 → VA694 zinciri
VA44-VA693 -> VA694: CVO kaynaga cikarildi; 99-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va694.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
