# VA633 — CBF kaynakça çeşitlendi (324. tur); matris v569

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-43 alt-ajan raporu yeniden doğrulandı; akış/metabolizma ayrışmaları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA632-kanonik-v557.csv'den sıfırdan hesaplandı. CBF 88-kaynak katmanındaydı. K13: scratch/k13-va633.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40590838 (2025, JCBFM)** | Hiperglisemi | Metabolizma arttı, akış **null**. |
| **33674408 (2021, Diabetes)** | RYGB | Akış arttı, FDG **azaldı**. |
| **43050355 (2026, Exp Physiol)** | İntermittan hipoksi | Performans akıştan **bağımsız**. |

Sonuç: farklı kaynak **88 → 91**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd63ee1adffe0qj6H7DSYkBV66) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **PET**, bir **fNIRS** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
PET ve ultrason vekil ölçümlerdir, fruktoz ölçülmedi; BOLD null kontrol olarak kullanıldı. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA632 | VA633 |
|---|---|---|
| Kenar | 6022 | **6032** (+10) |
| Düğüm | 1878 | **1881** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
467 uygulamanın ardından rule 7, CBF'i 'beyin enerjisinin göstergesi' anlatısından çıkarıyor: glukoz kullanımı akış değişmeden artıyor, cerrahi ikisini zıt yöne çekiyor ve hipoksi performansı akıştan bağımsız iyileştiriyor.

## 9. VA44 → VA633 zinciri
VA44–VA632 → **VA633: CBF kaynağa çıkarıldı; 88-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va633.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
