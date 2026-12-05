# VA605 — fNIRS kaynakça çeşitlendi (293. tur); matris v541

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-39 alt-ajan raporu yeniden doğrulandı; metabolizmadan bağımsız biliş ve oksijenasyon-performans ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA604-kanonik-v529.csv'den sıfırdan hesaplandı. fNIRS 83-kaynak katmanındaydı. K13: scratch/k13-va605.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34250817 (2021, JAHA)** | Liraglutide | Biliş arttı, metabolik **aracı yok**. |
| **33244305 (2020, Front Psychol)** | Ergen egzersiz | Stres etkisi **null**. |
| **42904673 (2026, Nutr Health)** | Kreatin | Oksijenasyon arttı, performans **null**. |

Sonuç: farklı kaynak **83 → 86**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66f6b3bffeZDIOxeXB36rp9Q) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **iştah** kısmi, iki **CBF** kısmi köprü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
İlaç ve takviye deneyseldir, öneri değil; kortikal oksijenasyon iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA604 | VA605 |
|---|---|---|
| Kenar | 5697 | **5707** (+10) |
| Düğüm | 1794 | **1797** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
439 uygulamanın ardından rule 7, fNIRS'i 'metabolik durumu yansıtan sinyal' anlatısından çıkarıyor: GLP-1 bilişi kilo ve glukozdan bağımsız iyileştiriyor, egzersiz stres altında hiçbir etki göstermiyor ve kreatin sinyali yükseltip performansı değiştirmiyor.

## 9. VA44 → VA605 zinciri
VA44–VA604 → **VA605: fNIRS kaynağa çıkarıldı; 83-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va605.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
