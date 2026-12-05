# VA556 — fNIRS kaynakça çeşitlendi (244. tur); matris v492

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-30 alt-ajan raporu yeniden doğrulandı; oksijenasyon-biliş karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA555-kanonik-v480.csv'den sıfırdan hesaplandı. fNIRS 74-kaynak katmanındaydı. K13: scratch/k13-va556.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42425177 (2026, Behav Brain Res)** | Direnç egzersizi | O2Hb arttı, performans **null**. |
| **42471308 (2026, Transl Psychiatry)** | Aerobik egzersiz | İyileşme, aktivite **azaldı**. |
| **43083249 (2026, J Intell)** | Okul öncesi | Uyandırmaperformansla **ters**. |

Sonuç: farklı kaynak **74 → 77**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6ccdeccffegcyJg3WWFJKlsR) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen CBF/iştah/gıda-cue köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Egzersiz deneyseldir, öneri değil; kortikal oksijenasyon iştah veya fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA555 | VA556 |
|---|---|---|
| Kenar | 5112 | **5119** (+7) |
| Düğüm | 1647 | **1650** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
390 uygulamanın ardından rule 7, fNIRS'i 'daha fazla aktivasyon daha iyi performans' anlatısından çıkarıyor: oksijenasyon plato yapıyor, depresyonda iyileşme frontal aktivite azalmasıyla geliyor ve çocuklarda dikkat aktivasyonu performansla ters ilişkili.

## 9. VA44 → VA556 zinciri
VA44–VA555 → **VA556: fNIRS kaynağa çıkarıldı; 74-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va556.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
