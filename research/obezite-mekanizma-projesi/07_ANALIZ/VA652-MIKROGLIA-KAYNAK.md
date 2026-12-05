# VA652 - mikroglia kaynakca cesitlendi (342. tur); matris v589

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-46 alt-ajan raporu yeniden dogrulandi; cinsiyet karsi-yonu ve bagimsiz ilac etkisi ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA651-kanonik-v577.csv'den sifirdan hesaplandi. mikroglia 91-kaynak katmanindaydi (ilk dogrudan tur). K13: scratch/k13-va652.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40190403 (2025, Front Endocrinol)** | Mast hucre | Mikroglia POMC'yu baskiladi. |
| **41228515 (2025, Nutrients)** | PLX3397 | Erkekte kilo artti, diside azaldi. |
| **42440064 (2026, Neurosci Bull)** | PLX3397 | Karaciger yagi mikroglialardan **bagimsiz** degisti. |

Sonuç: farklı kaynak **91 → 94**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd52cf777ffe2wb6esRgvvqiZN) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki hipotalamus, bir iltihap koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; PLX3397 baska dokularda da etkilidir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA651 | VA652 |
|---|---|---|
| Kenar | 6263 | **6272** (+9) |
| Düğüm | 1935 | **1938** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
486 uygulamanin ardindan rule 7, mikroglia'yı 'pasif iltihap hucresi' anlatisindan cikariyor: mast hucreleri onu POMC'yu baskilamak icin kullaniyor, ilac cinsiyete gore zit kilo etkisi yapiyor ve karaciger etkisi hucre tuketiminden bagimsiz.

## 9. VA44 → VA652 zinciri
VA44-VA651 -> VA652: mikroglia kaynaga cikarildi; 91-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va652.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
