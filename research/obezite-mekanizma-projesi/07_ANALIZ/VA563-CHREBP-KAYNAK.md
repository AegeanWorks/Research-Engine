# VA563 — ChREBP kaynakça çeşitlendi (250. tur); matris v499

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-32 alt-ajan raporu yeniden doğrulandı; koruyucu ChREBP karşı-yönü ayrı tipte tutuldu, glukoz köprüsü grafiğe eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA562-kanonik-v487.csv'den sıfırdan hesaplandı. ChREBP 76-kaynak katmanındaydı. K13: scratch/k13-va563.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32083759 (2020, Hepatology)** | G6pc KO + shChREBP | ChREBP **korudu**, KD kötüleştirdi. |
| **36402191 (2023, Gastroenterology)** | Kctd17 | Zayıflama KD steatozu düzeltti. |
| **35453816 (2022, Biology)** | Yüksek fruktoz | Böbrek ChREBPβ arttı. |

Sonuç: farklı kaynak **76 → 79**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b8e264ffeitVtYoKvaCsBh5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **DNL**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
Genetik müdahale deneyseldir, öneri değil; mek:glukoz grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA562 | VA563 |
|---|---|---|
| Kenar | 5198 | **5213** (+15) |
| Düğüm | 1668 | **1671** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
397 uygulamanın ardından rule 7, ChREBP'i 'lipogenezi açan faktör' anlatısından çıkarıyor: karaciğerde aktivasyonu yağlı karaciğeri sınırlıyor, obezitede Kctd17 onu stabilize ediyor ve fruktoz böbrekte izoformunu yükseltiyor.

## 9. VA44 → VA563 zinciri
VA44–VA562 → **VA563: ChREBP kaynağa çıkarıldı; 76-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va563.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
