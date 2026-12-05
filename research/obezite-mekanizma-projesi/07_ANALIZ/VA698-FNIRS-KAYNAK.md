# VA698 - fNIRS kaynakca cesitlendi (388. tur); matris v634

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-55 alt-ajan raporu yeniden dogrulandi; uc karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA697-kanonik-v622.csv'den sifirdan hesaplandi. fNIRS 99-kaynak katmanindaydi. K13: scratch/k13-va698.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34265630 (2021, Dev Cogn Neurosci)** | Fast food | Hareketle **ters** yon. |
| **33022538 (2021, Addict Behav)** | Anhedoni | Lezzetli ipucu sinyali **azaldi**. |
| **38971930 (2024, Sci Rep)** | Statik esneme | O2Hb **null**. |

Sonuç: farklı kaynak **99 → 102**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3f24058ffemnbKjPfTg08eXM) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki iştah, bir gıda-cue, bir CBF koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel kohortlar, fruktoz olculmedi; CBF hemodinamik vekildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA697 | VA698 |
|---|---|---|
| Kenar | 6789 | **6798** (+9) |
| Düğüm | 2073 | **2076** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
532 uygulamanin ardindan rule 7, fNIRS'i 'egzersiz her zaman sinyali artirir' anlatisindan cikariyor: fast food ters gidiyor, anhedoni sinyali baskiliyor ve statik hareket hic etki etmiyor.

## 9. VA44 → VA698 zinciri
VA44-VA697 -> VA698: fNIRS kaynaga cikarildi; 99-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va698.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
