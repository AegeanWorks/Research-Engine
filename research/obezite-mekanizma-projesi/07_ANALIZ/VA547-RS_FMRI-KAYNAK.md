# VA547 — RS_fMRI kaynakça çeşitlendi (235. tur); matris v483

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-29 alt-ajan raporu yeniden doğrulandı; ağ null'ları ve cerrahi karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA546-kanonik-v471.csv'den sıfırdan hesaplandı. RS_fMRI 73-kaynak katmanındaydı. K13: scratch/k13-va547.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40596051 (2025, Sci Rep)** | Obezite + IR | Hipokampus ağı, CEN **null**. |
| **37578129 (2023, Brain Connect)** | Habenula | BMI ilişkisi **yok**. |
| **35864386 (2022, Clin Auton Res)** | Tüp mide | İnsula-kaudat FC azaldı. |

Sonuç: farklı kaynak **73 → 76**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6d69677ffexzHO91FDoxxe2N) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**iştah** köprüsü yalnızca 35864386'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel tasarım ve düzeltilmemiş keşif bulguları nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA546 | VA547 |
|---|---|---|
| Kenar | 5014 | **5023** (+9) |
| Düğüm | 1620 | **1623** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
381 uygulamanın ardından rule 7, RS_fMRI'i 'tutarlı obezite imzası' anlatısından çıkarıyor: insülin direnci yalnızca hipokampal topolojiyi izliyor, habenula tamamen null ve kilo kaybı insula bağlantısını artırmak yerine azaltıyor.

## 9. VA44 → VA547 zinciri
VA44–VA546 → **VA547: RS_fMRI kaynağa çıkarıldı; 73-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va547.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
