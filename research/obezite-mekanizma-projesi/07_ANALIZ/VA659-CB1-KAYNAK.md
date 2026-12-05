# VA659 - CB1 kaynakca cesitlendi (349. tur); matris v595

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-48 alt-ajan raporu yeniden dogrulandi; agonist karsi-yonu ve gecersiz sonuc ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA658-kanonik-v583.csv'den sifirdan hesaplandi. CB1 93-kaynak katmanindaydi. K13: scratch/k13-va659.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40353878 (2025, Cannabis Cannabinoid Res)** | Nabilone | Calismaya son, gecerli **sonuc yok**. |
| **37368516 (2023, Obesity)** | CB1 PET | Obez riskte reseptor **daha az**. |
| **37866428 (2024, J Nutr Biochem)** | Omega3 | CB1 azaldi, DNL dustu. |

Sonuç: farklı kaynak **93 → 96**; 6 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4f71b5dffeiVNiPFq5AfV1Oj) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
DNL koprusu yalnizca 37866428'de.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Ilac ve diyet deneyseldir, oneri degildir; agonist denemesi etkinlik kaniti degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA658 | VA659 |
|---|---|---|
| Kenar | 6342 | **6348** (+6) |
| Düğüm | 1956 | **1959** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
493 uygulamanin ardindan rule 7, CB1'i 'tek yonlu antagonist hedefi' anlatisindan cikariyor: agonist kilo icin deneneyor, obezlikte reseptor azaliyor ve omega3 onu baskiliyor.

## 9. VA44 → VA659 zinciri
VA44-VA658 -> VA659: CB1 kaynaga cikarildi; 93-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va659.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
