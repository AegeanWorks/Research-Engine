# VA522 — KHK kaynakça çeşitlendi (211. tur); matris v458

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-25 alt-ajan raporu yeniden doğrulandı; ATP null'u ve KHK-A karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA521-kanonik-v446.csv'den sıfırdan hesaplandı. KHK 68-kaynak katmanındaydı. K13: scratch/k13-va522.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40151947 (2025, FASEB J)** | Beta hücre KHK | F1P ATP artışını **baskıladı**. |
| **38614422 (2024, Exp Cell Res)** | KHK-A KO | Kanser büyümesi azaldı. |
| **41433313 (2026, J Med Chem)** | GS-1291269 | Karaciğer/böbrek F1P azaldı. |

Sonuç: farklı kaynak **68 → 71**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd719c332ffeuFl4Ya804o6P7t) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **GLUT5** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (hücre/sıçan).

## 6. Dürüst kısıt
Hücre ve ilaç çalışmaları deneyseldir, öneri değil; F1P hedef angajmanı klinik fayda değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA521 | VA522 |
|---|---|---|
| Kenar | 4697 | **4712** (+15) |
| Düğüm | 1545 | **1548** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
355 uygulamanın ardından rule 7, KHK'i 'fruktozu enerjiye çeviren enzim' anlatısından çıkarıyor: F1P piruvat kinazı baskılıyor, KHK-A tümörde substrattan bağımsız çalışıyor ve inhibitör Heparin/renal F1P'i düşürüyor.

## 9. VA44 → VA522 zinciri
VA44–VA521 → **VA522: KHK kaynağa çıkarıldı; 68-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va522.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
