# VA464 — fNIRS kaynakça çeşitlendi (153. tur); matris v400

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-15 alt-ajan raporu yeniden doğrulandı; periferik null ve kompansatuar karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA463-kanonik-v388.csv'den sıfırdan hesaplandı. fNIRS katmanındaydı (son doğrudan VA448). K13: scratch/k13-va464.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35738424 (2022, Physiol Behav)**** |Egzersiz + gıda-cue |İştah ve PFC oksijenasyonu arttı. |
| **42118778 (2026, PLoS One)**** |Karbonhidrat ağız yıkama |PFC arttı AMA periferik değişmedi. |
| **42533283 (2026, Eur J Sport Sci)**** |Motivasyonel ipuçları |HbO2 **azaldı**, öznel durum iyileşti. |

Sonuç: farklı kaynak **56 → 59**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7a62c79ffeJoRwk3Pu5cfsvk) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/protokol/fMRI adaylar elendi.

## 4. Kopru ve sınırlar
Bir **fMRI_food_cue**, üç **iştah**, iki **CBF** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Egzersiz/ağız yıkama deneyseldir, öneri değil; HbO2 doğrudan kan akımı ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA463 | VA464 |
|---|---|---|
| Kenar | 3883 | **3896** (+13) |
| Düğüm | 1371 | **1374** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
297 uygulamanın ardından rule 7, fNIRS'i 'daha yüksek oksijenasyon = daha iyi performans' anlatısından çıkarıyor: egzersiz gıda ödülünü artırıyor, ağız yıkaması periferik değişim olmadan kortikal sinyal veriyor ve motivasyonel ipuçları oksijenasyonu düşürüp öznel durumu iyileştiriyor.

## 9. VA44 → VA464 zinciri
VA44–VA463 → **VA464: fNIRS kaynağa çıkarıldı; 56-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va464_fnirs_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
