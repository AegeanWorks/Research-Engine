# VA667 - AMPK kaynakca cesitlendi (357. tur); matris v603

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-49 alt-ajan raporu yeniden dogrulandi; doku icinde bulunamayan etkilesim null tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA666-kanonik-v591.csv'den sifirdan hesaplandi. AMPK 94-kaynak katmanindaydi. K13: scratch/k13-va667.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40454488 (2025, JCI)** | Glukojen | AMPK'yi **dogrudan** baskiladi. |
| **41250912 (2025, FEBS Lett)** | SAPS3 | Endojen etkilesim **yok**. |
| **42532442 (2026, Brain Behav Immun)** | Egzersiz | FGF21/AMPK mikrogliada calisti. |

Sonuç: farklı kaynak **94 → 97**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4c8ae2effeW1szf0gE0iOw77) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
FGF21 koprusu yalnizca 42532442'de.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/insan/fare).

## 6. Dürüst kısıt
Genetik ve egzersiz deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA666 | VA667 |
|---|---|---|
| Kenar | 6431 | **6439** (+8) |
| Düğüm | 1980 | **1983** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
501 uygulamanin ardindan rule 7, AMPK'i 'herkosam etkin' anlatisindan cikariyor: glukojen dogrudan kapatabiliyor, onerilen inhibitör etkilesim dokuda gorunmuyor ve egzersiz FGF21 uzerinden mikrogliada calisiyor.

## 9. VA44 → VA667 zinciri
VA44-VA666 -> VA667: AMPK kaynaga cikarildi; 94-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va667.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
