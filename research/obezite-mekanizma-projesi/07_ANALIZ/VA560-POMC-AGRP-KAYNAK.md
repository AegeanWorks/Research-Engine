# VA560 — POMC-AgRP kaynakça çeşitlendi (249. tur); matris v496

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-31 alt-ajan raporu yeniden doğrulandı; Agrp-negatif sürücü ve kurtarma null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA559-kanonik-v484.csv'den sıfırdan hesaplandı. POMC-AgRP 75-kaynak katmanındaydı. K13: scratch/k13-va560.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37201523 (2023, Cell Metab)** | Agrp-negatif NPY | Yeme sürdü, POMC Npy2r şart. |
| **39478220 (2024, Nature)** | BNC2 | AgRP baskılandı, POMC etkisi **minimal**. |
| **21363936 (2011, Endocrinology)** | AgRP KO | POMC eksikliğini **kurtarmadı**. |

Sonuç: farklı kaynak **75 → 78**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6c2b7fdfferZ3FEwrlSMTYWH) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/iştah**, iki **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Chemogenetik ve KO deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA559 | VA560 |
|---|---|---|
| Kenar | 5154 | **5171** (+17) |
| Düğüm | 1659 | **1662** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
394 uygulamanın ardından rule 7, POMC-AgRP'yi 'AgRP iştah, POMC tokluk' anlatısından çıkarıyor: yeme Agrp-negatif hücrelerden geliyor, leptinin hızlı etkisi BNC2 üzerinden AgRP'yi baskılayarak oluyor ve orexijenik geni silmek POMC eksikliğini düzeltmiyor.

## 9. VA44 → VA560 zinciri
VA44–VA559 → **VA560: POMC-AgRP kaynağa çıkarıldı; 75-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va560.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
