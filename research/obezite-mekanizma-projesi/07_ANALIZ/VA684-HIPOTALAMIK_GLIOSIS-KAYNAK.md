# VA684 - hipotalamik_gliosis kaynakca cesitlendi (374. tur); matris v620

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-52 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA683-kanonik-v608.csv'den sifirdan hesaplandi. hipotalamik_gliosis 96-kaynak katmanindaydi. K13: scratch/k13-va684.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34093866 (2021, Theranostics)** | HMG20A | Astrositoz koruyucu. |
| **29422055 (2018, J Neuroinflamm)** | Kalsinurin | GFAP azaldi, in vitro null. |
| **32222288 (2020, Neurochem Int)** | MACS | Erken IL10, gec TNF. |

Sonuç: farklı kaynak **96 → 99**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4619422ffef33M2OlRBfFA2f) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus/astrosit, iki mikroglia/iltihap koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA683 | VA684 |
|---|---|---|
| Kenar | 6625 | **6643** (+18) |
| Düğüm | 2031 | **2034** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
518 uygulamanin ardindan rule 7, hipotalamik gliosis'i tek zararli surec anlatisindan cikariyor: HMG20A gliosisi destekliyor, kalsinurin kaybi azaltiyor ve hucre tipleri zamana gore zit davraniyor.

## 9. VA44 → VA684 zinciri
VA44-VA683 -> VA684: hipotalamik_gliosis kaynaga cikarildi; 96-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va684.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
