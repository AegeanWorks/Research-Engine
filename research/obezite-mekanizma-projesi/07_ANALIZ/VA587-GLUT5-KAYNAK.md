# VA587 — GLUT5 kaynakça çeşitlendi (277. tur); matris v523

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-36 alt-ajan raporu yeniden doğrulandı; yüksek yağlı diyetin GLUT5'i düşürmesi karşı-yön olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA586-kanonik-v511.csv'den sıfırdan hesaplandı. GLUT5 80-kaynak katmanındaydı. K13: scratch/k13-va587.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31243309 (2019, Sci Rep)** | LXR | GLUT5 promotörü ve proteini arttı. |
| **37062501 (2023, Eur J Pharmacol)** | SNAI1/2 | SLC2A5 baskılandı. |
| **35565929 (2022, Nutrients)** | İnsan jejunum | HFD GLUT5'i **azalttı**. |

Sonuç: farklı kaynak **80 → 83**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69169c7ffe3z7a9Cs0jsHzIj) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/hücre/insan).

## 6. Dürüst kısıt
Diyet ve ilaç deneyseldir, öneri değil; kanser hücresi merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA586 | VA587 |
|---|---|---|
| Kenar | 5492 | **5501** (+9) |
| Düğüm | 1740 | **1743** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
421 uygulamanın ardından rule 7, GLUT5'i 'sabit fruktoz kapısı' anlatısından çıkarıyor: LXR tarafından açılıyor, tümörde SNAI tarafından kapatılıyor ve insan bağırsağında yüksek yağlı diyet taşıyıcıyı azaltıyor.

## 9. VA44 → VA587 zinciri
VA44–VA586 → **VA587: GLUT5 kaynağa çıkarıldı; 80-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va587.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
