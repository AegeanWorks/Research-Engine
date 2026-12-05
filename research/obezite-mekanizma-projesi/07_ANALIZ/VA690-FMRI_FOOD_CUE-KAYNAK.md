# VA690 - fMRI_food_cue kaynakca cesitlendi (379. tur); matris v626

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA689-kanonik-v614.csv'den sifirdan hesaplandi. fMRI_food_cue 98-kaynak katmanindaydi. K13: scratch/k13-va690.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38573637 (2024, JAMA Netw Open)** | Sosyal izolasyon | Ag mı? varsayilan **odul degil**. |
| **37145965 (2023, Hum Brain Mapp)** | Kosu | Istah azaldi, ipucu **artti**. |
| **36058135 (2022, Behav Res Ther)** | Egitim | **Tekrar null**. |

Sonuç: farklı kaynak **98 → 101**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4469aa6ffeYcLeGCm6GfF9aj) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve kucuk kohortlar; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA689 | VA690 |
|---|---|---|
| Kenar | 6702 | **6711** (+9) |
| Düğüm | 2049 | **2052** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
524 uygulamanin ardindan rule 7, gida-cue fMRI'i 'istahla birlikte azalan sinyal' anlatisindan cikariyor: izolasyon ag disi bolgeleri degistiriyor, kosu sinyali artiriyor ve egitim tekrarlanamiyor.

## 9. VA44 → VA690 zinciri
VA44-VA689 -> VA690: fMRI_food_cue kaynaga cikarildi; 98-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va690.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
