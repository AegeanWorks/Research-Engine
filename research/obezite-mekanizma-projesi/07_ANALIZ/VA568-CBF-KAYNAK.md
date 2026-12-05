# VA568 — CBF kaynakça çeşitlendi (254. tur); matris v504

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-32 alt-ajan raporu yeniden doğrulandı; akış/compliance ayrımı ve glukoz eşleşmesi null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA567-kanonik-v492.csv'den sıfırdan hesaplandı. CBF 77-kaynak katmanındaydı. K13: scratch/k13-va568.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42890125 (2026, Front Neurol)** | T2DM + ASL | Hipokampal akış düştü, bazal ganglion **null**. |
| **39584591 (2025, AJP Heart)** | İnsülin | Compliance düştü, akış **null**. |
| **41355185 (2026, JCBFM)** | İnsan | Glukoz ekstraksiyonu sabit kaldı. |

Sonuç: farklı kaynak **77 → 80**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b84da3ffe6FFHumhf9HI3BT) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipokampus/RS_fMRI** köprüsü yalnızca 42890125'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
TCD ve arteriyovenöz örnekleme dolaylı ölçümdür; glukoz sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA567 | VA568 |
|---|---|---|
| Kenar | 5257 | **5265** (+8) |
| Düğüm | 1683 | **1686** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
402 uygulamanın ardından rule 7, CBF'i 'beyin kan akışı her şeyi belirler' anlatısından çıkarıyor: diyabet bölgesel akış kaybı bazal gangliyonda görülmüyor, insülin akışı değil damar uyumunu değiştiriyor ve iki kat değişen akışa rağmen glukoz ekstraksiyonu sabit kalıyor.

## 9. VA44 → VA568 zinciri
VA44–VA567 → **VA568: CBF kaynağa çıkarıldı; 77-kaynak katmanında 9 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va568.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
