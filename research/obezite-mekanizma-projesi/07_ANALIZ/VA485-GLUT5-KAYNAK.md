# VA485 — GLUT5 kaynakça çeşitlendi (174. tur); matris v421

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-19 alt-ajan raporu yeniden doğrulandı; glyceraldehyde ve ürat null'ları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA484-kanonik-v409.csv'den sıfırdan hesaplandı. GLUT5 61-kaynak katmanındaydı. K13: scratch/k13-va485.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26084694 (2015, Am J Physiol)** | GLUT5/KHK/Rab11a KO | Gen indüksiyonu ortadan kalktı. |
| **34408323 (2021, Nature)** | Bağırsak villus | Fruktoz hayatta kalmayı artırdı. |
| **18496516 (2008, Kidney Int)** | PAT1/Glut5 | Hipertansiyon önlendi, ürat aynı. |

Sonuç: farklı kaynak **61 → 64**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76b3895ffegU5GI2tu7n5KVE) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, iki **KHK**, bir **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Genetik KO ve klorür diyeti deneyseldir, öneri değil; bağırsak yanıtı merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA484 | VA485 |
|---|---|---|
| Kenar | 4186 | **4203** (+17) |
| Düğüm | 1434 | **1437** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
318 uygulamanın ardından rule 7, GLUT5'i 'sadece emilim taşıyıcısı' anlatısından çıkarıyor: gen indüksiyonu taşıma ve metabolizma gerektiriyor, fruktoz bağırsak yüzeyini genişletiyor ve tuz emilimiyle kan basıncını bağlıyor.

## 9. VA44 → VA485 zinciri
VA44–VA484 → **VA485: GLUT5 kaynağa çıkarıldı; 61-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va485.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
