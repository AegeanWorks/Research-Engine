# VA515 — GLUT5 kaynakça çeşitlendi (204. tur); matris v451

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-24 alt-ajan raporu yeniden doğrulandı; GLUT5 bağımsız alım karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA514-kanonik-v439.csv'den sıfırdan hesaplandı. GLUT5 67-kaynak katmanındaydı. K13: scratch/k13-va515.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37116192 (2023, ACS Chem Biol)** | Floresan fruktoz izomer | GLUT5'ten bağımsız alım. |
| **36268513 (2022, Front Cell Dev Biol)** | SLC2A5 KO | Metastaz azaldı. |
| **35734423 (2022, Front Genet)** | p53/miR-92a | BAT GLUT5'i azalttı. |

Sonuç: farklı kaynak **67 → 70**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd728d3d6ffea35f32X62qLlOW) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (hücre/fare).

## 6. Dürüst kısıt
Probe ve KO deneyseldir, öneri değil; taşıyıcı aktivitesi merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA514 | VA515 |
|---|---|---|
| Kenar | 4606 | **4617** (+11) |
| Düğüm | 1524 | **1527** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
348 uygulamanın ardından rule 7, GLUT5'i 'fruktozun tek giriş kapısı' anlatısından çıkarıyor: bir izomer taşıyıcıdan bağımsız giriyor, KO metastazı azaltıyor ve açlık mikroRNA'sı BAT taşıyıcısını baskılıyor.

## 9. VA44 → VA515 zinciri
VA44–VA514 → **VA515: GLUT5 kaynağa çıkarıldı; 67-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va515.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
