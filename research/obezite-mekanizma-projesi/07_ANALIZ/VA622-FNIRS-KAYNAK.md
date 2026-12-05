# VA622 — fNIRS kaynakça çeşitlendi (312. tur); matris v558

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-41 alt-ajan raporu yeniden doğrulandı; davranış/oksijenasyon ayrışmaları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA621-kanonik-v546.csv'den sıfırdan hesaplandı. fNIRS 86-kaynak katmanındaydı. K13: scratch/k13-va622.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34602995 (2021, Front Hum Neurosci)** | Kısa yürüyüş | O2Hb azaldı, performans korundu. |
| **36523435 (2022, Front Neurosci)** | Sakız | Lezzet frontal sinyali değiştirdi. |
| **36961779 (2023, PLoS One)** | Badminton | Stroop iyileşti, fNIRS **null**. |

Sonuç: farklı kaynak **86 → 89**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd659b441ffeDbXJ5u72foYxZw) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**CBF** ve **iştah** kısmi köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Egzersiz ve çiğneme deneyseldir, öneri değil; glukoz düğümü grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA621 | VA622 |
|---|---|---|
| Kenar | 5888 | **5897** (+9) |
| Düğüm | 1845 | **1848** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
456 uygulamanın ardından rule 7, fNIRS'i 'performansın doğrudan göstergesi' anlatısından çıkarıyor: sinyal düşerken bellek korunuyor, lezzet sinyali kaydırıyor ve başarılı egzersizde kortikal sinyal hiç değişmiyor.

## 9. VA44 → VA622 zinciri
VA44–VA621 → **VA622: fNIRS kaynağa çıkarıldı; 86-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va622.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
