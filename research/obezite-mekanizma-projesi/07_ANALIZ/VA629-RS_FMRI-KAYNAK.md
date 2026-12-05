# VA629 — RS_fMRI kaynakça çeşitlendi (320. tur); matris v565

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-43 alt-ajan raporu yeniden doğrulandı; hipotalamik hipobağlantı ve cerrahi null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA628-kanonik-v553.csv'den sıfırdan hesaplandı. RS_fMRI 87-kaynak katmanındaydı. K13: scratch/k13-va629.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37480977 (2024, Biol Psychiatry)** | Habenuła | Obezitede bağlantı **zayıf**, cerrahi düzeltti. |
| **33615220 (2021, Brain Commun)** | Ödül ağı | Bağlantı arttı, leptin **azaldı**. |
| **34432350 (2021, Hum Brain Mapp)** | Bariyatrik | Önceden kayıtlı **null**. |

Sonuç: farklı kaynak **87 → 90**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd641c0bdffeABKSM2mk00knfd) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus/iştah** köprüleri 37480977'de, iştah 33615220'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve cerrahi kohortlar, fruktoz ölçülmedi; bağlantı nedensellik değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA628 | VA629 |
|---|---|---|
| Kenar | 5976 | **5984** (+8) |
| Düğüm | 1866 | **1869** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
463 uygulamanın ardından rule 7, RS_fMRI'i 'obezitede ödül devresi aşırı bağlanır' anlatısından çıkarıyor: habenuła hipotalamusa daha zayıf bağlanıyor, ödül bağlantısı leptin düşerken artıyor ve cerrahi ölçülebilir bir FC değişimi yaratmıyor.

## 9. VA44 → VA629 zinciri
VA44–VA628 → **VA629: RS_fMRI kaynağa çıkarıldı; 87-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va629.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
