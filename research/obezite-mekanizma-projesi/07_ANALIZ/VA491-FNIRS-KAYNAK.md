# VA491 — fNIRS kaynakça çeşitlendi (180. tur); matris v427

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-20 alt-ajan raporu yeniden doğrulandı; grafikteki 42642885 ayıklandı, karşı-yönler ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA490-kanonik-v415.csv'den sıfırdan hesaplandı. fNIRS 62-kaynak katmanındaydı. K13: scratch/k13-va491.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42986636 (2026, JAMA Otolaryngol)** | Uyku apnesi, çocuk | Aktivasyon arttı AMA EF kötü. |
| **42046231 (2026, Med Sci Sports)** | 24-saat hareket | Egzersiz yanıtı profillere **aynı**. |
| **42359312 (2026, Front Psychol)** | Çeviklik vs kuvvet | Performans arttı, aktivasyon azaldı. |

Sonuç: farklı kaynak **62 → 65**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7636441ffeXLMbJX8sY20SMT) EPMC core taraması; 42642885 grafikte olduğu için çıkarıldı, üç yeni PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **CBF** köprüsü (kortikal hemodinamik vekil).

## 5. K13 sonucu
Ö1 TUTTU (bir aday ayıklandı), Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Egzersiz programları deneyseldir, öneri değil; HbO2 doğrudan kan akımı ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA490 | VA491 |
|---|---|---|
| Kenar | 4279 | **4290** (+11) |
| Düğüm | 1452 | **1455** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
324 uygulamanın ardından rule 7, fNIRS'i 'aktivasyon-arttıkça biliş artar' anlatısından çıkarıyor: çocukluk apnesinde aktivasyon kötü bilişle birlikte artıyor, hareket profilleri yanıtı ayırt etmiyor ve antrenman daha az aktivasyonla daha iyi performans veriyor.

## 9. VA44 → VA491 zinciri
VA44–VA490 → **VA491: fNIRS kaynağa çıkarıldı; 62-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va491.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
