# VA603 — bagirsak_beyin_ekseni kaynakça çeşitlendi (290. tur); matris v539

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-38 alt-ajan raporu yeniden doğrulandı; üç iç null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA602-kanonik-v527.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 83-kaynak katmanındaydı. K13: scratch/k13-va603.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39988008 (2025, Brain Behav Immun)** | Mühendis probiyotik | Doğal suş **null**. |
| **38801155 (2024, BioFactors)** | L. reuteri | Hippokamp korundu, mikrobiyota **null**. |
| **40335161 (2025, Gut)** | Aralıklı açlık | Biliş kilodan **bağımsız** iyileşti. |

Sonuç: farklı kaynak **83 → 86**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd67d3dbcffeVGFT9gYYANIguU) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **fruktoz**, üç **iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (üç null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
Probiyotik ve diyet deneyseldir, öneri değil; GLP-1/vagus ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA602 | VA603 |
|---|---|---|
| Kenar | 5671 | **5687** (+16) |
| Düğüm | 1788 | **1791** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
437 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'probiyotik her zaman faydalıdır' anlatısından çıkarıyor: etki mühendislikle geliyor, mikrobiyota düzelmeden iltihap azalıyor ve açlıkta biliş kilo kaybından fazlasını yansıtıyor.

## 9. VA44 → VA603 zinciri
VA44–VA602 → **VA603: bagirsak_beyin_ekseni kaynağa çıkarıldı; 83-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va603.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
