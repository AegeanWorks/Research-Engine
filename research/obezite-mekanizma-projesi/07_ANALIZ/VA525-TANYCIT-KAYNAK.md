# VA525 — tanycit kaynakça çeşitlendi (214. tur); matris v461

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-25 alt-ajan raporu yeniden doğrulandı; GK karşı-yönü ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA524-kanonik-v449.csv'den sıfırdan hesaplandı. tanycit 68-kaynak katmanındaydı. K13: scratch/k13-va525.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **15111491 (2004, Diabetes)** | 3V alloksan | GK arttı, işlev düştü. |
| **38069840 (2024, JCBFM)** | Palmitat PP2Ac | Sitokinler LB100 ile durdu. |
| **42881274 (2026, Nat Metab)** | IRF7 | Dişi döngüsel, erkek **sabit**. |

Sonuç: farklı kaynak **68 → 71**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7190eafffeQ3SIU8MA2ydKF0) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **BBB**, bir **CVO/astrosit** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/insan).

## 6. Dürüst kısıt
Alloksan ve inhibitör deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA524 | VA525 |
|---|---|---|
| Kenar | 4734 | **4750** (+16) |
| Düğüm | 1554 | **1557** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
358 uygulamanın ardından rule 7, tanycit'i 'glukoz sensörü' anlatısından çıkarıyor: hücre kaybı işlevi bozup ifadeyi artırıyor, yağ asidi sitokin üretimini PP2Ac ile sürüyor ve bağışıklık yanıtı östrojen döngüsüne bağlı.

## 9. VA44 → VA525 zinciri
VA44–VA524 → **VA525: tanycit kaynağa çıkarıldı; 68-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va525.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
