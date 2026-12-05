# VA696 - MRS_BRAIN_FRUCTOZ kaynakca cesitlendi (386. tur); matris v632

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-54 alt-ajan raporu yeniden dogrulandi; fruktoz olcumu yapilmadi

## 1. Denetim ve hedef seçimi
Denetim VA695-kanonik-v620.csv'den sifirdan hesaplandi. MRS_BRAIN_FRUCTOZ 99-kaynak katmanindaydi. K13: scratch/k13-va696.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35247067 (2022, Diabetologia)** | T2DM MRS | Glukoz eksigi **geri dondu**. |
| **39503302 (2025, NMR Biomed)** | Izotop MRS | Akis ve akim birlikte. |
| **40197092 (2025, Radiology)** | DMI/FDG | Birincil **null**, korelasyon var. |

Sonuç: farklı kaynak **99 → 102**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4021f21ffegNAQrrGkaGmOd3) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
CBF ve PET koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/sican).

## 6. Dürüst kısıt
Fruktoz ozgul beyin MRS birinciligi yok; hicbir kayit fruktoz olcmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA695 | VA696 |
|---|---|---|
| Kenar | 6770 | **6781** (+11) |
| Düğüm | 2067 | **2070** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
530 uygulamanin ardindan rule 7, MRS_BRAIN_FRUCTOZ'un yanilt ici adini koruyor: glukoz akisi geri dönebiliyor, akimla ayriliyor ve PET ile karsilastiriliyor; fruktoz yine yok.

## 9. VA44 → VA696 zinciri
VA44-VA695 -> VA696: MRS_BRAIN_FRUCTOZ kaynaga cikarildi; 99-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va696.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
