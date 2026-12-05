# VA530 — ChREBP kaynakça çeşitlendi (219. tur); matris v466

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-26 alt-ajan raporu yeniden doğrulandı; lipidten bağımsız koruyucu karşı-yön ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA529-kanonik-v454.csv'den sıfırdan hesaplandı. ChREBP 70-kaynak katmanındaydı. K13: scratch/k13-va530.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38782732 (2024, Biosci Biotechnol Biochem)** | Tkfc promotörü | ChREBP+HNF4α bağımlı. |
| **39501326 (2024, Lipids Health Dis)** | HIIT + D3 | ChREBP-β düştü. |
| **40548862 (2025, Adv Sci)** | ChREBPα | Lipidsiz fibrozu baskıladı. |

Sonuç: farklı kaynak **70 → 73**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd70c8b94ffef2IdAf5DklFMVd) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz**, **DNL**, **AMPK** köprüleri ve bir DNL null'u.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
Diyet ve egzersiz deneyseldir, öneri değil; insan karaciğer dokusu merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA529 | VA530 |
|---|---|---|
| Kenar | 4794 | **4805** (+11) |
| Düğüm | 1569 | **1572** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
363 uygulamanın ardından rule 7, ChREBP'i 'fruktozlu lipogenez faktörü' anlatısından çıkarıyor: TKFC promoterini HNF4α ile açıyor, egzersiz onu baskılıyor ve alternatif izoform yağ değiştirmeden fibrozu önlüyor.

## 9. VA44 → VA530 zinciri
VA44–VA529 → **VA530: ChREBP kaynağa çıkarıldı; 70-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va530.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
