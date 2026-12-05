# VA632 — AMPK kaynakça çeşitlendi (323. tur); matris v568

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-43 alt-ajan raporu yeniden doğrulandı; AMPK baskısının geri-dönüşü ve obezitede yüksek sinyal karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA631-kanonik-v556.csv'den sıfırdan hesaplandı. AMPK 88-kaynak katmanındaydı. K13: scratch/k13-va632.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42756648 (2026, Biochem Biophys Rep)** | Bakır | AMPKα1 susturuldu, KD düzeltti. |
| **42617521 (2026, Phytomedicine)** | Korosolik asit | AMPK-ACC1/Scd1 baskılandı. |
| **39924659 (2025, Nutr Neurosci)** | Olanzapin | Hipotalamik pAMPK **yükseldi**. |

Sonuç: farklı kaynak **88 → 91**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd63f0d96ffexYBu2tZhpp456z) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre/sıçan).

## 6. Dürüst kısıt
Bileşik ve genetik müdahale deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA631 | VA632 |
|---|---|---|
| Kenar | 6011 | **6022** (+11) |
| Düğüm | 1875 | **1878** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
466 uygulamanın ardından rule 7, AMPK'i 'düşük olduğunda sorun' anlatısından çıkarıyor: karaciğerde bakır onu kapatıyor, bitki asiti açıyor ve obezite ilacı hipotalamusta yükseltiyor — yön bağlamdan geliyor.

## 9. VA44 → VA632 zinciri
VA44–VA631 → **VA632: AMPK kaynağa çıkarıldı; 88-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va632.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
