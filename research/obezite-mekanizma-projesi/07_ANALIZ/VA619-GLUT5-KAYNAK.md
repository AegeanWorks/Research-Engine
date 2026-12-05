# VA619 — GLUT5 kaynakça çeşitlendi (309. tur); matris v555

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-41 alt-ajan raporu yeniden doğrulandı; PFKFB3 freni ve türler arası karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA618-kanonik-v543.csv'den sıfırdan hesaplandı. GLUT5 86-kaynak katmanındaydı. K13: scratch/k13-va619.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37201952 (2023, AJRCMB)** | PFKFB3 KO | GLUT5 **arttı**, fruktoz kullanımı arttı. |
| **39824341 (2025, Neuroscience)** | Gansu zokor | Fruktoz sinapsı destekledi. |
| **36500626 (2022, Molecules)** | FDF-PET | İltihapta erken tutulum, yoğunluk **çıkarıldı**. |

Sonuç: farklı kaynak **86 → 89**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd65a3dc3ffe0vrtTK6ILkEJoj) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **KHK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/kemirgen/sıçan).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, öneri değil; PET izleyicisi GLUT5 yoğunluğunu doğrudan ölçmez. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA618 | VA619 |
|---|---|---|
| Kenar | 5856 | **5867** (+11) |
| Düğüm | 1836 | **1839** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
453 uygulamanın ardından rule 7, GLUT5'i 'fruktozu içeri sokan tek kapı' anlatısından çıkarıyor: hücre onu baskılayan bir frenle de düzenliyor, yeraltı kemirgeninde aynı yük faydalı olabiliyor ve PET sinyali taşıyıcıyı yalnızca dolaylı gösteriyor.

## 9. VA44 → VA619 zinciri
VA44–VA618 → **VA619: GLUT5 kaynağa çıkarıldı; 86-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va619.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
