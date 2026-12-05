# TRIAD_EVIDENCE; rule 7 application 546: MRS_BRAIN_FRUCTOZ 102 -> 105 sources; 27276998 central elevation with peripheral null; 25708447 transport-limited entry; 29017895 brain effect without metabolic syndrome - VA712 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA712 - MRS_BRAIN_FRUCTOZ kaynakca cesitlendi (402. tur); matris v648

## 1. Denetim ve hedef seçimi
Denetim VA711-kanonik-v636.csv'den sifirdan hesaplandi. MRS_BRAIN_FRUCTOZ 102-kaynak katmanindaydi. K13: scratch/k13-va712.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **27276998 (2016, Sci Rep)** | Otopsi | Fruktoz **yükseldi**, plazma ayni. |
| **25708447 (2015, J Neurochem)** | [14C]fruktoz | GLUT5 **sinirli** giris. |
| **29017895 (2018, BBA)** | 1 hafta | MetS **olmadan** etki. |

Sonuç: farklı kaynak **102 → 105**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3b29993ffeblrWArwXbTSOH9) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karşı elendi.

## 4. Kopru ve sınırlar
Tek fruktoz koprusu; hipotalamus, CBF ve BBB koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Otopsi ve radyoizotop deneyseldir, oneri degildir; in vivo MRS piki olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA711 | VA712 |
|---|---|---|
| Kenar | 6937 | **6946** (+9) |
| Düğüm | 2115 | **2118** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> fructose only

## 9. VA44 → VA712 zinciri
VA44-VA711 -> VA712: MRS_BRAIN_FRUCTOZ kaynaga cikarildi; 102-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va712.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
