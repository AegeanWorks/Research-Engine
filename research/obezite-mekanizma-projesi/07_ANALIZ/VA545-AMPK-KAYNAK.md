# VA545 — AMPK kaynakça çeşitlendi (237. tur); matris v481

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-29 alt-ajan raporu yeniden doğrulandı; fruktozun AMPK'i baskılaması ve geri-dönüş deneyleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA544-kanonik-v469.csv'den sıfırdan hesaplandı. AMPK 73-kaynak katmanındaydı. K13: scratch/k13-va545.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38280209 (2024, Stem Cells)** | Fruktoz + kemik | pAMPK **baskılandı**. |
| **41843424 (2026, Phytother Res)** | Costunolide | AMPK/ACC1 arttı, inhibitör geri çevirdi. |
| **38028990 (2023, Diabetol Metab Syndr)** | RYGB | ARC Grin3a/AMPK şart. |

Sonuç: farklı kaynak **73 → 76**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6d6bfc9ffeO0tbi7aIMRMzGR) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz**, iki **DNL**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/hücre/sıçan).

## 6. Dürüst kısıt
Bileşik ve cerrahi deneyseldir, öneri değil; DNL doğrudan ölçülmediği kayıtlar var. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA544 | VA545 |
|---|---|---|
| Kenar | 4990 | **5002** (+12) |
| Düğüm | 1614 | **1617** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
378 uygulamanın ardından rule 7, AMPK'i 'enerji açlığının evrensel anahtarı' anlatısından çıkarıyor: fruktoz kemik iliğinde AMPK'i baskılıyor, bitki bileşiği karaciğerde yükseltiyor ve bariyatrik cerrahi etkisini arkuate nükleusta Grin3a üzerinden kuruyor.

## 9. VA44 → VA545 zinciri
VA44–VA544 → **VA545: AMPK kaynağa çıkarıldı; 73-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va545.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
