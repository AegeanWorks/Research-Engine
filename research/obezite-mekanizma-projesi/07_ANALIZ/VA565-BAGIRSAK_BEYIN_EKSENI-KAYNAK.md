# VA565 — bagirsak_beyin_ekseni kaynakça çeşitlendi (252. tur); matris v501

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-32 alt-ajan raporu yeniden doğrulandı; enerji düzeyi null'u ve probiyotik karşı-yönü ayrı tiplerle tutuldu, GLP-1 köprüsü grafiğe eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA564-kanonik-v489.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 76-kaynak katmanındaydı. K13: scratch/k13-va565.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42164875 (2026, Environ Health)** | Karbon noktalar | SCFA/GLP-1 ile iştah azaldı. |
| **43047525 (2026, Front Microbiol)** | Betain | Etki yalnız düşük NE'de, diğerleri **null**. |
| **43004621 (2026, Adv Sci)** | B. licheniformis | Biliş **kötüleşti**, iltihap arttı. |

Sonuç: farklı kaynak **76 → 79**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b8a38affeWA2NGJTxJ65q0u) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **hipotalamus/iştah**, iki **iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/domuz).

## 6. Dürüst kısıt
Diyet ve partikül uygulamaları deneyseldir, öneri değil; mek:GLP-1 grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA564 | VA565 |
|---|---|---|
| Kenar | 5223 | **5238** (+15) |
| Düğüm | 1674 | **1677** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
399 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'mikrobiyota her zaman faydalıdır' anlatısından çıkarıyor: gıda kaynaklı parçacıklar iştahı baskılıyor, betain yalnızca enerji açığında çalışıyor ve bir probiyotik bilişi kötüleştirebiliyor.

## 9. VA44 → VA565 zinciri
VA44–VA564 → **VA565: bagirsak_beyin_ekseni kaynağa çıkarıldı; 76-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va565.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
