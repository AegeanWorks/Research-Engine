# VA683 - fNIRS kaynakca cesitlendi (373. tur); matris v619

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-52 alt-ajan raporu yeniden dogrulandi; uc karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA682-kanonik-v607.csv'den sifirdan hesaplandi. fNIRS 96-kaynak katmanindaydi. K13: scratch/k13-va683.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37764753 (2023, Nutrients)** | Yag breakfast | Stres O2Hb **azaldi**. |
| **35942923 (2022, J Sports Sci)** | HIIT | MICT **null**, HIIT etkili. |
| **38226004 (2024, Int J Clin Health Psychol)** | Cocuklar | Hemodinamik **null**, cinsiyet zit. |

Sonuç: farklı kaynak **96 → 99**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd461e475ffeF0Zy6pe0bUXXfq) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
CBF koprusu 37764753'te.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Yag ve egzersiz deneyseldir, oneri degildir; CBF dinlenim vekilidir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA682 | VA683 |
|---|---|---|
| Kenar | 6617 | **6625** (+8) |
| Düğüm | 2028 | **2031** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
517 uygulamanin ardindan rule 7, fNIRS'i 'egzersiz ve yag ayni yonde etkiler' anlatisindan cikariyor: yag sinyali baskiliyor, sadece HIIT artiriyor ve davranis hemodinamik olmadan degisiyor.

## 9. VA44 → VA683 zinciri
VA44-VA682 -> VA683: fNIRS kaynaga cikarildi; 96-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va683.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
