# VA669 - CVO kaynakca cesitlendi (359. tur); matris v605

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-50 alt-ajan raporu yeniden dogrulandi; uc null/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA668-kanonik-v593.csv'den sifirdan hesaplandi. CVO 95-kaynak katmanindaydi. K13: scratch/k13-va669.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37794528 (2024, Obesity)** | SFO-PVN ER stres | Steatoz azaldi, yeme ayni. |
| **39737892 (2024, Nat Commun)** | BDNF | GLP1/GDF15 devresi. |
| **36752103 (2023, Hypertension)** | OVLT | Muscimol tansiyonu dusurdu. |

Sonuç: farklı kaynak **95 → 98**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4a4f286ffeLK1KtorovoUCzK) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Hipotalamus ve iştah koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null/karsi-yon), O3 TUTTU, O4 TUTTU (sican/fare).

## 6. Dürüst kısıt
Viral ve farmakolojik müdahale deneyseldir, oneri degildir; susuzluk dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA668 | VA669 |
|---|---|---|
| Kenar | 6454 | **6468** (+14) |
| Düğüm | 1986 | **1989** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
503 uygulamanin ardindan rule 7, CVO'yu kan sinyali kapisi anlatisindan cikariyor: ER stresi karocek hasarini yoneti, BDNF nöronlari tokluk sinyalini tasidi ve OVLT tuz basincini belirliyor.

## 9. VA44 → VA669 zinciri
VA44-VA668 -> VA669: CVO kaynaga cikarildi; 95-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va669.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
