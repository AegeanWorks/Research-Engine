# VA607 — ürik_asit kaynakça çeşitlendi (295. tur); matris v543

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-39 alt-ajan raporu yeniden doğrulandı; gözlemsel/genetik karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA606-kanonik-v531.csv'den sıfırdan hesaplandı. ürik_asit 83-kaynak katmanındaydı. K13: scratch/k13-va607.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42235504 (2026, Cell Host Microbe)** | Ürat + mikrobiyom | Yağ emilimi arttı, TIP60 KO korudu. |
| **30651350 (2019, JBC)** | Aldoz redüktaz | Endojen fruktoz arttı. |
| **35340212 (2022, Oxid Med)** | MR analizi | Gözlemsel var, genetik **null**. |

Sonuç: farklı kaynak **83 → 86**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66f29c6ffe1d62QAvUxdd8OA) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**endojen fruktoz yolu** ve **fruktoz** köprüleri 30651350'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Genetik ve hayvan modelleri deneyseldir, öneri değil; gözlemsel ilişki nedensellik değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA606 | VA607 |
|---|---|---|
| Kenar | 5724 | **5734** (+10) |
| Düğüm | 1800 | **1803** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
441 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun pasif son ürünü' anlatısından çıkarıyor: kendisi bağırsakta yağ emilimini yönetiyor, endojen fruktoz üretimini açıyor ve kohortta gözlemsel ilişki genetik olarak desteklenmiyor.

## 9. VA44 → VA607 zinciri
VA44–VA606 → **VA607: ürik_asit kaynağa çıkarıldı; 83-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va607.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
