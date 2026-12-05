# VA645 — fNIRS kaynakça çeşitlendi (336. tur); matris v581

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-45 alt-ajan raporu yeniden doğrulandı; üç null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA644-kanonik-v569.csv'den sıfırdan hesaplandı. fNIRS 90-kaynak katmanındaydı. K13: scratch/k13-va645.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **19962158 (2010, J Psychiatr Res)** | Yeme bozukluğu | PFC yanıtı **azaldı**. |
| **40999681 (2026, Nutr Neurosci)** | Böğürtlen | Oksijenasyon arttı, biliş **null**. |
| **41135613 (2026, Behav Brain Res)** | Direnç egzersizi | Yüksek yük sinyali artırdı. |

Sonuç: farklı kaynak **90 → 93**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd545b04effehbLnOsaUITv06i) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **iştah**, iki **CBF** kısmi köprü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
İçecek ve egzersiz deneyseldir, öneri değil; CBF hemodinamik vekildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA644 | VA645 |
|---|---|---|
| Kenar | 6171 | **6182** (+11) |
| Düğüm | 1914 | **1917** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
479 uygulamanın ardından rule 7, fNIRS'i 'performansla birlikte artan sinyal' anlatısından çıkarıyor: yeme bozukluğunda sinyal köreliyor, polifenol bilişsiz oksijenasyon değiştiriyor ve egzersizde performansla sinyal birlikte artıyor.

## 9. VA44 → VA645 zinciri
VA44–VA644 → **VA645: fNIRS kaynağa çıkarıldı; 90-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va645.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
