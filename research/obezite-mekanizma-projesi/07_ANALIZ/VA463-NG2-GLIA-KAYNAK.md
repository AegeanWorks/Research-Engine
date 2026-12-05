# VA463 — NG2_glia kaynakça çeşitlendi (152. tur); matris v399

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-15 alt-ajan raporu yeniden doğrulandı; GFAP null'u ve zamanlama karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA462-kanonik-v387.csv'den sıfırdan hesaplandı. NG2_glia katmanındaydı (son doğrudan VA446). K13: scratch/k13-va463.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32048246 (2020, Pharmacol Rep)** | Metformin + kuprizone | NG2 öncüleri arttı AMA GFAP aynı. |
| **29623545 (2018, Mol Neurobiol)** |FABP7 KO |Obezite direnci, leptin yanıtı güçlendi. |
| **36615583 (2023, Molecules)** |T2DM + inme |Yalnızca 21. gün PRE084 işe yaradı. |

Sonuç: farklı kaynak **56 → 59**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7a667adffeXGY6tvg9sVb97W) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/zayıf köprü adaylar elendi.

## 4. Kopru ve sınırlar
**AMPK**, **mikroglia**, **hipotalamus**, **astrosit** ve **leptin** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Metformin/sigma-1 agonisti deneyseldir, öneri değil; OPC sayısı merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA462 | VA463 |
|---|---|---|
| Kenar | 3867 | **3883** (+16) |
| Düğüm | 1368 | **1371** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
296 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarım hücresi' anlatısından çıkarıyor: metformin öncü havuzunu AMPK ile artırıp astrositleri değiştirmiyor, FABP7 kaybı obeziteyi önlüyor ve diyabetik inmede etki ancak geç dönemde görülüyor.

## 9. VA44 → VA463 zinciri
VA44–VA462 → **VA463: NG2_glia kaynağa çıkarıldı; 56-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va463_ng2_glia_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
