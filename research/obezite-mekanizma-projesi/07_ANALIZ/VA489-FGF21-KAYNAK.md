# VA489 — FGF21 kaynakça çeşitlendi (178. tur); matris v425

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-19 alt-ajan raporu yeniden doğrulandı; direnç ve KO karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA488-kanonik-v413.csv'den sıfırdan hesaplandı. FGF21 62-kaynak katmanındaydı. K13: scratch/k13-va489.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36373585 (2022, Food Funct)** | Fruktoz +NR | FGF21 direnci düzeldi. |
| **41516073 (2025, IJMS)** | Karaciğer FGF21 KO | Glukoz iyileşti, dolaşım aynı. |
| **40050437 (2025, Nat Metab)** | İnsan protein kısıtı | FGF21 ve enerji ihtiyacı arttı. |

Sonuç: farklı kaynak **62 → 65**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76a52e5ffedBgZDhlvHWG7Oy) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
NR ve diyet müdahaleleri deneyseldir, öneri değil; dolaşımdaki hormone merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA488 | VA489 |
|---|---|---|
| Kenar | 4249 | **4263** (+14) |
| Düğüm | 1446 | **1449** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
322 uygulamanın ardından rule 7, FGF21'i 'yükselmesi iyi' anlatısından çıkarıyor: yüksek hormone direnç eşliğinde geliyor, kaybı faydalı olabiliyor ve insan enerji dengesiyle birlikte yükseliyor.

## 9. VA44 → VA489 zinciri
VA44–VA488 → **VA489: FGF21 kaynağa çıkarıldı; 62-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va489.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
