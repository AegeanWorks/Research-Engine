# VA700 - ChREBP kaynakca cesitlendi (390. tur); matris v636

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-55 alt-ajan raporu yeniden dogrulandi; uc karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA699-kanonik-v624.csv'den sifirdan hesaplandi. ChREBP 100-kaynak katmanindaydi. K13: scratch/k13-va700.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42287384 (2026, Arch Toxicol)** | Fenitrothion | Cinsiyete gore **ayri** yol. |
| **42200446 (2026, AJP Gastro)** | ATX KO | Yağ artti, ChREBP **yükseldi**. |
| **41688031 (2026, J Nutr Biochem)** | Protein kaynaği | Kazein **etkisiz**. |

Sonuç: farklı kaynak **100 → 103**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3f1b4cfffe7V5YuW2Z7Kz2TU) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
AMPK koprusu 42287384'te.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon), O3 TUTTU, O4 TUTTU (fare/sican).

## 6. Dürüst kısıt
Hayvan ve toksikant modelleri deneyseldir, oneri degildir; dogrudan DNL akisi olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA699 | VA700 |
|---|---|---|
| Kenar | 6813 | **6823** (+10) |
| Düğüm | 2079 | **2082** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
534 uygulamanin ardindan rule 7, ChREBP'i 'tek yonlu yağ faktoru' anlatisindan cikariyor: pestisit sadece erkekte onu baskiliyor, ATX kaybi onu yukseltirken hasari artiriyor ve protein cesidi ayni diyette zit sonuc veriyor.

## 9. VA44 → VA700 zinciri
VA44-VA699 -> VA700: ChREBP kaynaga cikarildi; 100-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va700.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
