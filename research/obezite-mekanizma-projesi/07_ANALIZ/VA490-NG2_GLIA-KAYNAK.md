# VA490 — NG2_glia kaynakça çeşitlendi (179. tur); matris v426

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-19 alt-ajan raporu yeniden doğrulandı; AMPK null'u ve senolitik karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA489-kanonik-v414.csv'den sıfırdan hesaplandı. NG2_glia 62-kaynak katmanındaydı. K13: scratch/k13-va490.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42131908 (2026, Stroke)** | Adiponektin | Mikroglia ile beyaz madde korundu. |
| **43040568 (2026, Anim Model Exp Med)** | Metformin + ADMSC | NG2 azaldı, AMPK ölçülmedi. |
| **41843680 (2026, PNAS)** | Senolitikler | Miyelin bozuldu, hücre ölümü **yok**. |

Sonuç: farklı kaynak **62 → 65**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76a15cdffeBIHqnrZWIuwe1I) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**mikroglia/iltihap** ve bir **AMPK null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre).

## 6. Dürüst kısıt
Kök hücre ve senolitik uygulamalar deneyseldir, öneri değil; AMPK doğrudan ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA489 | VA490 |
|---|---|---|
| Kenar | 4263 | **4279** (+16) |
| Düğüm | 1449 | **1452** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
323 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarımı' anlatısından çıkarıyor: adipokine mikroglia üzerinden koruyor, metforminli hücreler AMPK ölçmeden remiyelinasyonu artırıyor ve senolitikler hücre öldürmeden miyelini bozuyor.

## 9. VA44 → VA490 zinciri
VA44–VA489 → **VA490: NG2_glia kaynağa çıkarıldı; tüm başlangıç katmanları boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va490.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
