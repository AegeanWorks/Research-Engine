# TRIAD_EVIDENCE; rule 7 application 547: bagirsak_beyin_ekseni 102 -> 105 sources; 40998770 preference for non-fermentable carbohydrate; 42567420 only partial rescue; 42227185 elevated tight-junction proteins read as disruption - VA713 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA713 - bagirsak_beyin_ekseni kaynakca cesitlendi (403. tur); matris v649

## 1. Denetim ve hedef seçimi
Denetim VA712-kanonik-v637.csv'den sifirdan hesaplandi. bagirsak_beyin_ekseni 102-kaynak katmanindaydi. K13: scratch/k13-va713.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40998770 (2025, Nat Commun)** | Fruktan | Fermente **edilmeyen** secildi. |
| **42567420 (2026, J Nutr Biochem)** | Butirat | Onarim **kismi**. |
| **42227185 (2026, J Alzheimers Dis)** | Yüksek BMI | CSF OCLN **yükseldi**. |

Sonuç: farklı kaynak **102 → 105**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b287ceffepgNpIyPbICwQpl) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Hipotalamus, iştah, iltihap ve BBB koprupleri; GLP-1 dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve ilac deneyseldir, oneri degildir; insan verisi korelasyoneldir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA712 | VA713 |
|---|---|---|
| Kenar | 6946 | **6961** (+15) |
| Düğüm | 2118 | **2121** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 40998770 -> hypothalamus/appetite; 42567420 and 42227185 -> inflammation; 42227185 -> BBB

## 9. VA44 → VA713 zinciri
VA44-VA712 -> VA713: bagirsak_beyin_ekseni kaynaga cikarildi; 102-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va713.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
