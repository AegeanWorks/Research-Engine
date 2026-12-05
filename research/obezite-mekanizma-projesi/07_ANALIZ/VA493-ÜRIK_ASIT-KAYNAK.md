# VA493 — ürik_asit kaynakça çeşitlendi (182. tur); matris v429

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-20 alt-ajan raporu yeniden doğrulandı; ürat yükselmesine rağmen koruyucu karşı-yön ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA492-kanonik-v417.csv'den sıfırdan hesaplandı. ürik_asit 62-kaynak katmanındaydı. K13: scratch/k13-va493.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41682997 (2026, Foods)** | Probiyotik EPS | Ürat ve XOD düştü. |
| **40768486 (2025, PLoS One)** | ob/ob karaciğer | XOD-M1 ilişkisi **yok**. |
| **41341685 (2025, J Diabetes Res)** | Benzbromaron | Ürat arttı AMA böbrek korundu. |

Sonuç: farklı kaynak **62 → 65**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd762e79fffe227WoLU7vncHI5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz/DNL** ve bir **iltihap null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Probiyotik ve ürikozurik ilaç deneyseldir, öneri değil; ürat merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA492 | VA493 |
|---|---|---|
| Kenar | 4308 | **4320** (+12) |
| Düğüm | 1458 | **1461** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
326 uygulamanın ardından rule 7, ürik_asit'i 'düşürülmesi iyi' anlatısından çıkarıyor: ürat yükselmesine rağmen böbrek korunabiliyor ve XOD iltihaptan ayrışıyor.

## 9. VA44 → VA493 zinciri
VA44–VA492 → **VA493: ürik_asit kaynağa çıkarıldı; 62-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va493.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
