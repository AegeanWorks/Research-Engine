# VA472 — bagirsak_beyin_ekseni kaynakça çeşitlendi (161. tur); matris v408

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-16 alt-ajan raporu yeniden doğrulandı; vagal karşı-yön ve iştah null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA471-kanonik-v396.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni katmanındaydı (son doğrudan VA440). K13: scratch/k13-va472.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39848433 (2025, Mol Cell Endocrinol)** | Vagotomi + GLP-1 | Vagus GLP-1 anoreksiyasını **baskılıyor**. |
| **42025694 (2026, Mol Metab)** | Vagus-beta hücre devresi | İnsülin ve yeme kontrolü. |
| **42963805 (2026, J Transl Med)** | Butirat + HDAC3 | Enteroendokrin GLP-1 arttı. |

Sonuç: farklı kaynak **59 → 62**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd797e05dffeNY521B0Z05ouzF) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iştah**, bir **iltihap**, bir **CVO** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (vagal karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Vagotomi ve probiyotik deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA471 | VA472 |
|---|---|---|
| Kenar | 3998 | **4012** (+14) |
| Düğüm | 1395 | **1398** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
305 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'tokluğu ileten yol' anlatısından çıkarıyor: vagus GLP-1'i baskılıyor, beta hücre devresi kan şekerini ve yemeyi birlikte yönetiyor ve mikrobiyal butirat epigenetik olarak inkretini açıyor.

## 9. VA44 → VA472 zinciri
VA44–VA471 → **VA472: bagirsak_beyin_ekseni kaynağa çıkarıldı; 58-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va472.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
