# VA606 — tanycit kaynakça çeşitlendi (294. tur); matris v542

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-39 alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu, glukoz köprüsü eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA605-kanonik-v530.csv'den sıfırdan hesaplandı. tanycit 83-kaynak katmanındaydı. K13: scratch/k13-va606.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29107294 (2017, Mol Metab)** | Umami reseptörü | Amino asit Ca/ATP sinyali. |
| **30534054 (2018, Front Cell Neurosci)** | Cx43 | Bağlantı kaybı proliferasyonu **azalttı**. |
| **34049878 (2021, Sci Adv)** | NFI KO | Nörogenezi **arttı**. |

Sonuç: farklı kaynak **83 → 86**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66f4c0cffe3oi8wzco53TpLU) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **astrosit** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Genetic ve farmakolojik müdahale deneyseldir, öneri değil; mek:glukoz grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA605 | VA606 |
|---|---|---|
| Kenar | 5707 | **5724** (+17) |
| Düğüm | 1797 | **1800** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
440 uygulamanın ardından rule 7, tanycit'i 'sadece glukoz sensörü' anlatısından çıkarıyor: amino asitleri de algılıyor, gap junction ağı proliferasyonu taşıyor ve NFI baskısını kaldırmak nörogenezi açıyor.

## 9. VA44 → VA606 zinciri
VA44–VA605 → **VA606: tanycit kaynağa çıkarıldı; 83-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va606.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
