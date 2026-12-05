# VA573 — GLUT5 kaynakça çeşitlendi (260. tur); matris v509

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-33 alt-ajan raporu yeniden doğrulandı; endojen fruktoz null'u ve kompansasyon yokluğu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA572-kanonik-v497.csv'den sıfırdan hesaplandı. GLUT5 77-kaynak katmanındaydı. K13: scratch/k13-va573.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26316589 (2015, AJP Gastro)** | KHK KO | Hiperglisemi **önlendi**, fruktoz arttı. |
| **26071406 (2015, FASEB)** | GLUT5 KO | Taşıma bitti, kompansasyon **yok**. |
| **8700847 (1996, PNAS)** | İnsan meme | GLUT5 tümörde var, normalde **yok**. |

Sonuç: farklı kaynak **77 → 80**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b088eeffe4XdXXlC2p63Qv3) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, iki **KHK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/insan).

## 6. Dürüst kısıt
KO ve tümör dokusu deneyseldir/gözlemseldir, öneri değil; endojen sentez iddiası dolaylıdır. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA572 | VA573 |
|---|---|---|
| Kenar | 5328 | **5340** (+12) |
| Düğüm | 1698 | **1701** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
407 uygulamanın ardından rule 7, GLUT5'i 'diyet fruktozunun tek kapısı' anlatısından çıkarıyor: KHK kaybı kan şekerini düzeltirken fruktozu yükseltiyor, bağırsak taşıyıcısı KHK olmadan uyarılamıyor ve insan meme kanserinde normal dokuda hiç görünmüyor.

## 9. VA44 → VA573 zinciri
VA44–VA572 → **VA573: GLUT5 kaynağa çıkarıldı; 77-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va573.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
