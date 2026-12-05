# VA670 - NG2_glia kaynakca cesitlendi (360. tur); matris v606

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-50 alt-ajan raporu yeniden dogrulandi; yeniden miyelinizasyon null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA669-kanonik-v594.csv'den sifirdan hesaplandi. NG2_glia 95-kaynak katmanindaydi. K13: scratch/k13-va670.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41705369 (2026, Adv Sci)** | Fosfatidik asit | Olig2 bozuldu, KD kurtardi. |
| **32017258 (2020, Glia)** | FABP7 | Gelisim gecikti, onarim ayni. |
| **32030468 (2020, Acta Neuropathol)** | Niasin | Mikroglia CD36 artti. |

Sonuç: farklı kaynak **95 → 98**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4a4abbdffe0hBJ5yvGchxNX2) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Mikroglia koprusu yalnizca 32030468'de.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Beslenme ve genetik modeller deneyseldir, oneri degildir; NG2 proteini dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA669 | VA670 |
|---|---|---|
| Kenar | 6468 | **6481** (+13) |
| Düğüm | 1989 | **1992** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
504 uygulamanin ardindan rule 7, NG2_glia'yı onarim hucresi anlatisindan cikariyor: lipid oncu farklilasmayi bozuyor, FABP7 sadece gelisimde sart ve niasin mikroglialari genclestirerek onarimi artiriyor.

## 9. VA44 → VA670 zinciri
VA44-VA669 -> VA670: NG2_glia kaynaga cikarildi; 95-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va670.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
