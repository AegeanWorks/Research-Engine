# VA585 — CVO kaynakça çeşitlendi (273. tur); matris v521

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-35 alt-ajan raporu yeniden doğrulandı; kalsitonin karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA584-kanonik-v509.csv'den sıfırdan hesaplandı. CVO 80-kaynak katmanındaydı. K13: scratch/k13-va585.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41031889 (2025, JCI)** | GPIHBP1 | CVO kapillerinde lipid işleme. |
| **40107268 (2025, Neuron)** | TMEM63B | SFO susuzluk sensörü, metabolik **null**. |
| **40609154 (2025, EBioMedicine)** | Amilin reseptörü | Kilo zıt yönlerde. |

Sonuç: farklı kaynak **81 → 84**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69abe14ffeCqIuRnbhbaCd65) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**BBB/tanycit/hipotalamus** ve **iştah** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Genetik KO ve peptit deneyseldir, öneri değil; susuzluk iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA584 | VA585 |
|---|---|---|
| Kenar | 5470 | **5485** (+15) |
| Düğüm | 1734 | **1737** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
419 uygulamanın ardından rule 7, CVO'yu 'sadece leptinin kapısı' anlatısından çıkarıyor: kapiller lipid işleme ortak noktada, osmotik sensör susuzluğu sürüyor ve area postrema amilin reseptörleri aynı ilaç ailesinde zıt kilo sonuçları veriyor.

## 9. VA44 → VA585 zinciri
VA44–VA584 → **VA585: CVO kaynağa çıkarıldı; 80-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va585.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
