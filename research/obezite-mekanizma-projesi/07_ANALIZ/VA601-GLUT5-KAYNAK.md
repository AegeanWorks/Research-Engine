# VA601 — GLUT5 kaynakça çeşitlendi (289. tur); matris v537

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-38 alt-ajan raporu yeniden doğrulandı; lümen teması null'u ve şeker özgüllüğü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA600-kanonik-v525.csv'den sıfırdan hesaplandı. GLUT5 83-kaynak katmanındaydı. K13: scratch/k13-va601.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29531835 (2018, Cell Death Discov)** | Akciğer CA | GLUT5 bağımlılığı, kötü prognoz. |
| **8048533 (1994, AJP)** | Şeker özgüllüğü | Lümen teması **şart**. |
| **11804845 (2002, AJP Gastro)** | Diyabetik duodenum | GLUT5 kat kat arttı. |

Sonuç: farklı kaynak **83 → 86**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd67d96faffeC7dIL9Bd1RMq37) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Tümör ve hayvan modelleri deneyseldir, öneri değil; fruktoz akışı doğrudan ölçülmeyen kayıtlar var. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA600 | VA601 |
|---|---|---|
| Kenar | 5644 | **5657** (+13) |
| Düğüm | 1782 | **1785** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
435 uygulamanın ardından rule 7, GLUT5'i 'her fruktoz diyetinde artan taşıyıcı' anlatısından çıkarıyor: akciğer kanserinde bağımlılık yaratıyor, bağırsakta yalnızca lümen fruktozuyla uyarılıyor ve diyabetik insan bağırsağında yapısal olarak yükseliyor.

## 9. VA44 → VA601 zinciri
VA44–VA600 → **VA601: GLUT5 kaynağa çıkarıldı; 83-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va601.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
