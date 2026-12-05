# VA526 — ürik_asit kaynakça çeşitlendi (215. tur); matris v462

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-25 alt-ajan raporu yeniden doğrulandı; renal ve hepatik null'lar ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA525-kanonik-v450.csv'den sıfırdan hesaplandı. ürik_asit 68-kaynak katmanındaydı. K13: scratch/k13-va526.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42096265 (2026, Ann Med)** | Hedefe yönelik ürat | Böbrek faydası **yok**. |
| **41301808 (2025, Biomedicines)** | Dotinurad | Ürat düştü, transaminaz aynı. |
| **42217136 (2026, Inflammopharmacol)** | Febuksostat + metformin | Ürat ve iltihap düştü. |

Sonuç: farklı kaynak **68 → 71**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd718d304ffeApdYXxhfp6ttCD) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**iltihap** köprüsü yalnızca 42217136'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Ürat düşürücü ilaçlar deneyseldir, öneri değil; kohort sonuçları nedensel değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA525 | VA526 |
|---|---|---|
| Kenar | 4750 | **4759** (+9) |
| Düğüm | 1557 | **1560** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
359 uygulamanın ardından rule 7, ürik_asit'i 'düşürülmesi gereken hedef' anlatısından çıkarıyor: hedefe ulaşmak böbrek sonucunu değiştirmiyor, ürat düşüşü karaciğer belirteçlerini iyileştirmiyor ve iltihap düşüşü ilaç kombinasyonuna bağlı.

## 9. VA44 → VA526 zinciri
VA44–VA525 → **VA526: ürik_asit kaynağa çıkarıldı; 68-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va526.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
