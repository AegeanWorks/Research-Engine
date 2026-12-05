# VA498 — AMPK kaynakça çeşitlendi (187. tur); matris v434

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-21 alt-ajan raporu yeniden doğrulandı; AMPK baskılanması karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA497-kanonik-v422.csv'den sıfırdan hesaplandı. AMPK 64-kaynak katmanındaydı. K13: scratch/k13-va498.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42097399 (2026, Life Sci)** | Luteolin + AMPK | DNL azaldı. |
| **41601974 (2025, Front Pharmacol)** | Setmelanotid | Hipotalamik AMPK düzeldi. |
| **42320628 (2026, J Biol Chem)** | Vimentin | AMPK **azaldı**, DNL arttı. |

Sonuç: farklı kaynak **64 → 67**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd750251affenedFwmmdafyyb5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL**, bir **hipotalamus/iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/hücre).

## 6. Dürüst kısıt
Luteolin/setmelanotid deneyseldir, öneri değil; AMPK immunoblot doğrudan aktivite ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA497 | VA498 |
|---|---|---|
| Kenar | 4378 | **4390** (+12) |
| Düğüm | 1473 | **1476** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
331 uygulamanın ardından rule 7, AMPK'ı 'aktivasyon her zaman koruyucu' anlatısından çıkarıyor: inhibitör epistaz faydayı ortadan kaldırıyor, hipotalamik obesityde AMPK yeniden kuruluyor ve insülin direncinde AMPK baskısı yağlanmayı sürdürüyor.

## 9. VA44 → VA498 zinciri
VA44–VA497 → **VA498: AMPK kaynağa çıkarıldı; 64-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va498.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
