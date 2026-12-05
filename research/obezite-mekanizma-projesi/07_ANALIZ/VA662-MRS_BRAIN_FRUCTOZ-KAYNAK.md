# VA662 - MRS_BRAIN_FRUCTOZ kaynakca cesitlendi (352. tur); matris v598

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-48 alt-ajan raporu yeniden dogrulandi; fruktoz olcumu yapilmadi

## 1. Denetim ve hedef seçimi
Denetim VA661-kanonik-v586.csv'den sifirdan hesaplandi. MRS_BRAIN_FRUCTOZ 93-kaynak katmanindaydi. K13: scratch/k13-va662.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36971349 (2023, Magn Reson Med)** | Deuterium BHB | Keton TCA'ya **girdi**. |
| **38901423 (2024, Cell Metab)** | Oruc | Taniyet bilis ile birlikte **azaldi**. |
| **41732018 (2026, NMR Biomed)** | Diyabetik retinopati | Korteks metabolitleri degisti. |

Sonuç: farklı kaynak **93 → 96**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4f68960ffegR73qexi1o463Y) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Desteklenen PET/CBF/fruktoz koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/insan/sican).

## 6. Dürüst kısıt
Fruktoz ozgul beyin MRS birinciligi yok; hicbir kayit fruktoz olcmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA661 | VA662 |
|---|---|---|
| Kenar | 6368 | **6379** (+11) |
| Düğüm | 1965 | **1968** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
496 uygulamanin ardindan rule 7, MRS_BRAIN_FRUCTOZ adinin yanilt iciligini koruyor: keton, glukoz ve glutamat izleniyor, fruktoz hic gorunmuyor.

## 9. VA44 → VA662 zinciri
VA44-VA661 -> VA662: MRS_BRAIN_FRUCTOZ kaynaga cikarildi; 93-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va662.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
