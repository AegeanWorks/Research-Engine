# VA557 — ürik_asit kaynakça çeşitlendi (245. tur); matris v493

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-31 alt-ajan raporu yeniden doğrulandı; mitofaji koruyuculuğu ve FDR zayıflaması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA556-kanonik-v481.csv'den sıfırdan hesaplandı. ürik_asit 74-kaynak katmanında son düğümdi. K13: scratch/k13-va557.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41391771 (2026, J Biol Chem)** | Mitofaji | PINK1 KD yağı **artırdı**. |
| **40864644 (2025, J Agric Food Chem)** | Pachymik asit | Ferroptoz baskılandı, inhibitör geri çevirdi. |
| **42332440 (2026, Medicine)** | NHANES | Şekerli içecek risk, baklagil **koruma**. |

Sonuç: farklı kaynak **74 → 77**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6c3047affeUH17dre2g7w39x) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iltihap**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre/insan).

## 6. Dürüst kısıt
Bileşik deneyseldir, öneri değil; SSB fruktoz ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA556 | VA557 |
|---|---|---|
| Kenar | 5119 | **5132** (+13) |
| Düğüm | 1650 | **1653** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
391 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun son ürünü' anlatısından çıkarıyor: mitofaji yüksek ürata karşı koruyor, bitki asiti fruktoz nefropatisini ferroptoz üzerinden kesiyor ve besin grupları zıt yönlerde ama FDR sonrası zayıflıyor.

## 9. VA44 → VA557 zinciri
VA44–VA556 → **VA557: ürik_asit kaynağa çıkarıldı; 74-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va557.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
