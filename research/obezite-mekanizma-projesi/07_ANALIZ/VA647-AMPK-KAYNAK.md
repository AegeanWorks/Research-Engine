# VA647 — AMPK kaynakça çeşitlendi (338. tur); matris v583

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-46 alt-ajan raporu yeniden doğrulandı; üç null kaydı açıkça MEASUREMENT_ABSENT olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA646-kanonik-v571.csv'den sıfırdan hesaplandı. AMPK 91-kaynak katmanındaydı. K13: scratch/k13-va647.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42630882 (2026, Front Pharmacol)** | Wogonoside | AMPK arttı, DNL düştü. |
| **42902859 (2026, Chem Biodivers)** | Metformin + flavone | SREBP1c/SCD1 değişti. |
| **41961587 (2026, J Med Food)** | Kahve posası | AMPK oranı değişti. |

Sonuç: farklı kaynak **91 → 94**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd52ddcf0ffeUApUFPTtja5khL) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz**, üç **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (MEASUREMENT_ABSENT), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Bileşikler deneyseldir, öneri değil; AMPK nedenselliği KO/inhibitör ile gösterilmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA646 | VA647 |
|---|---|---|
| Kenar | 6198 | **6215** (+17) |
| Düğüm | 1920 | **1923** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
481 uygulamanın ardından rule 7, AMPK'i 'doğrudan manipüle edilen hedef' anlatısından çıkarıyor: üç kayıtta da sinyal ölçülüyor ama nedensellik kurulmuyor ve hipotalamus/fruktoz/leptin kombinasyonu hiçbirinde yok.

## 9. VA44 → VA647 zinciri
VA44–VA646 → **VA647: AMPK kaynağa çıkarıldı; 91-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va647.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
