# VA504 — CB1 kaynakça çeşitlendi (193. tur); matris v440

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-22 alt-ajan raporu yeniden doğrulandı; kilo null'u ve GPR55 karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA503-kanonik-v428.csv'den sıfırdan hesaplandı. CB1 65-kaynak katmanındaydı. K13: scratch/k13-va504.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **30365523 (2018, PLoS One)** | Rimonabant | Yeme azaldı, kilo **aynı**. |
| **39298666 (2025, JCEM)** | İnsan endokannabinoid | Yağ asidi ile ilişkili. |
| **38163565 (2024, Exp Cell Res)** | GPR55 | CB1 adipogenezini baskıladı. |

Sonuç: farklı kaynak **65 → 68**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7414126ffeDqIiouevK8DUEi) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**AMPK/iştah** köprüsü yalnızca 30365523'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/insan/hücre).

## 6. Dürüst kısıt
Rimonabant deneyseldir, öneri değil; reseptör ölçülmeyen kayıtlarda CB1 nedenselliği kurulmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA503 | VA504 |
|---|---|---|
| Kenar | 4459 | **4470** (+11) |
| Düğüm | 1491 | **1494** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
337 uygulamanın ardından rule 7, CB1'i 'kilo kaybettiren blokaj' anlatısından çıkarıyor: karaciğer faydası kilodan bağımsız, insan endokannabinoidleri yağ metabolizmasını izliyor ve GPR55 CB1'in adipojenik etkisini frenliyor.

## 9. VA44 → VA504 zinciri
VA44–VA503 → **VA504: CB1 kaynağa çıkarıldı; 65-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va504.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
