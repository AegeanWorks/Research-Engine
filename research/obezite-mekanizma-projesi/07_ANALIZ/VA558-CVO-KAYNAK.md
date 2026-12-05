# VA558 — CVO kaynakça çeşitlendi (246. tur); matris v494

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-31 alt-ajan raporu yeniden doğrulandı; zıt nöron yanıtı ve PVN disinhibisyonu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA557-kanonik-v482.csv'den sıfırdan hesaplandı. CVO 75-kaynak katmanındaydı. K13: scratch/k13-va558.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26719304 (2016, AJP Reg)** | AP leptin | Yarı nöron zıt yönlendi. |
| **32407670 (2020, Neuron)** | MCH + ME | Geçirgenlik arttı, VEGF blokajı **geri çevirdi**. |
| **25009258 (2014, J Neurosci)** | PVN/OVLT | Lidokain tuz iştahını **artırdı**. |

Sonuç: farklı kaynak **75 → 78**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6c2e91affexA1sGgpcGXVQGt) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **leptin**, iki **hipotalamus**, birer **BBB/tanycit/iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
KO ve optogenetik deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA557 | VA558 |
|---|---|---|
| Kenar | 5132 | **5146** (+14) |
| Düğüm | 1653 | **1656** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
392 uygulamanın ardından rule 7, CVO'yu 'tek yönlü kan sinyali kapısı' anlatısından çıkarıyor: leptin aynı çekirdekte zıt elektriksel yanıtlar veriyor, MCH nöronları bariyeri leptine açıyor ve PVN baskısının kalkması tuz iştahını büyütüyor.

## 9. VA44 → VA558 zinciri
VA44–VA557 → **VA558: CVO kaynağa çıkarıldı; 75-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va558.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
