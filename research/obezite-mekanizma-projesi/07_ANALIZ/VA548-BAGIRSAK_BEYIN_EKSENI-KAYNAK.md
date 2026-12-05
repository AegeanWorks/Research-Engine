# VA548 — bagirsak_beyin_ekseni kaynakça çeşitlendi (236. tur); matris v484

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-29 alt-ajan raporu yeniden doğrulandı; vagal dal null'u ve uzun-dönem denge null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA547-kanonik-v472.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 73-kaynak katmanındaydı. K13: scratch/k13-va548.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26470787 (2016, Diabetes)** | Vagal GLP-1R KD | Öğün büyüdü, denge aynı. |
| **29101261 (2018, Gut)** | Butirat | NPY baskılandı, vagotomi **null**. |
| **21849636 (2011, AJP Reg)** | Hepatik dal | Gerekli **değil**. |

Sonuç: farklı kaynak **73 → 76**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6d67ec2ffecLYQTkVY7QwNLp) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
Vagotomi ve KD deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA547 | VA548 |
|---|---|---|
| Kenar | 5023 | **5034** (+11) |
| Düğüm | 1623 | **1626** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
382 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'GLP-1 tek yönlü tokluk yolu' anlatısından çıkarıyor: reseptör kaybı öğünü büyütüp uzun dönem dengede kalıyor, butirat hipotalamik NPY'yi yalnızca vagus sağlamken baskılıyor ve hepatik dalın rolü null çıkıyor.

## 9. VA44 → VA548 zinciri
VA44–VA547 → **VA548: bagirsak_beyin_ekseni kaynağa çıkarıldı; 73-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va548.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
