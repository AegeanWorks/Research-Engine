# VA445 — FGF21 kaynakça çeşitlendi (134. tur); matris v381

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-12 alt-ajan raporu yeniden doğrulandı; depresyon moderasyonu ve leptin null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA444-kanonik-v369.csv'den sıfırdan hesaplandı. 53-kaynak katmanında **FGF21** vardı (son doğrudan VA432, 50→53). K13: scratch/k13-va445.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42632431 (2026, Exp Gerontol)** | 1433 yaşlı, OGTT FGF21 | Depresyonda şeker ilişkisi zayıfladı. |
| **41665252 (2026, Pediatr Obes)** | 58 obez ergen, karaciğer yağı | FGF21 arttı; leptin/IR ile ilişki yok. |
| **43077167 (2026, J Mol Histol)** | Çocuk MASLD + FGF21 KO | FGF21 baskılanması koruyucu oldu. |

Sonuç: farklı kaynak **53 → 56**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7de6037ffebEheHBAXAdG59O) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/keşif/erratum adaylar elendi.

## 4. Kopru ve sınırlar
İki **DNL**, bir **fruktoz**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (moderasyon/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare/hücre).

## 6. Dürüst kısıt
Kesitsel kohortlar nedensellik kurmaz; genetik müdahale deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA444 | VA445 |
|---|---|---|
| Kenar | 3620 | **3632** (+12) |
| Düğüm | 1314 | **1317** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
278 uygulamanın ardından rule 7, FGF21'i 'karaciğer yağını azaltan hormone' anlatısından çıkarıyor: şeker tercihi ilişkisi ruh haliyle değişiyor, leptin/IR ile ilişkisi yok ve genetik baskılanma koruyucu çıkıyor.

## 9. VA44 → VA445 zinciri
VA44–VA444 → **VA445: FGF21 53→56 kaynağa çıkarıldı; 53-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va445_fgf21_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
