# VA468 — POMC-AgRP kaynakça çeşitlendi (157. tur); matris v404

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-16 alt-ajan raporu yeniden doğrulandı; chow null'u ve KK-Ay karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA467-kanonik-v392.csv'den sıfırdan hesaplandı. POMC-AgRP katmanındaydı (son doğrudan VA452). K13: scratch/k13-va468.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43085358 (2026, Cell Metab)** | 4-IAA / HRH3 AgRP | Metabolit iştahı baskıladı. |
| **42950984 (2026, Transl Res)** | POMC TRPV4 KO | Chow null; HFD'de obezite kötüleşti. |
| **42589617 (2026, IJMS)** | Probiyotik KK vs KK-Ay | KK-Ay'da hipotalamik etki yok. |

Sonuç: farklı kaynak **57 → 60**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd798a2daffeu1txtwhjyyN8yf) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, bir **iştah**, bir **bagirsak_beyin_ekseni**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Metabolit/probiyotik deneyseldir, öneri değil; mRNA nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA467 | VA468 |
|---|---|---|
| Kenar | 0 | **3959** (+16) |
| Düğüm | 0 | **1386** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
301 uygulamanın ardından rule 7, POMC-AgRP'yi 'sabit iştah devresi' anlatısından çıkarıyor: dolaşımdaki metabolit AgRP'yi baskılıyor, TRPV4 kaybı sadece obezitede zarar veriyor ve probiyotik etkisi melanokortine bağlı.

## 9. VA44 → VA468 zinciri
VA44–VA467 → **VA468: POMC-AgRP kaynağa çıkarıldı; 57-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va468_pomc_agrp_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
