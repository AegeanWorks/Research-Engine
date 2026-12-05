# VA480 — ChREBP kaynakça çeşitlendi (169. tur); matris v416

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-18 alt-ajan raporu yeniden doğrulandı; AMPK null'u ve koruyucu karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA479-kanonik-v404.csv'den sıfırdan hesaplandı. ChREBP 60-kaynak katmanındaydı. K13: scratch/k13-va480.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **16873678 (2006, Diabetes)** | Karaciğer ChREBP KD | Steatoz düzeldi, fruktoz ölçülmedi. |
| **16184193 (2005, JCI)** | PUFA + ChREBP | AMPK aracı **değil**. |
| **22466288 (2012, Nature)** | Adipoz ChREBP-beta | İnsülin duyarlılığıyla ilişkili. |

Sonuç: farklı kaynak **60 → 63**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7731f40ffeiTlykKMEZB111W) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **DNL** köprüsü, bir **AMPK null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik ve diyet müdahaleleri deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA479 | VA480 |
|---|---|---|
| Kenar | 4106 | **4121** (+15) |
| Düğüm | 1419 | **1422** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
313 uygulamanın ardından rule 7, ChREBP'i 'fruktozun yağ Sent兹转录因子' anlatısından çıkarıyor: kaybı steatozu düzeltiyor, PUFA AMPK'den bağımsız baskılıyor ve adipoz izoform insan insülin duyarlılığını öngörüyor.

## 9. VA44 → VA480 zinciri
VA44–VA479 → **VA480: ChREBP kaynağa çıkarıldı; 60-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va480.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
