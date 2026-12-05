# VA478 — fNIRS kaynakça çeşitlendi (167. tur); matris v414

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-17 alt-ajan raporu yeniden doğrulandı; biliş/oksijenasyon ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA477-kanonik-v402.csv'den sıfırdan hesaplandı. fNIRS katmanındaydı (son doğrudan VA464). K13: scratch/k13-va478.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37333536 (2023, Front Public Health)** | T2DM egzersiz | HbO2 arttı AMA biliş **aynı**. |
| **37014456 (2023, Acta Diabetol)** | Yoga + n-back | PFC oksijenasyonu WM ile birlikte arttı. |
| **41350316 (2025, Sci Rep)** | Çocuk, kısa egzersiz | Davranış düzeldi, fNIRS ilişkisi **yok**. |

Sonuç: farklı kaynak **59 → 62**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd78886b7ffeVwZRYt90SPHoKA) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **CBF** köprüsü (kortikal hemodinamik vekil).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Egzersiz/yoga deneyseldir, öneri değil; HbO2 doğrudan kan akımı ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA477 | VA478 |
|---|---|---|
| Kenar | 4078 | **4089** (+11) |
| Düğüm | 1413 | **1416** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
311 uygulamanın ardından rule 7, fNIRS'i 'oksijenasyon-biliş eşleşmesi' anlatısından çıkarıyor: egzersiz oksijenasyonu biliş olmadan artırıyor, yoga ikisini eşleştiriyor ve kısa egzersiz davranışı fNIRS olmadan düzeltiyor.

## 9. VA44 → VA478 zinciri
VA44–VA477 → **VA478: fNIRS kaynağa çıkarıldı; 59-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va478.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
