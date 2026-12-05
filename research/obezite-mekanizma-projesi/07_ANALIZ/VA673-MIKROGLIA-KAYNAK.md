# VA673 - mikroglia kaynakca cesitlendi (363. tur); matris v609

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-50 alt-ajan raporu yeniden dogrulandi; iki karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA672-kanonik-v597.csv'den sifirdan hesaplandi. mikroglia 95-kaynak katmanindaydi. K13: scratch/k13-va673.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40055725 (2025, J Neuroinflamm)** | PGRN | Zayinda zararli, obezitede **koruyucu**. |
| **41107567 (2026, GeroScience)** | Kilo kaybi | Hipotalamik iltihap **artti**. |
| **40759954 (2025, J Neuroinflamm)** | Rezistin | miR155 iltihabi yol. |

Sonuç: farklı kaynak **96 → 99**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4a3f562ffezwpncYi78Zz99o) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus/iltihap, bir leptin koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon), O3 TUTTU, O4 TUTTU (fare/hucre).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA672 | VA673 |
|---|---|---|
| Kenar | 6499 | **6513** (+14) |
| Düğüm | 1998 | **2001** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
507 uygulamanin ardindan rule 7, mikroglia'yı 'sabit iltihap hucresi' anlatisindan cikariyor: ayni gen diyete gore zit davraniyor, zayiflama hasari artiriyor ve rezistin yeni bir iltihap yolu aciyor.

## 9. VA44 → VA673 zinciri
VA44-VA672 -> VA673: mikroglia kaynaga cikarildi; 95-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va673.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
