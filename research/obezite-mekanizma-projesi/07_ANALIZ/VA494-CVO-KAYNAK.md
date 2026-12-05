# VA494 — CVO kaynakça çeşitlendi (183. tur); matris v430

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-20 alt-ajan raporu yeniden doğrulandı; AP null'u ve durum bağımlılığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA493-kanonik-v418.csv'den sıfırdan hesaplandı. CVO 63-kaynak katmanındaydı. K13: scratch/k13-va494.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40442088 (2025, Nat Commun)** | NTS vs area postrema | NTS etkili, AP **etkisiz**. |
| **38172113 (2024, Cell Discov)** | SFO TMEM63B | Anjiyotensin korundu. |
| **37667574 (2023, J Neuroendocrinol)** | Açlık + losartan | Tok vs açık zıt yanıt. |

Sonuç: farklı kaynak **64 → 67**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd762aa8dffewrcskIYo1VHQOn) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **leptin**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
Agonistler ve losartan deneyseldir, öneri değil; susamlik fruktoz/iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA493 | VA494 |
|---|---|---|
| Kenar | 4320 | **4337** (+17) |
| Düğüm | 1461 | **1464** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
327 uygulamanın ardından rule 7, CVO'yu 'homojen sensör organları' anlatısından çıkarıyor: aynı TGR5 agonisti NTS'de işe yarıyor AP'de değil, TMEM63B yalnızca hiperosmolariteyi görüyor ve anjiyotensin açlık durumuna göre değişiyor.

## 9. VA44 → VA494 zinciri
VA44–VA493 → **VA494: CVO kaynağa çıkarıldı; 63-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va494.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
