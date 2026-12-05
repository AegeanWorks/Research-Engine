# VA680 - MRS_BRAIN_FRUCTOZ kaynakca cesitlendi (370. tur); matris v616

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-51 alt-ajan raporu yeniden dogrulandi; fruktoz olcumu yapilmadi

## 1. Denetim ve hedef seçimi
Denetim VA679-kanonik-v604.csv'den sifirdan hesaplandi. MRS_BRAIN_FRUCTOZ 96-kaynak katmanindaydi. K13: scratch/k13-va680.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35111373 (2022, Aging Dis)** | Diyet donusumu | Metabolitler **geri dondu**. |
| **23715622 (2013, Diabetes)** | Hipoglisemi | Laktat artti, oksidasyon **ayni**. |
| **28074323 (2017, J Neurooncol)** | Ketojenik | Keton sinyali, kucuk orneklem. |

Sonuç: farklı kaynak **96 → 99**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd47d6112ffeHXPcdl9opVheqb) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Fruktoz koprusu 35111373'te diyet düzeyinde.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Hicbir kayit fruktozu beyin MRS ile olcmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA679 | VA680 |
|---|---|---|
| Kenar | 6577 | **6588** (+11) |
| Düğüm | 2019 | **2022** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
514 uygulamanin ardindan rule 7, MRS_BRAIN_FRUCTOZ adinin yanilt iciligini bir kez daha gosteriyor: seker diyeti, laktat ve keton izleniyor, fruktoz hicbirinde yok.

## 9. VA44 → VA680 zinciri
VA44-VA679 -> VA680: MRS_BRAIN_FRUCTOZ kaynaga cikarildi; 96-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va680.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
