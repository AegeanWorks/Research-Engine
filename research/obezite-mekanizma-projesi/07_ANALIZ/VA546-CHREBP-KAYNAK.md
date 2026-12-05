# VA546 — ChREBP kaynakça çeşitlendi (234. tur); matris v482

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-29 alt-ajan raporu yeniden doğrulandı; korunan piruvat ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA545-kanonik-v470.csv'den sıfırdan hesaplandı. ChREBP 73-kaynak katmanındaydı. K13: scratch/k13-va546.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39921857 (2025, Cell Rep)** | Karaciğer KD | CoA düştü, piruvat korundu. |
| **39022091 (2024, Heliyon)** | Dişi fruktoz | Mn düştü, cinsiyet **null**. |
| **40229288 (2025, Nat Commun)** | Taiwan GWAS | MLXIPL ilişkili, aktivite **ölçülmedi**. |

Sonuç: farklı kaynak **73 → 76**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6d6ab77ffeHZAN973D3XgM0Y) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz**, bir **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/insan).

## 6. Dürüst kısıt
Genetik ilişkilendirme mekanizma kanıtı değildir; diyet deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA545 | VA546 |
|---|---|---|
| Kenar | 5002 | **5014** (+12) |
| Düğüm | 1617 | **1620** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
379 uygulamanın ardından rule 7, ChREBP'i 'fruktozlu lipogenez anahtarı' anlatısından çıkarıyor: susturulması CoA ve anaplerozu yeniden kuruyor, fruktoz karaciğer manganezini cinsiyet farkı olmadan düşürüyor ve insan genetiği MLXIPL'i insülin direnciyle ilişkilendiriyor.

## 9. VA44 → VA546 zinciri
VA44–VA545 → **VA546: ChREBP kaynağa çıkarıldı; 73-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va546.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
