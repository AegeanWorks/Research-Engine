# VA470 — CVO kaynakça çeşitlendi (159. tur); matris v406

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-16 alt-ajan raporu yeniden doğrulandı; yol karşı-yönü ve metabolik null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA469-kanonik-v394.csv'den sıfırdan hesaplandı. CVO katmanındaydı (son doğrudan VA455). K13: scratch/k13-va470.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **24506870 (2014, Cell Metab)** | Tanycit ERK + leptin | ERK leptini MBH'ye taşıdı. |
| **12684481 (2003, J Neurosci)** | AP GLP-1 yolu | IV etkili, ICV **etkisiz**. |
| **16943565 (2006, J Neurosci)** | OVLT TRPV1 | Susamlik var, metabolik ölçüm yok. |

Sonuç: farklı kaynak **58 → 61**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7984250ffeAnFMd3DqvmUUCg) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **BBB**, bir **tanycit**, bir **leptin**, bir **hipotalamus**, bir **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (yol karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Lezyon/KO deneyseldir, öneri değil; susamlik fruktoz/iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA469 | VA470 |
|---|---|---|
| Kenar | 3970 | **3987** (+17) |
| Düğüm | 1389 | **1392** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
303 uygulamanın ardından rule 7, CVO'yu 'kan-beyin bariyeri dışı sensör' anlatısından çıkarıyor: tanycit ERK leptini içeri taşıyor, GLP-1 yalnızca kan tarafından etki ediyor ve OVLT susamliği metabolik sinyallerden bağımsız ölçülüyor.

## 9. VA44 → VA470 zinciri
VA44–VA469 → **VA470: CVO kaynağa çıkarıldı; 58-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va470.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
