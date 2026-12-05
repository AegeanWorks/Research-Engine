# VA581 — bagirsak_beyin_ekseni kaynakça çeşitlendi (269. tur); matris v517

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-35 alt-ajan raporu yeniden doğrulandı; antagoniste karşı-yön ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA580-kanonik-v505.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 79-kaynak katmanındaydı. K13: scratch/k13-va581.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38594069 (2024, J Neurosci)** | Bağırsak 2-AG | CB1R KO'da antagonist **null**. |
| **39277023 (2025, Brain Behav Immun)** | Florizin | Antibiyotik korumayı **zayıflattı**. |
| **35146951 (2022, Physiol Rep)** | Küçük yavru | GLP1R erkekte, CCKR dişide değişti. |

Sonuç: farklı kaynak **79 → 82**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69b23a5ffexwlQPIQ974BrXA) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**CB1/iştah**, **fruktoz/iltihap**, **hipotalamus/iştah** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/cinsiyet null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
KO ve diyet deneyseldir, öneri değil; GLP1R/CCKR ölçümü merkezi ifadedir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA580 | VA581 |
|---|---|---|
| Kenar | 5415 | **5431** (+16) |
| Düğüm | 1722 | **1725** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
415 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'vagus tek yoldur' anlatısından çıkarıyor: bağırsak endokannabinoidi yerel CB1R ile yemeği sürüyor, mikrobiyota ilaç korumasını belirliyor ve erken aşırı beslenme hipotalamik reseptörleri cinsiyete göre farklı değiştiriyor.

## 9. VA44 → VA581 zinciri
VA44–VA580 → **VA581: bagirsak_beyin_ekseni kaynağa çıkarıldı; 79-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va581.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
