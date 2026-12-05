# VA509 — ürik_asit kaynakça çeşitlendi (198. tur); matris v445

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-23 alt-ajan raporu yeniden doğrulandı; iltihap-ürat ayrışması ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA508-kanonik-v433.csv'den sıfırdan hesaplandı. ürik_asit 65-kaynak katmanındaydı. K13: scratch/k13-va509.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41122154 (2025, Hepatol Forum)** | Fruktoz + rifaksimin | Nrf2 arttı, MDA düştü. |
| **42194775 (2026, J Clin Med)** | Psoriasis biyolojik | İltihap düştü, ürat **aynı**. |
| **42975827 (2026, Obes Surg)** | Tüp mide | Cinsiyete özgü ürat düşüşü. |

Sonuç: farklı kaynak **65 → 68**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd735f42affeZ9T4ayTQyjxtdV) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz/iltihap** köprüleri ve bir iltihap null'u.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/insan).

## 6. Dürüst kısıt
Rifaksimin ve biyolojik tedaviler deneyseldir, öneri değil; ürat merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA508 | VA509 |
|---|---|---|
| Kenar | 4527 | **4538** (+11) |
| Düğüm | 1506 | **1509** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
342 uygulamanın ardından rule 7, ürik_asit'i 'iltihabın yansıması' anlatısından çıkarıyor: iltihap güçlü düşse bile ürat değişmeyebiliyor ve cerrahi sonrası düşüş cinsiyete göre değişiyor.

## 9. VA44 → VA509 zinciri
VA44–VA508 → **VA509: ürik_asit kaynağa çıkarıldı; 66-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va509.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
