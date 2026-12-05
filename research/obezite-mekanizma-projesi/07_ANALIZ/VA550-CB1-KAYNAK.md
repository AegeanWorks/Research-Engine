# VA550 — CB1 kaynakça çeşitlendi (239. tur); matris v486

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-29 alt-ajan raporu yeniden doğrulandı; periferik/merkezi ayrışma ve hipotalamik null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA549-kanonik-v474.csv'den sıfırdan hesaplandı. CB1 74-kaynak katmanındaydı. K13: scratch/k13-va550.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **21803969 (2011, Mol Pharmacol)** | Rimonabant | AMPK yoluyla lipogenez baskılandı. |
| **30217553 (2018, Eur Neuropsychopharmacol)** | PVN CB1 | Hyperphaji, GABA artışı. |
| **25535367 (2015, PNAS)** | Kortikosteron | Merkezi AEA **null**, periferik etki. |

Sonuç: farklı kaynak **74 → 77**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6d653edffeno9aQ3dHkuBlC0) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**AMPK/DNL**, **hipotalamus/iştah** ve bir hipotalamik **null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (hücre/sıçan/fare).

## 6. Dürüst kısıt
Inverse agonist ve KO deneyseldir, öneri değil; endojen ligand ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA549 | VA550 |
|---|---|---|
| Kenar | 5042 | **5055** (+13) |
| Düğüm | 1629 | **1632** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
384 uygulamanın ardından rule 7, CB1'i 'merkezi iştah reseptörü' anlatısından çıkarıyor: hepatositte AMPK üzerinden lipogenezi baskılıyor, PVN'de hyperphaji yaratıyor ve glucocorticoid etkisi hipotalamik AEA değişmeden periferik dokularda ortaya çıkıyor.

## 9. VA44 → VA550 zinciri
VA44–VA549 → **VA550: CB1 kaynağa çıkarıldı; 74-kaynak katmanında 7 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va550.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
