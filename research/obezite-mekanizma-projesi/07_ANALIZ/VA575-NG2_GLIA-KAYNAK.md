# VA575 — NG2_glia kaynakça çeşitlendi (268. tur); matris v511

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-34 alt-ajan raporu yeniden doğrulandı; miyelin bağımsızlık ve yaşa bağlı zıt etki ayrı tiplerle tutuldu, AMPK köprüsü ölçülmediği için kurulmadı.

## 1. Denetim ve hedef seçimi
Denetim VA574-kanonik-v499.csv'den sıfırdan hesaplandı. NG2_glia 77-kaynak katmanındaydı. K13: scratch/k13-va575.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40991686 (2025, Sci Adv)** | OPC otofaji | Senesans, LTP **bağımsız** miyelin. |
| **40885740 (2025, Nat Commun)** | Metformin | Mitokondri arttı, AMPK **ölçülmedi**. |
| **39283565 (2025, Neurosci Bull)** | Otofaji KO | Gelişimde arttı, yaşlanmada **azaldı**. |

Sonuç: farklı kaynak **77 → 80**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6a526bbffe6V50d5pfawa7Kh) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**iltihap** köprüsü yalnızca 40991686'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan hücresi).

## 6. Dürüst kısıt
Genetik KO ve ilaç deneyseldir, öneri değil; AMPK kanıtı olmayan köprü eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA574 | VA575 |
|---|---|---|
| Kenar | 5353 | **5366** (+13) |
| Düğüm | 1704 | **1707** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
409 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarım hücresi' anlatısından çıkarıyor: otofaji kaybı miyelinden bağımsız olarak bilişi bozuyor, metformin insan OPC'lerinde mitokondriyi güçlendiriyor ve aynı müdahale gelişimde hücre sayısını artırıp yaşlanmada tüketiyor.

## 9. VA44 → VA575 zinciri
VA44–VA574 → **VA575: NG2_glia kaynağa çıkarıldı; 77-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va575.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
