# VA577 — fNIRS kaynakça çeşitlendi (263. tur); matris v513

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-34 alt-ajan raporu yeniden doğrulandı; oksijenasyon-biliş karşı-yönü ve DHA null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA576-kanonik-v501.csv'den sıfırdan hesaplandı. fNIRS 77-kaynak katmanındaydı. K13: scratch/k13-va577.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33235219 (2020, Sci Rep)** | Flavanol | Oksijenasyon arttı, yalnız zor görevde. |
| **28025637 (2016, Biomed Res Int)** | 48 saat açlık | O2Hb düştü, esneklik **arttı**. |
| **26867200 (2016, Nutrients)** | DHA | Hiçbir etki **yok**. |

Sonuç: farklı kaynak **77 → 80**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6a4e5a9ffePzK0G9ZEaRZ2Ep) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **CBF** kısmi, bir **iştah** kısmi köprü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Beslenme müdahaleleri deneyseldir, öneri değil; CBF vasküler vekildir, doğru akış ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA576 | VA577 |
|---|---|---|
| Kenar | 5377 | **5386** (+9) |
| Düğüm | 1710 | **1713** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
412 uygulamanın ardından rule 7, fNIRS'i 'daha fazla oksijen daha iyi biliş' anlatısından çıkarıyor: flavanol etkisi yalnız yüksek yükte görünüyor, açlık sinyali düşürürken performansı artırıyor ve DHA altı ayda hiçbir şey değiştirmiyor.

## 9. VA44 → VA577 zinciri
VA44–VA576 → **VA577: fNIRS kaynağa çıkarıldı; 77-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va577.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
