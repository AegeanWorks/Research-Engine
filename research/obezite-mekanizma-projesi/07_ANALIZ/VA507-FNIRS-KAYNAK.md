# VA507 — fNIRS kaynakça çeşitlendi (196. tur); matris v443

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-22 alt-ajan raporu yeniden doğrulandı; online/offline ters-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA506-kanonik-v431.csv'den sıfırdan hesaplandı. fNIRS 65-kaynak katmanındaydı. K13: scratch/k13-va507.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37871494 (2023, Clin Neurophysiol)** | Yeme bozukluğu NF | Online iyi, offline kötü. |
| **30385816 (2018, Sci Rep)** | Sevilen tat | PFC oksijenasyonu azaldı. |
| **36981579 (2023, Healthcare)** | Obezite + egzersiz | Oksijenasyon düşük. |

Sonuç: farklı kaynak **65 → 68**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7408a1bffe1ISpmD46Z2J7t5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iştah**, bir **CBF** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Neurofeedback ve tat testi deneyseldir, öneri değil; NIRS oksijenasyonu doğrudan akım ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA506 | VA507 |
|---|---|---|
| Kenar | 4499 | **4510** (+11) |
| Düğüm | 1500 | **1503** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
340 uygulamanın ardından rule 7, fNIRS'i 'bilinçli kontrol PFC sinyalini artırır' anlatısından çıkarıyor: başarılı anlık regülasyon sonraki performansı kötüleştiriyor, sevilen tat sinyali düşürüyor ve obezite egzersizde daha az oksijenasyon veriyor.

## 9. VA44 → VA507 zinciri
VA44–VA506 → **VA507: fNIRS kaynağa çıkarıldı; 65-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va507.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
