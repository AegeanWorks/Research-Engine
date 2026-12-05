# VA598 — ChREBP kaynakça çeşitlendi (286. tur); matris v534

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-37 alt-ajan raporu yeniden doğrulandı; doku özgüllüğü ve koruyucu baskılanma karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA597-kanonik-v522.csv'den sıfırdan hesaplandı. ChREBP 82-kaynak katmanındaydı. K13: scratch/k13-va598.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38316780 (2024, Nat Commun)** | CDK6 K43M | Yağda DNL arttı, karaciğerde **aynı**. |
| **40025013 (2025, Nat Commun)** | Moleküler yapıştırıcı | Beta hücre korundu. |
| **40339981 (2025, J Mol Biol)** | LID asetilasyonu | 14-3-3 bağlantısı **azaldı**. |

Sonuç: farklı kaynak **82 → 85**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6878522ffe51i7ekLfJXOxqv) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL**, bir **AMPK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan hücresi).

## 6. Dürüst kısıt
Genetik ve moleküler müdahaleler deneyseldir, öneri değil; insan beta hücresi merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA597 | VA598 |
|---|---|---|
| Kenar | 5612 | **5625** (+13) |
| Düğüm | 1773 | **1776** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
432 uygulamanın ardından rule 7, ChREBP'i 'tek karaciğer faktörü' anlatısından çıkarıyor: CDK6 kaybı yalnızca viseral yağda DNL'yi artırıyor, ChREBP'yi hapseden moleküller insan beta hücresini koruyor ve LID asetilasyonu ortağı 14-3-3'ten ayırıyor.

## 9. VA44 → VA598 zinciri
VA44–VA597 → **VA598: ChREBP kaynağa çıkarıldı; 82-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va598.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
