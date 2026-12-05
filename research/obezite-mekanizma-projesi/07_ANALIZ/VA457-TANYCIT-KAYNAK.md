# VA457 — tanycit kaynakça çeşitlendi (146. tur); matris v393

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-14 alt-ajan raporu yeniden doğrulandı; fruktoz/leptin null'u her kayıtta ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA456-kanonik-v381.csv'den sıfırdan hesaplandı. 55-kaynak katmanında **tanycit** vardı (son doğrudan VA442, 52→55). K13: scratch/k13-va457.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **21486800 (2011, J Physiol)** | Tanycit ATP glukosensing | ATP ile Ca²⁺ dalgası, fruktoz **yok**. |
| **21297988 (2011, PLoS One)** | MCT1/MCT4 laktat | Glia-nöron laktat köprüsü. |
| **22446882 (2012, Nat Neurosci)** | ME nörojenez | Blokaj kiloyu değiştirdi, leptin **ölçülmedi**. |

Sonuç: farklı kaynak **55 → 58**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7b5c0cdffe5ONs3OKg0hK6pI) EPMC core taraması; üç PMID yeniden doğrulandı. CVO/derleme/kompartman uyuşmazlığı adaylar elendi.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, bir **astrosit**, bir **leptin null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (fruktoz/leptin null'ları), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare III-V).

## 6. Dürüst kısıt
Temel mekanizma çalışmaları deneyseldir, öneri değil; glukoz sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA456 | VA457 |
|---|---|---|
| Kenar | 3785 | **3799** (+14) |
| Düğüm | 1350 | **1353** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
290 uygulamanın ardından rule 7, tanycit'i 'leptin taşıyıcısı' anlatısından çıkarıyor: hücre önce glukozu ATP ile algılıyor, laktatı nörona taşıyor ve diyetle değişen bir nörojenez nişi oluşturuyor — ama fruktoz hiç ölçülmüyor.

## 9. VA44 → VA457 zinciri
VA44–VA456 → **VA457: tanycit 55→58 kaynağa çıkarıldı; 55-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va457_tanycit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
