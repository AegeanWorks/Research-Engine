# VA578 — ürik_asit kaynakça çeşitlendi (267. tur); matris v514

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-34 alt-ajan raporu yeniden doğrulandı; cinsiyet null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA577-kanonik-v502.csv'den sıfırdan hesaplandı. ürik_asit 77-kaynak katmanındaydı. K13: scratch/k13-va578.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41012372 (2025, Toxics)** | Fruktoz + ürat | Böbrek hasarı ve mikrobiyota. |
| **42451054 (2026, Nutrients)** | Düşük pürin diyet | Ürat ve viseral yağ azaldı. |
| **40941570 (2025, Healthcare)** | Obez çocuk | Ürata bağlantı **yalnız erkekte**. |

Sonuç: farklı kaynak **77 → 80**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6a4ca20ffeOXBu5PZ64N39rd) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz** köprüsü yalnızca 41012372'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (cinsiyet null'u), Ö3 TUTTU, Ö4 TUTTU (hamster/insan).

## 6. Dürüst kısıt
Diyet deneyseldir, öneri değil; kız çocuklarda null sonuç negatif kanıt değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA577 | VA578 |
|---|---|---|
| Kenar | 5386 | **5393** (+7) |
| Düğüm | 1713 | **1716** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
412 uygulamanın ardından rule 7, ürik_asit'i 'her fruktoz etkisinin aracısı' anlatısından çıkarıyor: fruktoz bazlı modelde ürat böbreği yaralıyor, diyet üratı ve yağı birlikte düşürüyor ve çocuklarda bağlantı yalnızca erkeklerde görünüyor.

## 9. VA44 → VA578 zinciri
VA44–VA577 → **VA578: ürik_asit kaynağa çıkarıldı; 77-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va578.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
