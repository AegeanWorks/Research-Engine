# VA444 — CB1 kaynakça çeşitlendi (133. tur); matris v380

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-12 alt-ajan raporu yeniden doğrulandı; kronik kannabis karşı-yönü ve reseptör null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA443-kanonik-v368.csv'den sıfırdan hesaplandı. 53-kaynak katmanında **CB1** vardı (son doğrudan VA431, 50→53). K13: scratch/k13-va444.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35075659 (2022, Lipids)** | İnsan kannabis kullanımı | DNL indeksi yüksek; CB1 ölçülmedi. |
| **39170117 (2024, Heliyon)** | Prenatal THC sıçan | Karaciğer DNL ve mikrobiyota değişti. |
| **39779372 (2025, J Neurosci)** | VTA grelin + CB1 | CB1 blokajı yeme motivasyonunu azalttı. |

Sonuç: farklı kaynak **53 → 56**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7de83a6ffeGMm0grL0v1XXhF) EPMC core taraması; üç PMID yeniden doğrulandı. CB2/derleme/etanol/yedek adaylar elendi.

## 4. Kopru ve sınırlar
İki **DNL**, iki **iştah**, iki **bagirsak_beyin_ekseni** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan/fare).

## 6. Dürüst kısıt
Kannabis/THC deneyseldir, öneri değil; 2-AG çıkarımı reseptör ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA443 | VA444 |
|---|---|---|
| Kenar | 3605 | **3620** (+15) |
| Düğüm | 1311 | **1314** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
277 uygulamanın ardından rule 7, CB1'i 'blokajla zayıflayan iştah reseptörü' anlatısından çıkarıyor: kronik kannabis lipogenezi artırıyor, prenatal maruziyet nesiller boyu metabolizmayı değiştiriyor ve grelin CB1'i VTA'da yeme motivasyonuna bağlıyor.

## 9. VA44 → VA444 zinciri
VA44–VA443 → **VA444: CB1 53→56 kaynağa çıkarıldı; 53-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va444_cb1_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
