# VA513 — ChREBP kaynakça çeşitlendi (202. tur); matris v449

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-23 alt-ajan raporu yeniden doğrulandı; DNL telafisi ve fruktoz kolu null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA512-kanonik-v437.csv'den sıfırdan hesaplandı. ChREBP 67-kaynak katmanındaydı. K13: scratch/k13-va513.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40945691 (2025, Mol Metab)** | BAT ChREBP KO | DNL telafi edildi. |
| **41196679 (2025, Cell Rep)** | CKB | ChREBP aktivasyonu arttı. |
| **41528029 (2026, AJP GI)** | Galaktoz | Fruktoz kolunu **baskılayamadı**. |

Sonuç: farklı kaynak **67 → 70**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7344ecdffeJQLbnj03PICD1T) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **DNL**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre).

## 6. Dürüst kısıt
Soğuk ve genetik KO deneyseldir, öneri değil; galaktoz müdahalesi klinik öneri değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA512 | VA513 |
|---|---|---|
| Kenar | 4585 | **4598** (+13) |
| Düğüm | 1518 | **1521** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
346 uygulamanın ardından rule 7, ChREBP'i 'DNL'in tek belirleyicisi' anlatısından çıkarıyor: hücre alt tipleri telafi ediyor, CKB üst düzenleyici ve fruktoz kolu galaktoza dirençli.

## 9. VA44 → VA513 zinciri
VA44–VA512 → **VA513: ChREBP kaynağa çıkarıldı; 67-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va513.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
